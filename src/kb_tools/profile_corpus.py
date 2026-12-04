"""Perfil reproducible del corpus Open Quipu (ediciones small/medium/large) y del modelo QU1001.

Uso:
    python -I src/kb_tools/profile_corpus.py            # imprime todas las cifras usadas en docs/kb/01_datos_corpus.md
    python -I src/kb_tools/profile_corpus.py --csv      # ademas escribe docs/kb/sources/corpus_ficha_summary.csv

Solo lee (modo ro) los SQLite de hackaton-quipu-2026/dataset/raw/open-quipu y data/raw.
"""
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OQ = ROOT / "hackaton-quipu-2026" / "dataset" / "raw" / "open-quipu"
MODEL = ROOT / "data" / "raw" / "quipus.sqlite"
OUT_CSV = ROOT / "docs" / "kb" / "sources" / "corpus_ficha_summary.csv"

TOP_CODES = {"T", "TPA"}            # cuerdas superiores (okr_grouping_class_dc)
NON_PENDANT_CODES = {"T", "TPA", "M", "K", "X"}  # superiores, marcadores, nudos, extensiones


def connect(p):
    return sqlite3.connect(f"file:{p.as_posix()}?mode=ro", uri=True)


def sec(t):
    print("\n" + "=" * 8, t, "=" * 8)


def load(con):
    q = pd.read_sql("select * from quipu", con)
    c = pd.read_sql("select * from cord", con)
    return q, c


def ficha_features(q, c):
    """Una fila por (quipu_id, record_index)."""
    kh = []
    for _, r in q.iterrows():
        for i, k in enumerate(json.loads(r.okr_ids)):
            kh.append((r.quipu_id, i + 1, k))
    kh = pd.DataFrame(kh, columns=["quipu_id", "record_index", "okr_id"])
    rows = []
    for (qu, ri), g in c.groupby(["quipu_id", "record_index"]):
        l1 = g[g.okr_level == 1]
        cls = l1.okr_classification.fillna("")
        pend = l1[~cls.isin(NON_PENDANT_CODES)]
        top = g[g.okr_classification.isin(TOP_CODES) | (g.okr_level == -1)]
        sub = g[g.okr_level >= 2]
        ro = l1.recorded_order.sort_values().tolist()
        dup = len(ro) - len(set(ro))
        gaps = (max(ro) - min(ro) + 1 - len(set(ro))) if ro else 0
        vals = pend.total_value
        grp = pend.okr_group_id.dropna()
        grp = grp[grp > 0]
        rows.append(dict(
            quipu_id=qu, record_index=ri,
            n_cords_all=len(g), n_level1=len(l1), n_pendants=len(pend),
            n_subsidiaries=len(sub), n_top=len(top),
            n_markers=int((cls == "M").sum()),
            n_neg_level=int((g.okr_level < 0).sum()),
            max_level=int(g.okr_level.max()),
            n_values_available=int(vals.notna().sum()),
            pct_values_available=round(100 * vals.notna().mean(), 1) if len(pend) else None,
            total_sum=int(vals.sum()) if vals.notna().any() else None,
            max_value=int(vals.max()) if vals.notna().any() else None,
            total_sum_with_subs=int(pd.concat([vals, sub.total_value]).sum()) if pd.concat([vals, sub.total_value]).notna().any() else None,
            n_groups=int(grp.nunique()),
            n_distinct_colors=int(pend.color_pattern.dropna().nunique()),
            pct_color_complete=round(100 * (pend.color_status == "complete").mean(), 1) if len(pend) else None,
            order_min=min(ro) if ro else None, order_max=max(ro) if ro else None,
            order_dups=dup, order_gaps=gaps,
        ))
    f = pd.DataFrame(rows).merge(kh, on=["quipu_id", "record_index"], how="left")
    f = f.merge(q[["quipu_id", "alias", "museum", "provenance"]], on="quipu_id", how="left")
    return f, kh


def main():
    write_csv = "--csv" in sys.argv
    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", 40)

    sec("1. Tablas y filas por edicion")
    for ed in ["small", "medium", "large"]:
        con = connect(OQ / ed / "quipus.sqlite")
        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' order by name")]
        print(ed, len(tabs), "tablas:", {t: con.execute(f'select count(*) from "{t}"').fetchone()[0] for t in tabs})

    sm, md, lg = (connect(OQ / e / "quipus.sqlite") for e in ["small", "medium", "large"])
    qm, cm = load(md)
    ql, cl = load(lg)
    cs = pd.read_sql("select * from cord", sm)
    print("medium.cord == large.cord:", cm.sort_values("cord_id").reset_index(drop=True).equals(cl.sort_values("cord_id").reset_index(drop=True)))
    print("medium.quipu == large.quipu:", qm.equals(ql))
    l1 = cm[cm.okr_level == 1]
    print("small cord ids == medium level-1 ids:", set(cs.cord_id) == set(l1.cord_id))
    j = cs.merge(l1, on="cord_id", suffixes=("_s", "_m"))
    for col in ["quipu_id", "recorded_order", "total_value", "color_pattern", "okr_group_id", "group_spacing_cm"]:
        a, b = j[col + "_s"], j[col + "_m"]
        print(f"  small vs medium {col}: iguales={((a == b) | (a.isna() & b.isna())).sum()} de {len(j)}")
    # okr_id en small vs record_index en medium
    f0, kh = ficha_features(qm, cm)
    j2 = j.merge(kh, left_on=["quipu_id_m", "record_index"], right_on=["quipu_id", "record_index"])
    print("  small.okr_id == okr_ids[record_index-1]:", (j2.okr_id_x == j2.okr_id_y).sum(), "de", len(j2))
    print("  small: QU distintos", cs.quipu_id.nunique(), "KH distintos", cs.okr_id.nunique())

    sec("1b. QU / KH / record_index")
    n_kh = qm.okr_ids.map(lambda s: len(json.loads(s)))
    print("QU por numero de KH:", n_kh.value_counts().to_dict())
    print("QU multi-KH:\n", qm[n_kh > 1][["quipu_id", "alias", "okr_ids"]])
    allkh = [k for s in qm.okr_ids for k in json.loads(s)]
    s_kh = pd.Series(allkh)
    print("KH referenciados", len(allkh), "distintos", s_kh.nunique(), "KH en >1 QU:", s_kh[s_kh.duplicated(keep=False)].value_counts().to_dict())
    noc = qm[~qm.quipu_id.isin(cm.quipu_id)]
    print("QU sin cuerdas:", len(noc), noc.quipu_id.tolist())
    print("fichas con cuerdas (QU,record_index):", cm.groupby(["quipu_id", "record_index"]).ngroups)
    print("prefijos alias:", qm.alias.str[:2].value_counts().to_dict())
    print("alias con varios nombres (';'):", qm.alias.str.contains(";").sum())
    reg = pd.read_sql("select * from okr_registry", lg)
    print("registry:", len(reg), "KH fuera del inventario:", (~reg.okr_id.isin(allkh)).sum())
    sr = pd.read_sql("select * from source_record", lg)
    print("source_record por fuente:", sr.source.value_counts().to_dict())
    print("cord_id namespaces:", cm.cord_id.str.split(":").str[0].value_counts().to_dict())

    sec("2. Niveles, clasificacion, padres")
    print(cm.groupby("okr_level").agg(n=("cord_id", "size"), parent_null=("parent_cord_id", lambda s: s.isna().sum())))
    print(pd.crosstab(cm.okr_classification.fillna("(null)"), cm.okr_level))
    ids = set(cm.cord_id)
    pn = cm.parent_cord_id.dropna()
    print("parent_cord_id que no existe como cord_id:", (~pn.isin(ids)).sum())
    orph = cm[(cm.okr_level.abs() >= 2) & cm.parent_cord_id.isna()]
    print("subsidiarias (|nivel|>=2) sin padre:", len(orph), "en fichas:", orph.groupby(["quipu_id", "record_index"]).size().to_dict())
    par = cm[cm.parent_cord_id.notna()].merge(cm[["cord_id", "okr_level"]].rename(columns={"cord_id": "parent_cord_id", "okr_level": "plev"}), on="parent_cord_id")
    print("nivel hijo vs padre:", pd.crosstab(par.okr_level, par.plev).to_dict())
    d = cm[cm.parent_cord_id.notna()].groupby(["parent_cord_id", "recorded_order"]).size()
    print("subsidiarias con recorded_order repetido bajo mismo padre:", int((d > 1).sum()))
    sub_ro = cm[cm.parent_cord_id.notna()].groupby("parent_cord_id").recorded_order.min().value_counts().head(5).to_dict()
    print("min recorded_order entre hermanas (dist):", sub_ro)

    sec("2b. Valores")
    print(cm.groupby("value_status").agg(n=("cord_id", "size"), null=("total_value", lambda s: s.isna().sum()), zero=("total_value", lambda s: (s == 0).sum())))
    print("level1 value_status:", l1.value_status.value_counts().to_dict())
    print("total_value level1 describe:", l1.total_value.describe().round(1).to_dict())
    print("total_value level1 quantiles:", l1.total_value.quantile([.5, .9, .99]).to_dict(), "max", l1.total_value.max())

    sec("2c. Color")
    print(cm.groupby("color_status").agg(n=("cord_id", "size"), null=("color_pattern", lambda s: s.isna().sum())))
    cp = cm.color_pattern.dropna()
    for sep in [" | ", ":", "-", "*", "%", "/"]:
        print(f"  contiene {sep!r}:", cp.str.contains(sep, regex=False).sum())
    print("  empieza por ':' (componente vacio):", cp.str.contains(r"(?:^|\| ):", regex=True).sum())
    print("  'DB ' con espacio:", cp.str.contains("DB ", regex=False).sum())
    print("  color_pattern distintos:", cp.nunique(), " top level-1:", l1.color_pattern.value_counts().head(10).to_dict())

    sec("2d. Grupos y spacing (nivel 1)")
    print("okr_group_id null:", l1.okr_group_id.isna().sum(), " ==0:", (l1.okr_group_id == 0).sum())
    print("group_spacing null:", l1.group_spacing_cm.isna().sum(), " ==0:", (l1.group_spacing_cm == 0).sum(), " >0:", (l1.group_spacing_cm > 0).sum())
    gs = l1.groupby(["quipu_id", "record_index", "okr_group_id"]).group_spacing_cm.nunique(dropna=False)
    print("grupos con >1 spacing distinto:", int((gs > 1).sum()), "de", len(gs))
    # contiguidad del grupo en recorded_order
    nc = 0
    for (qu, ri, gid), g in l1.groupby(["quipu_id", "record_index", "okr_group_id"]):
        ro = sorted(g.recorded_order)
        if ro[-1] - ro[0] + 1 != len(ro):
            nc += 1
    print("grupos no contiguos en recorded_order:", nc)
    gper = l1.groupby(["quipu_id", "record_index"]).okr_group_id.nunique()
    print("grupos por ficha:", gper.describe().round(1).to_dict())
    print("fichas con 1 solo grupo:", int((gper == 1).sum()))

    sec("3. Orden registrado (nivel 1)")
    f = f0
    print("fichas:", len(f), " con duplicados de recorded_order:", int((f.order_dups > 0).sum()), " con huecos:", int((f.order_gaps > 0).sum()), " order_min!=1:", int((f.order_min != 1).sum()))
    print(f[(f.order_dups > 0) | (f.order_gaps > 0) | (f.order_min != 1)][["quipu_id", "record_index", "okr_id", "n_level1", "order_min", "order_max", "order_dups", "order_gaps"]].head(30))

    sec("3b. Large: okr_cord vs cord, medidas fisicas")
    oc = pd.read_sql("select CORD_ID,KHIPU_ID,CORD_LEVEL,CORD_ORDINAL,ATTACH_POS,CORD_LENGTH,ATTACHMENT_TYPE,CORD_CLASSIFICATION,quipu_id from okr_cord", lg)
    oc["cord_id"] = "okr:cord:" + oc.CORD_ID.astype(str)
    print("okr_cord filas", len(oc), " con quipu_id null:", oc.quipu_id.isna().sum(), " presentes en cord:", oc.cord_id.isin(ids).sum())
    x = cm.merge(oc.drop(columns="quipu_id"), on="cord_id")
    print("CORD_ORDINAL==recorded_order:", (x.CORD_ORDINAL == x.recorded_order).sum(), "de", len(x))
    x1 = x[x.okr_level == 1]
    print("nivel1: ATTACH_POS==0:", (x1.ATTACH_POS == 0).sum(), ">0:", (x1.ATTACH_POS > 0).sum(), " CORD_LENGTH==0:", (x1.CORD_LENGTH == 0).sum(), " de", len(x1))
    print("ATTACHMENT_TYPE nivel1:", x1.ATTACHMENT_TYPE.fillna("(null)").value_counts().to_dict())
    print("ATTACH_POS>0 por nivel:", x.groupby("okr_level").ATTACH_POS.apply(lambda s: int((s > 0).sum())).to_dict(),
          " filas por nivel:", x.okr_level.value_counts().sort_index().to_dict())
    a9 = pd.read_sql("select CORD_LEVEL, count(*) n, sum(ATTACH_POS>0) ap, sum(CORD_LENGTH>0) cl from as1_as9_cord group by 1", lg)
    print("as1_as9_cord ATTACH_POS>0 / CORD_LENGTH>0 por nivel:\n", a9)
    kcl = pd.read_sql("select START_POS from okr_knot_cluster", lg)
    print("okr_knot_cluster START_POS>0:", int((kcl.START_POS > 0).sum()), "de", len(kcl), kcl.START_POS.describe().round(1).to_dict())
    print("CORD_LENGTH nivel1 >0 describe:", x1[x1.CORD_LENGTH > 0].CORD_LENGTH.describe().round(1).to_dict())
    # monotonia ATTACH_POS vs recorded_order
    mono = tot = 0
    nfichas_ap = 0
    for key, g in x1.groupby(["quipu_id", "record_index"]):
        g = g[g.ATTACH_POS > 0].sort_values("recorded_order")
        if len(g) < 3:
            continue
        nfichas_ap += 1
        dif = g.ATTACH_POS.diff().dropna()
        if (dif >= 0).all() or (dif <= 0).all():
            mono += 1
    print("fichas con >=3 ATTACH_POS>0:", nfichas_ap, " de ellas ATTACH_POS monotono con recorded_order:", mono)

    sec("3c. Nudos (large)")
    kn = pd.concat([
        pd.read_sql("select KNOT_ID,CORD_ID,TYPE_CODE,knot_value_type,NUM_TURNS,CLUSTER_ID from okr_knot", lg).assign(ns="okr"),
        pd.read_sql("select KNOT_ID,CORD_ID,TYPE_CODE,knot_value_type,NUM_TURNS,CLUSTER_ID from as1_as9_knot", lg).assign(ns="as1_as9")])
    kn["cord_id"] = kn.ns + ":cord:" + kn.CORD_ID.astype(str)
    ak = pd.read_sql("select * from accepted_knot", lg)
    m = ak.merge(kn, left_on=["okr_knot_id", "cord_id"], right_on=["KNOT_ID", "cord_id"], how="left")
    print("accepted_knot:", len(ak), " sin match en knot:", m.KNOT_ID.isna().sum())
    s = m.groupby("cord_id").knot_value_type.sum()
    y = cm.set_index("cord_id").join(s.rename("v"))
    a = y[y.value_status == "available"]
    print("available: total_value == sum(knot_value_type de accepted_knot):", int((a.v == a.total_value).sum()), "de", len(a))
    print("no_knots con nudos en fuente:", int(y[y.value_status == "no_knots"].index.isin(set(kn.cord_id)).sum()))
    inv = kn[kn.cord_id.isin(y[y.value_status == "invalid_contribution"].index)]
    print("invalid_contribution: nudos con knot_value_type==0:", int((inv.knot_value_type == 0).sum()), "de", len(inv))
    print("TYPE_CODE:", kn.TYPE_CODE.value_counts().to_dict())
    print("S por valor:", kn[kn.TYPE_CODE == "S"].knot_value_type.value_counts().head(6).to_dict())
    lk = kn[(kn.TYPE_CODE == "L") & kn.NUM_TURNS.notna() & (kn.NUM_TURNS > 0)]
    print("L: knot_value_type==NUM_TURNS:", int((lk.knot_value_type == lk.NUM_TURNS).sum()), "de", len(lk))
    print("E valor:", kn[kn.TYPE_CODE == "E"].knot_value_type.value_counts().head(4).to_dict())

    sec("4. Perfil por ficha (pendientes = nivel 1 sin T/TPA/M/K/X)")
    print("n_pendants:", f.n_pendants.describe().round(1).to_dict())
    bins = [-1, 0, 9, 19, 35, 50, 100, 200, 10000]
    print("histograma n_pendants:", pd.cut(f.n_pendants, bins).value_counts().sort_index().to_dict())
    w = f[(f.n_pendants >= 20) & (f.n_pendants <= 35)]
    print("fichas 20-35 pendientes:", len(w), " 22-30:", int(((f.n_pendants >= 22) & (f.n_pendants <= 30)).sum()), " exactamente 26:", int((f.n_pendants == 26).sum()))
    print("con subsidiarias:", int((f.n_subsidiaries > 0).sum()), " con superiores:", int((f.n_top > 0).sum()), " con marcadores:", int((f.n_markers > 0).sum()))
    for t in [50, 80, 90, 100]:
        print(f"  pct_values_available>={t}:", int((f.pct_values_available >= t).sum()))
    print("  20-35 pend y >=80% valores:", int(((f.n_pendants.between(20, 35)) & (f.pct_values_available >= 80)).sum()),
          " +subsidiarias:", int(((f.n_pendants.between(20, 35)) & (f.pct_values_available >= 80) & (f.n_subsidiaries > 0)).sum()))
    print("total_sum:", f.total_sum.describe().round(0).to_dict())
    print("fichas total_sum entre 2000 y 8000:", int(f.total_sum.between(2000, 8000).sum()), " max_value>=400:", int((f.max_value >= 400).sum()))
    print("n_distinct_colors:", f.n_distinct_colors.describe().round(1).to_dict())
    print("n_groups:", f.n_groups.describe().round(1).to_dict())
    print("procedencia (fichas):", f.provenance.fillna("(null)").value_counts().head(15).to_dict())
    rg = pd.read_sql("select provenance, north_south, region from okr_regions_dc", lg)
    rg["provenance"] = rg.provenance.str.strip('"')
    fr = f.merge(rg, on="provenance", how="left")
    print("macro-region (okr_regions_dc) por ficha:", fr.region.fillna("(sin dato)").value_counts().to_dict())
    km = pd.read_sql("select OKR_NUM,INVESTIGATOR_NUM,REGION,PROVENANCE,EARLIEST_AGE,LATEST_AGE,ARCHIVE_NUM,DUPLICATE_FLAG,COMPLETE,quipu_id from okr_khipu_main", lg)
    print("khipu_main REGION:", km.REGION.fillna("(null)").value_counts().to_dict())
    print("khipu_main EARLIEST/LATEST:", km.groupby(["EARLIEST_AGE", "LATEST_AGE"], dropna=False).size().to_dict())
    print("DUPLICATE_FLAG:", km.DUPLICATE_FLAG.value_counts(dropna=False).to_dict(), " COMPLETE:", km.COMPLETE.value_counts(dropna=False).to_dict())
    for pat in ["Hu.nuco", "Cuzco|Cusco", "Incahuasi|Inkawasi", "Puruchuco"]:
        print(f"  provenance ~ {pat}: fichas", int(f.provenance.fillna("").str.contains(pat).sum()),
              " museo~:", int(f.museum.fillna("").str.contains(pat).sum()))

    print("\nCandidatas estructurales (20-35 pendientes, >=80% valores):")
    print(f[(f.n_pendants.between(20, 35)) & (f.pct_values_available >= 80)]
          .sort_values("n_pendants")[["quipu_id", "record_index", "okr_id", "alias", "n_pendants", "n_subsidiaries", "n_top", "pct_values_available", "total_sum", "max_value", "n_groups", "n_distinct_colors", "provenance"]].to_string())

    sec("4b. Modelo QU1001")
    mc = connect(MODEL)
    mq, mcord = load(mc)
    mf, _ = ficha_features(mq, mcord)
    print(mf.T)
    print("color_pattern modelo:", mcord[mcord.okr_level == 1].color_pattern.value_counts().to_dict())
    print("spacing modelo:", mcord[mcord.okr_level == 1].group_spacing_cm.tolist())
    print("okr_group_id modelo (null):", mcord.okr_group_id.isna().sum(), " okr_ids:", mq.okr_ids.tolist())
    for col in ["n_pendants", "n_subsidiaries", "total_sum", "max_value", "n_distinct_colors"]:
        v = mf[col].iloc[0]
        print(f"  percentil del modelo en {col} ({v}):", round(100 * (f[col].dropna() <= v).mean(), 1))

    sec("5. Consultas puntuales de verificacion")
    extra = {
        "guia KH0002 (niveles)": """select c.okr_level, count(*) n from quipu q join json_each(q.okr_ids) kh
            join cord c on c.quipu_id=q.quipu_id and c.record_index=CAST(kh.key AS INTEGER)+1
            where q.quipu_id='QU0001' and kh.value='KH0002' group by 1""",
        "QU0082 solo superiores": "select okr_level, okr_classification, count(*) n from cord where quipu_id='QU0082' group by 1,2",
        "QU0002 orden repetido (T comparte ordinal)": "select recorded_order, okr_classification, total_value, cord_id from cord where quipu_id='QU0002' and okr_level=1 order by recorded_order",
        "registry: duplicados/reintroducidos": """select okr_id, other_names, substr(comments,1,120) c from okr_registry
            where comments like '%dupl%' or comments like '%re-introduced%' or comments like '%Split%' or comments like '%tied together%'""",
        "khipu_main: notas de autenticidad/llave": """select OKR_NUM, INVESTIGATOR_NUM, quipu_id, substr(NOTES,1,160) n from okr_khipu_main
            where NOTES like '%made up%' or NOTES like '%not applicable%' or NOTES like '%does not apply%' or NOTES like '%cannot be read%'
               or NOTES like '%no interpretive value%' or NOTES like '%reversed%'""",
        "REGION Inka": "select INVESTIGATOR_NUM, REGION, quipu_id from okr_khipu_main where REGION like '%Inka%'",
        "knot_cluster TOTAL_VALUE>0": "select sum(TOTAL_VALUE>0) pos, count(*) n from okr_knot_cluster",
        "canutos por QU": "select quipu_id, count(*) n from okr_canuto group by 1",
        "okr_cord fuera de inventario (quipu_id null)": "select count(*) n, count(distinct KHIPU_ID) khipus from okr_cord where quipu_id is null",
        "valor S por nivel decimal": "select TYPE_CODE, knot_value_type, count(*) n from okr_knot where TYPE_CODE in ('S','E','L','EE','SP','TF','LL','BL') group by 1,2 order by 1, 3 desc",
    }
    for k, qsql in extra.items():
        print(f"\n-- {k}")
        print(pd.read_sql(qsql, lg).head(40).to_string())
    cc = pd.read_sql("select KHIPU_ID, ORDINAL, START_POSITION s, END_POSITION e, SPACING from okr_cord_cluster where CLUSTER_LEVEL=1", lg)
    cc = cc.sort_values(["KHIPU_ID", "ORDINAL"])
    cc["next_s"] = cc.groupby("KHIPU_ID").s.shift(-1)
    z = cc.dropna(subset=["next_s"])
    z = z[(z.s > 0) & (z.next_s > 0)]
    print("\nSPACING vs (START siguiente - END actual): pares", len(z), " coinciden (<=0.05cm):",
          int(((z.next_s - z.e - z.SPACING).abs() <= 0.05).sum()), " SPACING=0 con hueco>0.05:",
          int(((z.SPACING == 0) & ((z.next_s - z.e) > 0.05)).sum()))

    if write_csv:
        cols = ["quipu_id", "record_index", "okr_id", "alias", "museum", "provenance", "n_cords_all", "n_level1",
                "n_pendants", "n_subsidiaries", "n_top", "n_markers", "max_level", "n_values_available",
                "pct_values_available", "total_sum", "total_sum_with_subs", "max_value", "n_groups",
                "n_distinct_colors", "pct_color_complete", "order_min", "order_max", "order_dups", "order_gaps"]
        out = pd.concat([f[cols], mf.assign(okr_id="", alias="Huánuco (modern reconstruction)")[cols]])
        OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(OUT_CSV, index=False, encoding="utf-8")
        print("\nCSV escrito:", OUT_CSV, len(out), "filas")


if __name__ == "__main__":
    main()

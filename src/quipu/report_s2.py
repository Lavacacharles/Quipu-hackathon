"""Tablas y figuras del reporte de la sesión 2 (docs/results/s2_reporte.md).

Uso (desde la raíz):
  PYTHONIOENCODING=utf-8 python -I src/quipu/report_s2.py > data/processed/s2_tablas.md
Genera además docs/results/img/s2_contribuciones_top20.svg.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import io, scoring  # noqa: E402
from quipu import similarity as S  # noqa: E402

IMG = io.ROOT / "docs" / "results" / "img"
P = io.PROCESSED


def md(df: pd.DataFrame, floatfmt: int = 3) -> str:
    d = df.copy()
    for c in d.columns:
        if pd.api.types.is_float_dtype(d[c]):
            d[c] = d[c].map(lambda x: "—" if pd.isna(x) else f"{x:.{floatfmt}f}")
    cols = [str(c) for c in d.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in d.iterrows():
        lines.append("| " + " | ".join("—" if (not isinstance(x, str) and pd.isna(x)) or x in ("", "�") else str(x) for x in r) + " |")
    return "\n".join(lines)


def load():
    sc = pd.read_parquet(P / "scores.parquet")
    W = pd.read_parquet(P / "similarity_matrix.parquet")
    long = pd.read_parquet(P / "similarities.parquet")
    feat = pd.read_parquet(P / "features_ficha.parquet")
    return sc, W, long, feat


def ev(long, fid, var):
    r = long[(long.ficha_id == fid) & (long.variable == var)]
    return json.loads(r.evidence.iloc[0]) if len(r) else {}


def sanity(W) -> str:
    """V7 y V6: modelo contra sí mismo, invertido, barajado (10 semillas) y V-Murra."""
    p = io.model_pendants()
    rows = {"modelo": {k: v["s"] for k, v in S.all_similarities(p).items()},
            "invertido": {k: v["s"] for k, v in S.all_similarities(p.iloc[::-1]).items()}}
    sh = [pd.Series({k: v["s"] for k, v in S.all_similarities(p.sample(frac=1, random_state=s)).items()}) for s in range(10)]
    rows["barajado (media de 10)"] = pd.concat(sh, axis=1).mean(1).to_dict()
    rows["V-Murra"] = W.loc["QU1001#murra"].to_dict()
    t = pd.DataFrame(rows)
    t["depende_del_orden"] = [scoring.VARIABLES[k]["orden"] for k in t.index]
    t.index.name = "variable"
    return md(t.reset_index())


def find(feat, alias):
    m = feat[feat["alias"].fillna("").str.split(";").map(lambda xs: alias in xs)]
    return m.index[0] if len(m) else None


def calibration(feat, pend) -> str:
    """V4: align_local khipu contra khipu en pares conocidos frente a pares al azar y al barajado."""
    pairs = [("UR066", "UR067", "Puruchuco nivel 3 (K-P33)"), ("UR064", "UR068", "Puruchuco nivel 2"),
             ("UR063", "UR073", "Puruchuco nivel 1"), ("UR064", "UR066", "Puruchuco 2 → 3"),
             ("AS125", "UR247", "Duplicado QU0137/QU0468 (C2)"), ("AS159", "AS173", "Urton 2005 (L-P06)"),
             ("UR006", "UR009", "Urton 2005 UR6/UR9"), ("UR006", "UR021", "Urton 2005 UR6/UR21")]
    vals = {fid: g["total_value"].to_numpy(float) for fid, g in pend.groupby("ficha_id")}
    ev_ids = feat.index[(feat.kind == "corpus") & feat.evaluable]
    rng = np.random.default_rng(1549)
    rand = []
    while len(rand) < 300:
        a, b = rng.choice(ev_ids, 2, replace=False)
        if feat.loc[a, "quipu_id"] != feat.loc[b, "quipu_id"] and len(vals[a]) <= 120 and len(vals[b]) <= 120:
            rand.append(S.align_local(vals[a], vals[b])["s"])
    rand = np.array(rand)
    rows = []
    for x, y, note in pairs:
        fa, fb = find(feat, x), find(feat, y)
        if not fa or not fb:
            rows.append({"par": f"{x} / {y}", "nota": note, "fichas": "no encontrado en medium"})
            continue
        r = S.align_local(vals[fa], vals[fb])
        sh = [S.align_local(rng.permutation(vals[fa]), vals[fb])["s"] for _ in range(30)]
        rows.append({"par": f"{x} / {y}", "nota": note, "fichas": f"{fa} / {fb}", "n": f"{len(vals[fa])} / {len(vals[fb])}",
                     "s_align_local": r["s"], "dirección": r["direction"],
                     "pctl_vs_azar": 100 * float((rand < r["s"]).mean()),
                     "p_barajado (30)": (1 + sum(s >= r["s"] for s in sh)) / 31})
    out = md(pd.DataFrame(rows))
    out += (f"\n\nPares al azar (300, fichas evaluables de distinto quipu, ≤ 120 cuerdas): mediana "
            f"{np.median(rand):.3f}, p95 {np.percentile(rand, 95):.3f}, máx {rand.max():.3f}.")
    return out


def top_tables(sc, W, long, feat, k=20) -> tuple[str, pd.DataFrame]:
    top = sc.dropna(subset=["rank"]).sort_values("rank").head(k)
    t = top[["rank", "S_f", "n_missing", "suman", "restan", "C1_fuerte", "C3_contable", "C2_advertencia"]].join(
        feat[["alias", "okr_id", "n_pendants", "pct_values", "total_sum", "provenance"]])
    t["rank"] = t["rank"].astype(int)
    t = t.reset_index()[["rank", "ficha_id", "alias", "okr_id", "provenance", "n_pendants", "pct_values", "total_sum",
                          "S_f", "n_missing", "suman", "restan", "C1_fuerte", "C3_contable", "C2_advertencia"]]
    return md(t), top


PALETTE = ["#2a78b5", "#7fb2dc", "#d1495b", "#ef8f9b", "#f4c0c7", "#3a9d5d", "#edae49", "#8c5aa8", "#00798c",
           "#a26a42", "#c9a27e", "#e0cba8", "#6b6b6b", "#9b9b9b", "#c8c8c8"]


def chart(top, W):
    """Barras apiladas de contribuciones (SVG sin dependencias)."""
    IMG.mkdir(parents=True, exist_ok=True)
    cols = [c for c in top.columns if c.startswith("contrib_")]
    X0, ROW, BW, W_ = 260, 26, 700, 1100
    H = 80 + ROW * len(top) + 40 + 20 * ((len(cols) + 4) // 5)
    vmax = max(0.7, float(top[cols].sum(1).max()))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H}" font-family="sans-serif" font-size="12">',
           '<rect width="100%" height="100%" fill="white"/>',
           '<text x="10" y="24" font-size="16" font-weight="bold">Top 20: contribución w·s/Σw de cada variable a S_f (pesos por defecto)</text>']
    for t in np.arange(0, vmax + 1e-9, 0.1):
        x = X0 + BW * t / vmax
        out.append(f'<line x1="{x:.1f}" y1="44" x2="{x:.1f}" y2="{50 + ROW * len(top)}" stroke="#ddd"/>')
        out.append(f'<text x="{x:.1f}" y="40" text-anchor="middle" fill="#555">{t:.1f}</text>')
    for i, (fid, r) in enumerate(top.iterrows()):
        y = 50 + ROW * i
        out.append(f'<text x="{X0 - 6}" y="{y + 17}" text-anchor="end">{int(r["rank"])}. {fid} {str(r.get("alias_", ""))[:18]}</text>')
        x = X0
        for k, c in enumerate(cols):
            w = BW * float(r[c]) / vmax
            out.append(f'<rect x="{x:.1f}" y="{y + 4}" width="{w:.1f}" height="{ROW - 8}" fill="{PALETTE[k % 15]}"><title>{c[8:]}: {r[c]:.3f}</title></rect>')
            x += w
        out.append(f'<text x="{x + 4:.1f}" y="{y + 17}" fill="#333">{r["S_f"]:.3f}</text>')
    y0 = 60 + ROW * len(top)
    for k, c in enumerate(cols):
        x, y = 20 + 210 * (k % 5), y0 + 20 * (k // 5)
        out.append(f'<rect x="{x}" y="{y}" width="12" height="12" fill="{PALETTE[k % 15]}"/><text x="{x + 16}" y="{y + 11}">{c[8:]} ({scoring.VARIABLES[c[8:]]["patron"]})</text>')
    out.append("</svg>")
    (IMG / "s2_contribuciones_top20.svg").write_text("\n".join(out), encoding="utf-8")


def align_table(long, fid) -> str:
    e = ev(long, fid, "s_align")
    if not e.get("pairs"):
        return "_sin alineamiento_"
    t = pd.DataFrame(e["pairs"])[["cand_pos", "cand_value", "model_cord", "model_value", "block", "service", "match"]]
    head = (f"dirección {e['direction']}, tramo candidato {e['cand_span']}, tramo modelo {e['model_span']}, "
            f"{e['n_within_T9']} de {e['n_aligned']} pares dentro de ±25 %, cobertura del modelo {e['coverage_model']:.2f}")
    return head + "\n\n" + md(t, 2)


def blocks_table(long, fid) -> str:
    e = ev(long, fid, "s_blocks12")
    if not e.get("blocks"):
        return f"_{e.get('reason', 'sin bloques')}_"
    t = pd.DataFrame(e["blocks"])
    t["cand_cords"] = t["cand_cords"].map(lambda x: f"{x[0]}–{x[1]}")
    t["block"] = t["block"].map(lambda b: f"{b} {io.BLOCK_NAMES[b]}")
    return f"L1 = {e['L1']}, bloques incompletos (NULL) = {e['n_incomplete']}\n\n" + md(
        t[["block", "cand_cords", "n_cords", "sum_text", "prop", "prop_model", "diff", "incomplete"]], 3)


def sensitivity(W, sc, feat) -> str:
    ev_ids = sc.index[(sc.kind == "corpus") & sc.C1_evaluable]
    Wc = W.loc[W.index.intersection(ev_ids)]
    base = scoring.combine(Wc, scoring.ALT_WEIGHTS["por_defecto"])["S_f"].sort_values(ascending=False)
    top10 = list(base.index[:10])
    res = {}
    for name, w in scoring.ALT_WEIGHTS.items():
        s = scoring.combine(Wc, w)["S_f"].rank(ascending=False, method="min")
        res[name] = s.reindex(top10).astype(int)
    t = pd.DataFrame(res)
    t.index.name = "ficha (top 10 por defecto)"
    t.insert(0, "alias", feat.loc[top10, "alias"])
    ov = {name: len(set(top10) & set(scoring.combine(Wc, w)["S_f"].sort_values(ascending=False).index[:10]))
          for name, w in scoring.ALT_WEIGHTS.items()}
    return md(t.reset_index()) + "\n\nSolapamiento del top 10 con el top 10 por defecto: " + ", ".join(f"{k} {v}/10" for k, v in ov.items())


def discrimination(W, sc) -> str:
    ev_ids = sc.index[(sc.kind == "corpus") & sc.C1_evaluable]
    Wc = W.loc[W.index.intersection(ev_ids)]
    m = W.loc["QU1001#1"]
    rows = []
    for c in Wc.columns:
        x = Wc[c].dropna()
        rows.append({"variable": c, "patrón": scoring.VARIABLES[c]["patron"], "peso": scoring.VARIABLES[c]["w"],
                     "n_eval": len(x), "% NaN": 100 * (1 - len(x) / len(Wc)), "p10": x.quantile(.1), "mediana": x.median(),
                     "p90": x.quantile(.9), "IQR": x.quantile(.75) - x.quantile(.25), "sd": x.std(),
                     "pctl_modelo(=1)": 100 * float((x < m[c]).mean())})
    t = pd.DataFrame(rows).sort_values("IQR", ascending=False)
    rho = Wc.corr(method="spearman")
    red = [(a, b, rho.loc[a, b]) for i, a in enumerate(rho.columns) for b in rho.columns[i + 1:] if abs(rho.loc[a, b]) >= 0.6]
    r = pd.DataFrame(red, columns=["A", "B", "rho"]).sort_values("rho", key=abs, ascending=False)
    n_corr = Wc.corrwith(pd.read_parquet(P / "features_ficha.parquet").loc[Wc.index, "n_pendants"].rank(), method="spearman")
    nc = pd.DataFrame({"variable": n_corr.index, "rho_con_n_pendants": n_corr.values}).sort_values("rho_con_n_pendants", key=abs, ascending=False)
    return (md(t) + "\n\n**Redundancias (Spearman |ρ| ≥ 0,6, evaluables):**\n\n" + (md(r) if len(r) else "_ninguna_")
            + "\n\n**Dependencia del tamaño (ρ de Spearman con n_pendants):**\n\n" + md(nc))


def main():
    sc, W, long, feat = load()
    pend = io.pendants(io.load_corpus("medium"))
    print("## V7 / V6: sanidad del modelo\n")
    print(sanity(W))
    print("\n## Top 20\n")
    t, top = top_tables(sc, W, long, feat)
    print(t)
    chart(top.join(feat[["alias"]].rename(columns={"alias": "alias_"})), W)
    print("\n![Contribuciones top 20](img/s2_contribuciones_top20.svg)\n")
    print("\n## s por variable del top 10\n")
    print(md(W.loc[top.index[:10]].join(feat["alias"]).reset_index(), 2))
    print("\n## Top 10: alineamiento y bloques\n")
    for fid in top.index[:10]:
        print(f"\n### {fid} ({feat.loc[fid, 'alias']}, {feat.loc[fid, 'okr_id']}) · S_f = {sc.loc[fid, 'S_f']:.3f}\n")
        print("**Alineamiento P01 (s_align):** " + align_table(long, fid))
        print("\n**Bloques B01–B12 (s_blocks12):** " + blocks_table(long, fid))
    print("\n## Sensibilidad del top 10 (rango bajo pesos alternativos)\n")
    print(sensitivity(W, sc, feat))
    print("\n## Discriminación y redundancia\n")
    print(discrimination(W, sc))
    print("\n## V4: calibración con pares conocidos (align_local)\n")
    print(calibration(feat, pend))


if __name__ == "__main__":
    main()

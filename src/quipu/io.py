"""Capa de datos: corpus Open Quipu (medium) y modelo de Huánuco.

Reglas aplicadas (docs/kb/01_datos_corpus.md §5, docs/kb/05_catalogo_patrones.md §4):
- Unidad = ficha (quipu_id, record_index) -> ficha_id = "QU#####<record_index>" (Pitfall 2, C7).
- Colgantes = okr_level = 1 y okr_classification ∉ {T, TPA, M, K, X} (Pitfall 4, C7).
- Orden = recorded_order, cord_id dentro de la ficha (Pitfall 3).
- NULL ≠ 0: total_value NULL se conserva como NaN (Pitfall 6, 05 §0.4).
- Las subsidiarias se agregan por padre en columnas aparte; nunca se suman a total_value (Pitfall 7).
- El directorio hackaton-quipu-2026/ se abre sólo en modo lectura (SQLite `mode=ro`).
"""
from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OQ = ROOT / "hackaton-quipu-2026" / "dataset" / "raw" / "open-quipu"
MODEL_CSV = ROOT / "data" / "processed" / "model_qu1001_cords.csv"
MODEL_GROUPS_CSV = ROOT / "data" / "raw" / "model_group_spacing.csv"
PROCESSED = ROOT / "data" / "processed"

NON_PENDANT_CODES = {"T", "TPA", "M", "K", "X"}   # C7 / Pitfall 4
TOP_CODES = {"T", "TPA"}                          # Pitfall 5
MODEL_FICHA = "QU1001#1"
MURRA_FICHA = "QU1001#murra"

# C2 / Pitfall 13 [D-11][D-12][K-28]: piezas problemáticas (motivo legible).
SUSPICIOUS_NOTES: dict[str, str] = {
    "QU0265": "Nota de la fuente: 'prob. made up' (¿falso?) [D-12]",
    "QU0105": "La llave decimal no aplica (KH0108) [D-12]",
    "QU0566": "La llave decimal inca no aplica (KH0581) [D-12]",
    "QU0569": "La llave decimal inca no aplica (KH0584) [D-12]",
    "QU0570": "La llave decimal inca no aplica (KH0585) [D-12]",
    "QU0484": "Fragmento 1 registrado con orden invertido (KH0499) [D-12]",
    "QU0080": "Espaciado no interpretable: el museo movió colgantes (KH0083) [D-12]",
}
SUSPICIOUS_KH: dict[str, str] = {
    "KH0082": "Datos sospechosos según KFG [K-28]",
    "KH0084": "Datos sospechosos según KFG [K-28]",
}
# Duplicado conocido: KH0140 (QU0137) = KH0483 (QU0468). Se cuenta uno: QU0137 queda como principal.
DUPLICATES: dict[str, str] = {"QU0468#1": "QU0137#1"}


# --------------------------------------------------------------------------- corpus
def _connect_ro(path: Path) -> sqlite3.Connection:
    return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)


def load_corpus(edition: str = "medium") -> pd.DataFrame:
    """Todas las cuerdas (todos los niveles) de la edición, con metadatos de la pieza.

    Columnas añadidas: ficha_id, okr_id (KH de okr_ids[record_index-1]), alias, provenance, museum.
    Fuente del JOIN: 01 §1.4 (SQL verificado) [D-06].
    """
    if edition not in {"medium", "large"}:
        raise ValueError("Usar medium (o large): small no permite filtrar colgantes (Pitfall 1).")
    con = _connect_ro(OQ / edition / "quipus.sqlite")
    try:
        q = pd.read_sql("SELECT quipu_id, alias, museum, provenance, okr_ids FROM quipu", con)
        c = pd.read_sql("SELECT * FROM cord", con)
    finally:
        con.close()
    q["okr_list"] = q["okr_ids"].map(json.loads)
    c = c.merge(q[["quipu_id", "alias", "museum", "provenance", "okr_list"]], on="quipu_id", how="left")
    c["okr_id"] = [lst[i - 1] if 0 < i <= len(lst) else None for lst, i in zip(c["okr_list"], c["record_index"])]
    c = c.drop(columns="okr_list")
    c["ficha_id"] = c["quipu_id"] + "#" + c["record_index"].astype(str)
    c["total_value"] = c["total_value"].astype(float)
    return c


def pendants(df: pd.DataFrame) -> pd.DataFrame:
    """Colgantes ordenados de cada ficha con subsidiarias agregadas por padre.

    - Filtro C7 / Pitfall 4: okr_level == 1 y clasificación ∉ {T, TPA, M, K, X}.
    - Orden Pitfall 3: (ficha_id, recorded_order, cord_id). Columna `pos` = 0..n-1 dentro de la ficha.
    - Subsidiarias (Pitfall 7): `sub_n` (hijas directas), `sub_n_valued`, `sub_sum` (suma de hijas directas
      con valor), `desc_n` y `desc_sum` (todas las descendientes, todos los niveles). No se mezclan con
      total_value.
    - Color normalizado (`color_token`, `color_base`, …) vía normalize_color.
    """
    cls = df["okr_classification"].fillna("")
    p = df[(df["okr_level"] == 1) & ~cls.isin(NON_PENDANT_CODES)].copy()

    subs = df[df["parent_cord_id"].notna()]
    direct = subs.groupby("parent_cord_id").agg(
        sub_n=("cord_id", "size"),
        sub_n_valued=("total_value", "count"),
        sub_sum=("total_value", lambda s: s.sum(min_count=1)),
    )
    p = p.join(direct, on="cord_id")
    dn, ds = _descendants(df)
    p["desc_n"] = p["cord_id"].map(dn).fillna(0).astype(int)
    p["desc_sum"] = p["cord_id"].map(ds)
    p[["sub_n", "sub_n_valued"]] = p[["sub_n", "sub_n_valued"]].fillna(0).astype(int)

    p = p.sort_values(["ficha_id", "recorded_order", "cord_id"], kind="mergesort").reset_index(drop=True)
    p["pos"] = p.groupby("ficha_id").cumcount()
    p["has_value"] = p["total_value"].notna()
    col = p["color_pattern"].map(normalize_color)
    p["color_token"] = col.map(lambda d: d["token"])
    p["color_base"] = col.map(lambda d: d["base"])
    p["color_modifiers"] = col.map(lambda d: ",".join(d["modifiers"]) or None)
    p["color_n_components"] = col.map(lambda d: d["n_components"])
    return p


def _descendants(df: pd.DataFrame) -> tuple[pd.Series, pd.Series]:
    """Nº y suma de valores (NULL excluidos) de las descendientes (todos los niveles) de cada cuerda."""
    idx = df.set_index("cord_id")
    parent = idx["parent_cord_id"].dropna()
    val = idx["total_value"]
    counts: dict[str, int] = {}
    sums: dict[str, float] = {}
    for cid in parent.index:
        v = val.get(cid)
        seen = set()
        cur = parent.get(cid)
        while isinstance(cur, str) and cur not in seen:
            seen.add(cur)
            counts[cur] = counts.get(cur, 0) + 1
            if pd.notna(v):
                sums[cur] = sums.get(cur, 0.0) + float(v)
            cur = parent.get(cur)
    return pd.Series(counts, dtype=int), pd.Series(sums, dtype=float)


# --------------------------------------------------------------------------- colores
_SPLIT_COMP = re.compile(r"[:\-*%]")
_OPS = {":": "mottled", "-": "barberpole", "*": "special", "%": "with_element"}


def normalize_color(pattern) -> dict:
    """Normaliza un `color_pattern` (01 §2.3, 03 §3.4, Pitfall 11).

    - Quita todos los espacios (el código 'DB ' del diccionario genera 'DB -W').
    - Intervalos a lo largo de la cuerda: separador '|'. Componentes: ':', '-', '*', '%'.
    - Devuelve: token (patrón completo normalizado; es la unidad que se compara DENTRO de la ficha,
      decisión del equipo S1: W:KB ≠ W), base (primer componente del primer intervalo), components,
      modifiers (nombres de operadores presentes), n_components, n_intervals.
    - NULL o vacío → todo None/0.
    """
    empty = {"token": None, "base": None, "components": [], "modifiers": [], "n_components": 0, "n_intervals": 0}
    if pattern is None or (isinstance(pattern, float) and np.isnan(pattern)):
        return empty
    s = re.sub(r"\s+", "", str(pattern))
    if not s:
        return empty
    intervals = [iv for iv in s.split("|") if iv]
    comps: list[str] = []
    mods: list[str] = []
    for iv in intervals:
        comps += [c for c in _SPLIT_COMP.split(iv) if c]
        for ch, name in _OPS.items():
            if ch in iv and name not in mods:
                mods.append(name)
    if len(intervals) > 1:
        mods.append("multi_interval")
    token = "|".join(intervals)
    return {"token": token, "base": comps[0] if comps else None, "components": comps,
            "modifiers": mods, "n_components": len(set(comps)), "n_intervals": len(intervals)}


# --------------------------------------------------------------------------- flags C1/C2
def quality_flags(df: pd.DataFrame, pend: pd.DataFrame | None = None) -> pd.DataFrame:
    """Una fila por ficha con los flags de calidad C1 y C2.

    - pct_values (C1): % de colgantes con valor. evaluable si ≥ 50 %; strong_coverage si ≥ 80 % (05 C1).
    - order_gaps / order_dups / order_not_from_1: sobre recorded_order de TODAS las cuerdas de nivel 1
      (incluidas T/M/K, como en 01 §3): un hueco es una cuerda ausente en la fuente (Pitfall 9).
    - n_orphans: subsidiarias (|nivel| ≥ 2) sin padre (01 §2.1).
    - n_top: cuerdas superiores (nivel −1 o clasificación T/TPA, Pitfall 5).
    - is_duplicate_of, suspicious_note: C2 / Pitfall 13.
    - not_evaluable_reason: motivo legible si la ficha no es evaluable.
    """
    if pend is None:
        pend = pendants(df)
    fichas = df.groupby("ficha_id").agg(quipu_id=("quipu_id", "first"), record_index=("record_index", "first"),
                                        okr_id=("okr_id", "first"), alias=("alias", "first"),
                                        provenance=("provenance", "first"), museum=("museum", "first"),
                                        n_cords_all=("cord_id", "size"))
    g = pend.groupby("ficha_id")
    fichas["n_pendants"] = g.size()
    fichas["n_valued"] = g["total_value"].count()
    fichas[["n_pendants", "n_valued"]] = fichas[["n_pendants", "n_valued"]].fillna(0).astype(int)
    fichas["pct_values"] = np.where(fichas["n_pendants"] > 0, 100 * fichas["n_valued"] / fichas["n_pendants"].clip(lower=1), np.nan)

    def _order(s: pd.Series) -> pd.Series:
        o = s.to_numpy()
        u = np.unique(o)
        return pd.Series({"order_gaps": int((u.max() - u.min() + 1) - len(u)) if len(u) else 0,
                          "order_dups": int(len(o) - len(u)),
                          "order_not_from_1": bool(len(u) and u.min() != 1)})
    l1 = df[df["okr_level"] == 1]
    fichas = fichas.join(l1.groupby("ficha_id")["recorded_order"].apply(_order).unstack())
    fichas[["order_gaps", "order_dups"]] = fichas[["order_gaps", "order_dups"]].astype(float).fillna(0).astype(int)
    fichas["order_not_from_1"] = fichas["order_not_from_1"].map(lambda x: bool(x) if pd.notna(x) else False)

    cls = df["okr_classification"].fillna("")
    top = df[(df["okr_level"] == -1) | ((df["okr_level"] == 1) & cls.isin(TOP_CODES))]
    fichas["n_top"] = top.groupby("ficha_id").size().reindex(fichas.index).fillna(0).astype(int)
    orph = df[(df["okr_level"].abs() >= 2) & df["parent_cord_id"].isna()]
    fichas["n_orphans"] = orph.groupby("ficha_id").size().reindex(fichas.index).fillna(0).astype(int)

    fichas["is_duplicate_of"] = fichas.index.map(DUPLICATES.get)
    notes = []
    for fid, row in fichas.iterrows():
        n = [SUSPICIOUS_NOTES.get(row["quipu_id"]), SUSPICIOUS_KH.get(row["okr_id"])]
        if row["n_orphans"]:
            n.append(f"{row['n_orphans']} subsidiarias huérfanas [D-09]")
        notes.append("; ".join(x for x in n if x) or None)
    fichas["suspicious_note"] = notes

    fichas["evaluable"] = (fichas["pct_values"] >= 50) & fichas["is_duplicate_of"].isna()
    fichas["strong_coverage"] = fichas["pct_values"] >= 80
    reasons = []
    for _, r in fichas.iterrows():
        rs = []
        if r["n_pendants"] == 0:
            rs.append("sin colgantes")
        elif r["pct_values"] < 50:
            rs.append(f"cobertura {r['pct_values']:.1f}% < 50% (C1)")
        if isinstance(r["is_duplicate_of"], str):
            rs.append(f"duplicado de {r['is_duplicate_of']} (C2)")
        reasons.append("; ".join(rs) or None)
    fichas["not_evaluable_reason"] = reasons
    return fichas


# --------------------------------------------------------------------------- modelo
# Bloques E3 (05 §1.2): recorded_order -> (bloque, macro).
MODEL_BLOCKS: list[tuple[str, str, range]] = [
    ("B01", "Estatal", range(1, 3)), ("B02", "Estatal", range(3, 5)), ("B03", "Estatal", range(5, 7)),
    ("B04", "Local", range(7, 11)), ("B05", "Local", range(11, 13)), ("B06", "Local", range(13, 14)),
    ("B07", "Local", range(14, 18)), ("B08", "Local", range(18, 19)), ("B09", "Local", range(19, 22)),
    ("B10", "otros", range(22, 25)), ("B11", "Estatal", range(25, 26)), ("B12", "Local", range(26, 27)),
]
BLOCK_NAMES = {
    "B01": "Albañiles + agricultores (Cuzco)", "B02": "Yanaconas y guarda de reyes",
    "B03": "Guarniciones Chachapoyas y Quito", "B04": "Cat. 1 Extractores", "B05": "Cat. 2 Tejedores",
    "B06": "Cat. 3 Pastores", "B07": "Cat. 4 Productores", "B08": "Cat. 5 Cazadores",
    "B09": "Cat. 6 Artesanos", "B10": "Local (otros): tambo, cargas, mujeres",
    "B11": "Guerra y hamacas", "B12": "Sembrar sin salir",
}


def _model_meta(c: pd.DataFrame, ficha_id: str, alias: str) -> pd.DataFrame:
    c["ficha_id"] = ficha_id
    c["okr_id"] = None
    c["alias"] = alias
    c["provenance"] = None
    c["museum"] = None
    c["total_value"] = c["total_value"].astype(float)
    return c


def load_model() -> pd.DataFrame:
    """Modelo OFICIAL (E1): data/processed/model_qu1001_cords.csv (subsidiarias 20 bajo c3, 10 bajo c4).

    Añade a las cuerdas de nivel 1:
    - `block` B01–B12 y `macro` (Estatal / Local / otros) según 05 §1.2 (E3);
    - `okr_group_id` = grupo de `model_group_spacing.csv` (Pitfall 16: los grupos del modelo están sólo en
      esa vista, okr_group_id es NULL en el CSV). Son ilustrativos (N5): peso bajo (P11).
    """
    c = pd.read_csv(MODEL_CSV, encoding="utf-8-sig")
    c = _model_meta(c, MODEL_FICHA, "Huánuco (modelo oficial V-CSV)")
    c["block"] = None
    c["macro"] = None
    lvl1 = c["okr_level"] == 1
    for b, m, rng in MODEL_BLOCKS:
        sel = lvl1 & c["recorded_order"].isin(list(rng))
        c.loc[sel, "block"] = b
        c.loc[sel, "macro"] = m
    grp = pd.read_csv(MODEL_GROUPS_CSV, encoding="utf-8-sig")
    for _, g in grp.iterrows():
        sel = lvl1 & c["recorded_order"].between(g["first_order"], g["last_order"])
        c.loc[sel, "okr_group_id"] = int(g["model_group"])
    return c


def load_model_murra() -> pd.DataFrame:
    """Variante V-Murra, SÓLO para la prueba de robustez V6 (E1). No es un segundo modelo.

    Se construye desde el modelo oficial aplicando la concordancia de 02 §2 (columna Murra/EN):
    - Murra 5 "guarda de sus armas" = 10 → colgante propio tras c4 (fila "(sub) / 5", sub 4.1 en V-CSV).
    - Murra 8 "guarda del cuerpo de Guaynacava" = 20 → colgante propio tras c6 (fila "(sub) / 8", sub 3.1).
    - Sin mineros: se eliminan QU1001 c7 (oro, 120) y c8 (plata, 60) (filas 7 y 8, D-03: sin número en Murra).
    - Cargadores de tambo c23 = 80 (fila 23, D-06: el testimonio dice 80; el CSV, 40).
    - Sal c16 = 60 (fila 16, D-04: "unas veces 60 y otras 45"; se toma 60).
    Resultado: 26 colgantes, sin subsidiarias, suma 3938 (05 §1).
    `block`: los bloques E3 se conservan por servicio; Murra 5 → B02 y Murra 8 → B03 por contigüidad
    (sigue a Quito en el testimonio). B04 queda con plumas y miel (120, 60).
    """
    m = load_model()
    lvl1 = m[m["okr_level"] == 1].copy()
    lvl1 = lvl1[~lvl1["recorded_order"].isin([7, 8])]
    lvl1.loc[lvl1["recorded_order"] == 23, "total_value"] = 80.0
    lvl1.loc[lvl1["recorded_order"] == 16, "total_value"] = 60.0
    subs = m[m["okr_level"] == 2].set_index("cord_id")

    def as_pendant(sub_id: str, after: int, block: str) -> dict:
        s = subs.loc[sub_id].to_dict()
        s.update(cord_id=f"{sub_id}:murra", okr_level=1, parent_cord_id=None, recorded_order=after + 0.5,
                 block=block, macro="Estatal",
                 okr_group_id=float(lvl1.loc[lvl1["recorded_order"] == after, "okr_group_id"].iloc[0]))
        return s
    extra = pd.DataFrame([as_pendant("huanuco:cord:4.1", 4, "B02"), as_pendant("huanuco:cord:3.1", 6, "B03")])
    out = pd.concat([lvl1, extra], ignore_index=True).sort_values("recorded_order")
    out["recorded_order"] = np.arange(1, len(out) + 1)
    out = _model_meta(out.reset_index(drop=True), MURRA_FICHA, "Huánuco V-Murra (sólo V6)")
    return out


def model_pendants(murra: bool = False) -> pd.DataFrame:
    """Colgantes ordenados del modelo (oficial o V-Murra) con las mismas columnas que pendants()."""
    m = load_model_murra() if murra else load_model()
    p = pendants(m)
    return p

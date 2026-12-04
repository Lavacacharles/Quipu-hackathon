"""Combinación explicable de similitudes (05 §2.1, E2). Sesión 2.

S_f = Σ_j w_j · s_fj / Σ_j w_j, con s = NaN → 0 (no evaluado no suma; 05 §0.4). Contribución de j =
w_j · s_fj / Σ w. Las s_fj se precalculan una vez (build_similarity.py) y `combine` sólo hace álgebra
matricial: el buscador puede recalcular el ranking en vivo al mover los pesos.

Puertas C1–C4 = banderas, nunca puntaje (05 §2.1).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

A, B, CR = 1.0, 0.5, 0.25

# Variable → (patrón, grupo de fuerza, peso por defecto, depende del orden, nota)
VARIABLES: dict[str, dict] = {
    "s_align":       dict(patron="P01", fuerza="A",  w=A,     orden=True,  nota="Smith-Waterman T9/T15, valores absolutos"),
    "s_align_rel":   dict(patron="P01", fuerza="B",  w=B,     orden=True,  nota="Exploratorio: candidato reescalado a la mediana del modelo (D-13, T3)"),
    "s_blocks12":    dict(patron="P05", fuerza="A",  w=A,     orden=True,  nota="12 bloques B01–B12 (E3), referencia principal"),
    "s_blocks5":     dict(patron="P05", fuerza="A/2", w=A / 2, orden=True,  nota="Nivel macro (5); comparte el peso de P05"),
    "s_blocks7":     dict(patron="P05", fuerza="A/2", w=A / 2, orden=True,  nota="7 grupos del modelo (ilustrativos, P11)"),
    "s_profile":     dict(patron="P02", fuerza="A",  w=A,     orden=True,  nota="Perfil log10 en 10 tramos"),
    "s_pairs":       dict(patron="P03", fuerza="A",  w=A,     orden=True,  nota="Pares iguales en posición homóloga (F1)"),
    "s_halves":      dict(patron="P04", fuerza="A",  w=A,     orden=True,  nota="Bipartición inicial/central + par final"),
    "s_round":       dict(patron="P06", fuerza="A",  w=A,     orden=False, nota="Vector de redondez 10/20/40/100"),
    "s_total":       dict(patron="P07", fuerza="B",  w=B,     orden=False, nota="Total ≈ k·1000 (o k·100 si < 500)"),
    "s_card":        dict(patron="P08", fuerza="B",  w=B,     orden=False, nota="n_pendants ≈ 26 (±3)"),
    "s_scale":       dict(patron="P09", fuerza="B",  w=B,     orden=False, nota="Mediana y rango log10"),
    "s_color_bound": dict(patron="P12", fuerza="Cr", w=CR,    orden=True,  nota="Cambios de color en límites de bloque"),
    "s_seriation":   dict(patron="P13", fuerza="Cr", w=CR,    orden=True,  nota="Grupos seriados"),
    "s_cycle":       dict(patron="P14", fuerza="Cr", w=CR,    orden=True,  nota="Ciclo de color"),
}
DEFAULT_WEIGHTS = {k: v["w"] for k, v in VARIABLES.items()}

# Pesos alternativos para la sensibilidad del top 10 (05 §2.1 "se publica con la sensibilidad").
ALT_WEIGHTS = {
    "por_defecto": DEFAULT_WEIGHTS,
    "solo_orden": {k: (v["w"] if v["orden"] and v["fuerza"] != "Cr" else 0.0) for k, v in VARIABLES.items()},
    "solo_bloques": {k: (1.0 if k.startswith("s_blocks") else 0.0) for k in VARIABLES},
    "sin_color": {k: (0.0 if v["fuerza"] == "Cr" else v["w"]) for k, v in VARIABLES.items()},
    "iguales": {k: 1.0 for k in VARIABLES},
    "solo_A": {k: (1.0 if v["fuerza"].startswith("A") else 0.0) for k, v in VARIABLES.items()},
}


def combine(S: pd.DataFrame, weights: dict | None = None, median: pd.Series | None = None) -> pd.DataFrame:
    """S: fichas × variables (s en [0, 1], NaN = no evaluado). Devuelve S_f, contribuciones y suma/resta.

    - contrib_<var> = w·s/Σw (NaN → 0).
    - `suman` / `restan`: variables cuyo s está por encima / por debajo de la mediana del corpus
      (median, por defecto la de S), ordenadas por |w·(s − mediana)|.
    """
    weights = weights or DEFAULT_WEIGHTS
    cols = [c for c in S.columns if c in weights]
    w = np.array([weights[c] for c in cols], float)
    X = S[cols].to_numpy(float)
    miss = np.isnan(X)
    X0 = np.where(miss, 0.0, X)
    tot = w.sum() or 1.0
    C = X0 * w / tot
    out = pd.DataFrame(C, index=S.index, columns=[f"contrib_{c}" for c in cols])
    out.insert(0, "S_f", C.sum(1))
    out.insert(1, "n_missing", miss.sum(1))
    med = (median if median is not None else S[cols].median()).reindex(cols).to_numpy(float)
    D = (X0 - np.nan_to_num(med)) * w
    up, down = [], []
    for row in D:
        o = np.argsort(-np.abs(row))
        up.append([cols[i] for i in o if row[i] > 1e-9 and w[cols.index(cols[i])] > 0][:5])
        down.append([cols[i] for i in o if row[i] < -1e-9 and w[cols.index(cols[i])] > 0][:5])
    out["suman"] = [", ".join(x) for x in up]
    out["restan"] = [", ".join(x) for x in down]
    return out


def gates(feat: pd.DataFrame) -> pd.DataFrame:
    """Puertas C1–C4 como banderas (05 §4). No puntúan."""
    g = pd.DataFrame(index=feat.index)
    g["C1_evaluable"] = feat["evaluable"].astype(bool)
    g["C1_fuerte"] = feat["strong_coverage"].astype(bool)
    g["C2_advertencia"] = feat["suspicious_note"].fillna(feat["is_duplicate_of"]).fillna("")
    g["C3_contable"] = feat["benford_cos"] >= 0.6
    g["C4_procedencia"] = feat["provenance"].fillna("sin procedencia")
    return g


def rank(scores: pd.DataFrame) -> pd.DataFrame:
    """Ranking derivado: sólo fichas evaluables (C1; `scores` ya trae las puertas), por S_f descendente."""
    r = scores[scores["C1_evaluable"]].sort_values("S_f", ascending=False)
    r["rank"] = np.arange(1, len(r) + 1)
    return r

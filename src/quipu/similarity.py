"""Similitud explicable POR VARIABLE contra el modelo oficial (05 §9.B, E2). Sesión 2.

Contrato:
- Cada función `s_*` recibe los colgantes ordenados de UNA ficha (salida de io.pendants) y una referencia
  `Ref` (modelo oficial por defecto, E1) y devuelve {"s": float en [0, 1] o NaN, "evidence": dict JSON}.
- s = NaN significa "no evaluable" (p. ej. menos cuerdas que bloques). En la combinación (scoring.py) un
  NaN vale 0 y se cuenta en `n_missing` (05 §0.4: vacío ≠ 0, no se premia lo que no se puede medir).
- Sólo se usa el ORDEN DE LAS FILAS, nunca recorded_order: todo se recalcula sobre fichas permutadas (V1).
- El color se usa sólo recodificado por orden de aparición dentro de la ficha (N1, N2, N9).

Tolerancias declaradas a priori (04 §4.1 "declarar la tolerancia"):
- T9  (02 §6): ±25 % en una cuota individual = coincidencia plena en el alineamiento.
- T15 (02 §6): huecos baratos (GAP = −0,25 frente a un match de +1).
- P04 (05 §2): ±10 % en bipartición.  P07 (05 §2): ±5 % de un múltiplo de 1000 / 100 es pleno.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import features as F
from . import io

TOL_T9 = math.log(1.25)       # T9: ±25 %
MISMATCH_SPAN = math.log(2.0)  # de ±25 % a ×2,5 el match cae linealmente de +1 a −1
GAP = -0.25                    # T15: huecos baratos
NULL_MATCH = 0.0               # NULL: no evaluado (ni suma ni resta)


# ----------------------------------------------------------------------------- referencia
@dataclass
class Ref:
    """Todo lo que se necesita del modelo, precalculado una vez."""
    values: np.ndarray
    blocks: list[str]
    services: list[str]
    colors: list
    q12: np.ndarray
    q5: np.ndarray
    q7: np.ndarray
    labels12: list[str]
    labels5: list[str]
    labels7: list[str]
    sizes12: list[int]
    feats: dict
    pair_rel: np.ndarray            # posiciones relativas de los pares iguales del modelo
    profile: np.ndarray             # perfil log10 en NBINS tramos de igual ancho
    color_bound_frac: float         # fracción de cambios de color en límites B01–B12 (R19: 11/13)
    self_align: float = 0.0
    extra: dict = field(default_factory=dict)


NBINS = 10
MACRO5 = [("M1 Estatal c1–6", ["B01", "B02", "B03"]), ("M2 Local c7–21", ["B04", "B05", "B06", "B07", "B08", "B09"]),
          ("M3 otros c22–24", ["B10"]), ("M4 Guerra c25", ["B11"]), ("M5 Sembrar c26", ["B12"])]


def _profile(v: np.ndarray, nbins: int = NBINS) -> np.ndarray:
    """Media de log10(v) en `nbins` tramos de igual ancho relativo (NULL excluidos; tramo vacío = NaN)."""
    n = len(v)
    edges = np.linspace(0, n, nbins + 1)
    out = np.full(nbins, np.nan)
    lv = np.log10(np.where(v > 0, v, np.nan))
    for b in range(nbins):
        seg = lv[int(math.floor(edges[b])):max(int(math.ceil(edges[b + 1])), int(math.floor(edges[b])) + 1)]
        seg = seg[np.isfinite(seg)]
        if len(seg):
            out[b] = seg.mean()
    return out


def _pair_positions(v: np.ndarray) -> np.ndarray:
    """Posición relativa (centro del par / (n−1)) de cada par adyacente igual; NULL rompe (decisión S1)."""
    n = len(v)
    idx = [i for i in range(n - 1) if np.isfinite(v[i]) and np.isfinite(v[i + 1]) and v[i] == v[i + 1]]
    return np.array([(i + 0.5) / max(n - 1, 1) for i in idx]), idx


def build_ref(p: pd.DataFrame | None = None, murra: bool = False) -> Ref:
    """Referencia a partir de los colgantes del modelo (oficial por defecto; V-Murra sólo para V6)."""
    if p is None:
        p = io.model_pendants(murra)
    v = p["total_value"].to_numpy(float)
    blocks = p["block"].tolist()
    total = np.nansum(v)
    labels12 = list(dict.fromkeys(blocks))
    sums12 = np.array([v[[b == lab for b in blocks]].sum() for lab in labels12])
    sizes12 = [blocks.count(lab) for lab in labels12]
    sums5 = np.array([sum(sums12[labels12.index(b)] for b in bs) for _, bs in MACRO5])
    g = p["okr_group_id"].tolist()
    labels7 = [f"G{int(x)}" for x in dict.fromkeys(g)]
    sums7 = np.array([v[[gg == x for gg in g]].sum() for x in dict.fromkeys(g)])
    services = [io.BLOCK_NAMES.get(b) for b in blocks]
    pr, _ = _pair_positions(v)
    feats = F.ficha_features(p)
    colors = F.recode_colors(p["color_token"].tolist())
    ch = [i for i in range(len(v) - 1) if colors[i] != colors[i + 1]]
    cb = sum(blocks[i] != blocks[i + 1] for i in ch) / len(ch) if ch else np.nan
    ref = Ref(values=v, blocks=blocks, services=services, colors=colors,
              q12=sums12 / total, q5=sums5 / total, q7=sums7 / total,
              labels12=labels12, labels5=[m for m, _ in MACRO5], labels7=labels7, sizes12=sizes12,
              feats=feats, pair_rel=pr, profile=_profile(v), color_bound_frac=cb)
    ref.self_align = _sw(v, v)[0]
    return ref


_REF: Ref | None = None


def official_ref() -> Ref:
    global _REF
    if _REF is None:
        _REF = build_ref()
    return _REF


# ----------------------------------------------------------------------------- P01 alineamiento
def match_score(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Similitud por log-ratio con tolerancia T9: +1 dentro de ±25 %, cae lineal hasta −1 en ×2,5. NULL → 0."""
    with np.errstate(divide="ignore", invalid="ignore"):
        lr = np.abs(np.log(np.where(a > 0, a, np.nan)[:, None] / np.where(b > 0, b, np.nan)[None, :]))
    m = np.where(lr <= TOL_T9, 1.0, 1.0 - 2.0 * np.clip((lr - TOL_T9) / MISMATCH_SPAN, 0, 1))
    return np.where(np.isfinite(lr), m, NULL_MATCH)


def _sw(a: np.ndarray, b: np.ndarray, gap: float = GAP) -> tuple[float, list[tuple[int, int, float]]]:
    """Smith-Waterman local (a = candidato, b = referencia). Devuelve (puntaje, pares alineados (i, j, m))."""
    n, m = len(a), len(b)
    if n == 0 or m == 0:
        return 0.0, []
    S = match_score(a, b)
    H = np.zeros((n + 1, m + 1))
    T = np.zeros((n + 1, m + 1), dtype=np.int8)  # 0 stop, 1 diag, 2 up, 3 left
    for i in range(1, n + 1):
        Si, Hp, Hi, Ti = S[i - 1], H[i - 1], H[i], T[i]
        for j in range(1, m + 1):
            d, u, l = Hp[j - 1] + Si[j - 1], Hp[j] + gap, Hi[j - 1] + gap
            if d >= u and d >= l and d > 0:
                Hi[j], Ti[j] = d, 1
            elif u >= l and u > 0:
                Hi[j], Ti[j] = u, 2
            elif l > 0:
                Hi[j], Ti[j] = l, 3
    i, j = np.unravel_index(int(np.argmax(H)), H.shape)
    score = float(H[i, j])
    pairs = []
    while i > 0 and j > 0 and T[i, j] != 0:
        t = T[i, j]
        if t == 1:
            pairs.append((i - 1, j - 1, float(S[i - 1, j - 1])))
            i, j = i - 1, j - 1
        elif t == 2:
            i -= 1
        else:
            j -= 1
    return score, pairs[::-1]


def s_align(p: pd.DataFrame, ref: Ref | None = None, scale: str = "abs") -> dict:
    """P01. Smith-Waterman tolerante (T9, T15) en orden directo e inverso (F23); se queda el mejor.

    scale="abs": valores tal cual (cuotas individuales, T9). scale="rel": el candidato se reescala para que
    su mediana sea la del modelo (exploratorio: compara la forma cuando la unidad difiere, D-13, T3).
    s = puntaje / puntaje del modelo contra sí mismo (05 §9.B). Evidencia: pares (orden del candidato ↔
    cuerda del modelo, bloque, servicio, valores, match), tramo, cobertura, dirección y nº de NULL.
    """
    ref = ref or official_ref()
    v = p["total_value"].to_numpy(float)
    if not np.isfinite(v).any():
        return {"s": np.nan, "evidence": {"reason": "sin valores"}}
    k = 1.0
    if scale == "rel":
        med = np.nanmedian(v)
        k = float(np.median(ref.values) / med) if med > 0 else 1.0
    best = None
    for direction, vv in (("directo", v), ("inverso", v[::-1])):
        sc, pairs = _sw(vv * k, ref.values)
        if best is None or sc > best[0]:
            best = (sc, pairs, direction)
    sc, pairs, direction = best
    n = len(v)
    ev_pairs = []
    for i, j, m in pairs:
        pos = i if direction == "directo" else n - 1 - i
        ev_pairs.append({"cand_pos": int(pos) + 1, "cand_value": None if not np.isfinite(v[pos]) else float(v[pos]),
                         "model_cord": int(j) + 1, "model_value": float(ref.values[j]), "block": ref.blocks[j],
                         "service": ref.services[j], "match": round(m, 3)})
    ok = [e for e in ev_pairs if e["match"] >= 1.0]
    return {"s": float(min(1.0, sc / ref.self_align)),
            "evidence": {"direction": direction, "scale_factor": round(k, 4), "score": round(sc, 3),
                         "self_score": ref.self_align,
                         "cand_span": [min(e["cand_pos"] for e in ev_pairs), max(e["cand_pos"] for e in ev_pairs)] if ev_pairs else None,
                         "model_span": [ev_pairs[0]["model_cord"], ev_pairs[-1]["model_cord"]] if ev_pairs else None,
                         "n_aligned": len(ev_pairs), "n_within_T9": len(ok),
                         "n_null_aligned": sum(e["cand_value"] is None for e in ev_pairs),
                         "coverage_model": len({e["model_cord"] for e in ok}) / len(ref.values),
                         "blocks_hit": sorted({e["block"] for e in ok}), "pairs": ev_pairs}}


# ----------------------------------------------------------------------------- P05 bloques
def segment_blocks(v: np.ndarray, q: np.ndarray) -> tuple[float, list[int]]:
    """Segmentación contigua óptima de v en len(q) bloques no vacíos, en orden, que minimiza Σ|p_b − q_b|.

    p_b = Σ(valores con dato del bloque) / Σ(valores con dato). Programación dinámica O(K·n²) vectorizada.
    Devuelve (L1, cortes) con cortes = índices de inicio de los bloques 2..K.
    """
    n, K = len(v), len(q)
    w = np.where(np.isfinite(v), v, 0.0)
    T = w.sum()
    cs = np.concatenate([[0.0], np.cumsum(w)]) / T
    INF = 1e18
    dp = np.full((K + 1, n + 1), INF)
    arg = np.zeros((K + 1, n + 1), dtype=int)
    dp[0, 0] = 0.0
    for k in range(1, K + 1):
        for j in range(k, n - (K - k) + 1):
            i = np.arange(k - 1, j)
            cand = dp[k - 1, i] + np.abs(cs[j] - cs[i] - q[k - 1])
            a = int(np.argmin(cand))
            dp[k, j] = cand[a]
            arg[k, j] = i[a]
    cuts, j = [], n
    for k in range(K, 0, -1):
        i = arg[k, j]
        cuts.append(i)
        j = i
    cuts = sorted(cuts)[1:]
    return float(dp[K, n]), cuts


def _s_blocks(p: pd.DataFrame, q: np.ndarray, labels: list[str], level: str) -> dict:
    v = p["total_value"].to_numpy(float)
    n, K = len(v), len(q)
    if n < K or not np.isfinite(v).any() or np.nansum(v) <= 0:
        return {"s": np.nan, "evidence": {"reason": f"{n} colgantes < {K} bloques" if n < K else "sin valores", "level": level}}
    l1, cuts = segment_blocks(v, q)
    bounds = [0] + cuts + [n]
    T = np.nansum(v)
    rows = []
    for b in range(K):
        seg = v[bounds[b]:bounds[b + 1]]
        s_ = float(np.nansum(seg))
        nn = int(np.isnan(seg).sum())
        rows.append({"block": labels[b], "cand_cords": [bounds[b] + 1, bounds[b + 1]], "n_cords": len(seg),
                     "sum": s_, "sum_text": f"≥ {s_:g} ({len(seg) - nn} de {len(seg)})" if nn else f"{s_:g}",
                     "incomplete": nn > 0, "prop": round(s_ / T, 4), "prop_model": round(float(q[b]), 4),
                     "diff": round(s_ / T - float(q[b]), 4)})
    return {"s": float(1 - l1 / 2), "evidence": {"level": level, "L1": round(l1, 4), "total": float(T),
                                                 "n_incomplete": sum(r["incomplete"] for r in rows), "blocks": rows}}


def s_blocks12(p, ref=None):
    """P05 (E3). 12 bloques B01–B12 (05 §1.2) con orden fijo; s = 1 − L1/2 de proporciones."""
    ref = ref or official_ref()
    return _s_blocks(p, ref.q12, ref.labels12, "12")


def s_blocks5(p, ref=None):
    """P05. Nivel macro (5): Estatal c1–6 / Local c7–21 / otros / Guerra / Sembrar."""
    ref = ref or official_ref()
    return _s_blocks(p, ref.q5, ref.labels5, "5")


def s_blocks7(p, ref=None):
    """P05 / P11. Los 7 grupos del modelo (ilustrativos, N5 / Pitfall 16)."""
    ref = ref or official_ref()
    return _s_blocks(p, ref.q7, ref.labels7, "7")


# ----------------------------------------------------------------------------- P02 perfil
def s_profile(p, ref=None):
    """P02. Correlación de Pearson del perfil log10 en 10 tramos de igual ancho relativo; s = (r + 1) / 2.

    Es independiente de la segmentación de bloques (evidencia distinta de P05). Mide la forma "en U"
    (R17) sin exigir la misma escala. NaN si < 5 cuerdas o < 4 tramos con dato.
    """
    ref = ref or official_ref()
    v = p["total_value"].to_numpy(float)
    if len(v) < 5:
        return {"s": np.nan, "evidence": {"reason": "< 5 colgantes"}}
    pc = _profile(v)
    ok = np.isfinite(pc) & np.isfinite(ref.profile)
    if ok.sum() < 4 or np.std(pc[ok]) == 0:
        return {"s": np.nan, "evidence": {"reason": "perfil plano o con < 4 tramos con dato",
                                          "profile": [None if not np.isfinite(x) else round(x, 3) for x in pc]}}
    r = float(np.corrcoef(pc[ok], ref.profile[ok])[0, 1])
    return {"s": (r + 1) / 2, "evidence": {"r": round(r, 4), "n_bins": int(ok.sum()),
                                           "profile_cand": [None if not np.isfinite(x) else round(x, 3) for x in pc],
                                           "profile_model": [round(x, 3) for x in ref.profile],
                                           "u_shape_cand": bool(F.f_u_profile(p).get("u_shape"))}}


# ----------------------------------------------------------------------------- P03 pares
PAIR_TOL = 1.5 / 25  # ±1,5 cuerdas en la escala del modelo (26 cuerdas → 25 intervalos)


def s_pairs(p, ref=None):
    """P03. Pares iguales en posiciones homólogas (posición relativa, ±1,5 cuerdas del modelo).

    Emparejamiento voraz por cercanía; s = F1 = 2·k / (n_cand + n_modelo). NULL rompe el par (S1).
    """
    ref = ref or official_ref()
    v = p["total_value"].to_numpy(float)
    pc, idx = _pair_positions(v)
    pm = ref.pair_rel
    used, hits = set(), []
    order = sorted(((abs(a - b), i, j) for i, a in enumerate(pc) for j, b in enumerate(pm)), key=lambda t: t[0])
    used_c = set()
    for d, i, j in order:
        if d > PAIR_TOL or i in used_c or j in used:
            continue
        used_c.add(i)
        used.add(j)
        hits.append({"cand_cords": [idx[i] + 1, idx[i] + 2], "value": float(v[idx[i]]), "model_pair_rel": round(float(pm[j]), 3)})
    denom = len(pc) + len(pm)
    return {"s": 2 * len(hits) / denom if denom else 0.0,
            "evidence": {"n_pairs_cand": len(pc), "n_pairs_model": len(pm), "n_matched": len(hits), "matched": hits}}


# ----------------------------------------------------------------------------- P04 mitades
def s_halves(p, ref=None):
    """P04. Media de dos sub-similitudes (tolerancia ±10 %, 05 P04):

    (a) balance del bloque inicial vs central: 1 − min(1, |bhs_head_c − bhs_head_m| / 0,10);
    (b) par final grande e igual (R8): 1 si las 2 últimas difieren ≤ 5 %, por 1 − |share_c − share_m|/share_m
        (share = peso del par final en el total; modelo 1000/4028).
    """
    ref = ref or official_ref()
    v = p["total_value"].to_numpy(float)
    if len(v) < 4 or np.isfinite(v).sum() < 3:
        return {"s": np.nan, "evidence": {"reason": "< 4 colgantes"}}
    h = F.f_half_split(p)
    hm = ref.feats["best_half_split_head"]
    a = np.nan if not np.isfinite(h.get("best_half_split_head", np.nan)) else 1 - min(1, abs(h["best_half_split_head"] - hm) / 0.10)
    T = np.nansum(v)
    t1, t2 = v[-2], v[-1]
    sm = (ref.values[-1] + ref.values[-2]) / ref.values.sum()
    if np.isfinite(t1) and np.isfinite(t2) and T > 0 and max(t1, t2) > 0:
        eq = abs(t1 - t2) / max(t1, t2) <= 0.05
        sc = (t1 + t2) / T
        b = float(eq) * max(0.0, 1 - abs(sc - sm) / sm)
    else:
        eq, sc, b = None, None, 0.0
    s = np.nanmean([a, b]) if np.isfinite(a) else b / 2
    return {"s": float(s), "evidence": {"best_half_split_head": h.get("best_half_split_head"), "model": hm,
                                        "head_cut_rel": h.get("half_cut_head"), "head_ratio": h.get("half_ratio_head"),
                                        "tail_equal": eq, "tail_share": None if sc is None else round(sc, 4),
                                        "tail_share_model": round(sm, 4), "s_head": a, "s_tail": b}}


# ----------------------------------------------------------------------------- P06 redondez
ROUND_KEYS = ["pct_mult10", "pct_mult20", "pct_mult40", "pct_mult100"]


def s_round(p, ref=None):
    """P06. 1 − media |pct_c − pct_m| / 100 sobre múltiplos de 10, 20, 40 y 100 (vector completo, S1).

    No depende del orden (distribución): sirve de control en V7.
    """
    ref = ref or official_ref()
    r = F.f_roundness(p)
    if not all(np.isfinite(r.get(k, np.nan)) for k in ROUND_KEYS):
        return {"s": np.nan, "evidence": {"reason": "sin valores"}}
    d = {k: round(r[k] - ref.feats[k], 2) for k in ROUND_KEYS}
    return {"s": float(1 - np.mean([abs(x) for x in d.values()]) / 100),
            "evidence": {"cand": {k: round(r[k], 2) for k in ROUND_KEYS}, "model": {k: round(ref.feats[k], 2) for k in ROUND_KEYS},
                         "diff": d, "mode_v": r.get("mode_v"), "mode_count": r.get("mode_count")}}


# ----------------------------------------------------------------------------- P07–P09
def s_total(p, ref=None):
    """P07. Cercanía del total a un múltiplo de 1000 (huaranga) si Σ ≥ 500, si no a un múltiplo de 100
    (pachaka) (corrige el sesgo de dist_round_1000 en totales pequeños, S1). Pleno dentro de ±5 %, cae a 0
    en ±15 %. Si hay NULL el total es una cota inferior (05 §0.4) y se marca."""
    v = p["total_value"].to_numpy(float)
    if not np.isfinite(v).any():
        return {"s": np.nan, "evidence": {"reason": "sin valores"}}
    T = float(np.nansum(v))
    unit = 1000 if T >= 500 else 100
    k = max(1, round(T / unit))
    d = abs(T - k * unit) / T if T > 0 else 1.0
    s = 1.0 if d <= 0.05 else max(0.0, 1 - (d - 0.05) / 0.10)
    nn = int(np.isnan(v).sum())
    return {"s": s, "evidence": {"total": T, "total_text": f"≥ {T:g} ({len(v) - nn} de {len(v)})" if nn else f"{T:g}",
                                 "nearest": k * unit, "unit": unit, "rel_dist": round(d, 4), "incomplete": nn > 0}}


def s_card(p, ref=None):
    """P08. Cardinalidad: pleno si |ln(n/26)| ≤ ln(29/26) (±3, 05 P08), cae a 0 al doble/mitad adicional."""
    ref = ref or official_ref()
    n = len(p)
    m = len(ref.values)
    if n == 0:
        return {"s": np.nan, "evidence": {"reason": "sin colgantes"}}
    d = abs(math.log(n / m))
    s = 1.0 if d <= math.log(29 / 26) else max(0.0, 1 - (d - math.log(29 / 26)) / math.log(2))
    return {"s": s, "evidence": {"n_pendants": n, "model": m}}


def s_scale(p, ref=None):
    """P09. Media de: 1 − min(1, |log10(mediana_c / mediana_m)|) y 1 − min(1, |log_range_c − log_range_m|)."""
    ref = ref or official_ref()
    m = F.f_magnitude(p)
    med, lr = m.get("median_v", np.nan), m.get("log_range", np.nan)
    if not np.isfinite(med) or med <= 0:
        return {"s": np.nan, "evidence": {"reason": "sin valores"}}
    a = 1 - min(1.0, abs(math.log10(med / ref.feats["median_v"])))
    b = 1 - min(1.0, abs(lr - ref.feats["log_range"])) if np.isfinite(lr) else 0.0
    return {"s": (a + b) / 2, "evidence": {"median_v": med, "median_model": ref.feats["median_v"],
                                           "log_range": lr, "log_range_model": ref.feats["log_range"], "s_median": a, "s_range": b}}


# ----------------------------------------------------------------------------- color relativo
def s_color_bound(p, ref=None, cuts: list[int] | None = None):
    """P12. Fracción de cambios de color (recodificado, N1) que caen en límites de bloque.

    Los límites son los de la segmentación óptima B01–B12 (P05) del propio candidato; el modelo tiene
    11 de 13 (R19). s = 1 − |f_c − f_m|. Evidencia: también la fracción con los grupos OKR (S1).
    """
    ref = ref or official_ref()
    codes = F.recode_colors(p["color_token"].tolist())
    n = len(codes)
    ch = [i for i in range(n - 1) if codes[i] is not None and codes[i + 1] is not None and codes[i] != codes[i + 1]]
    if not ch:
        return {"s": np.nan, "evidence": {"reason": "sin cambios de color"}}
    if cuts is None:
        b = s_blocks12(p, ref)
        if not np.isfinite(b["s"]):
            return {"s": np.nan, "evidence": {"reason": "sin segmentación B01–B12"}}
        cuts = [r["cand_cords"][0] - 1 for r in b["evidence"]["blocks"][1:]]
    cutset = {c - 1 for c in cuts}  # cambio entre i e i+1 está en límite si i+1 es inicio de bloque
    at = [i for i in ch if i in cutset]
    f = len(at) / len(ch)
    return {"s": 1 - abs(f - ref.color_bound_frac),
            "evidence": {"n_changes": len(ch), "n_at_block_bounds": len(at), "frac": round(f, 4),
                         "frac_model": round(ref.color_bound_frac, 4),
                         "changes_at_bounds_cords": [i + 1 for i in at][:50]}}


def s_seriation(p, ref=None):
    """P13. Fracción de grupos OKR (≥ 2 cuerdas) seriados; el modelo es seriado (= 1). s = frac_seriated."""
    c = F.f_color(p)
    f = c.get("frac_seriated", np.nan)
    return {"s": float(f) if np.isfinite(f) else np.nan,
            "evidence": {"frac_seriated": f, "n_groups_eval": c.get("n_groups_color_eval"),
                         "n_color_bands_ge4": c.get("n_color_bands_ge4")}}


def s_cycle(p, ref=None):
    """P14. Cercanía del exceso de ciclo de color: 1 − min(1, |lift_c − lift_m| / 0,5)."""
    ref = ref or official_ref()
    c = F.f_color(p)
    lift = c.get("cycle_lift", np.nan)
    if not np.isfinite(lift):
        return {"s": np.nan, "evidence": {"reason": "sin colores suficientes"}}
    lm = ref.feats["cycle_lift"]
    return {"s": 1 - min(1.0, abs(lift - lm) / 0.5),
            "evidence": {"cycle_period": c.get("cycle_period"), "cycle_lift": lift, "model_period": ref.feats["cycle_period"],
                         "model_lift": lm}}


# ----------------------------------------------------------------------------- todo
def all_similarities(p: pd.DataFrame, ref: Ref | None = None) -> dict[str, dict]:
    """Todas las similitudes de 05 §9.B para una ficha (comparte la segmentación B01–B12 con P12)."""
    ref = ref or official_ref()
    p = p.reset_index(drop=True)
    out = {"s_align": s_align(p, ref, "abs"), "s_align_rel": s_align(p, ref, "rel")}
    out["s_blocks12"] = s_blocks12(p, ref)
    out["s_blocks5"] = s_blocks5(p, ref)
    out["s_blocks7"] = s_blocks7(p, ref)
    for fn in (s_profile, s_pairs, s_halves, s_round, s_total, s_card, s_scale):
        out[fn.__name__] = fn(p, ref)
    b = out["s_blocks12"]
    cuts = [r["cand_cords"][0] - 1 for r in b["evidence"]["blocks"][1:]] if np.isfinite(b["s"]) else None
    out["s_color_bound"] = s_color_bound(p, ref, cuts) if cuts is not None else {"s": np.nan, "evidence": {"reason": "sin segmentación B01–B12"}}
    out["s_seriation"] = s_seriation(p, ref)
    out["s_cycle"] = s_cycle(p, ref)
    return out


# ----------------------------------------------------------------------------- V4: khipu contra khipu
def align_local(a: np.ndarray, b: np.ndarray) -> dict:
    """Smith-Waterman tolerante entre dos khipus (V4). Normaliza por el menor autopuntaje; directo e inverso."""
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    best = max(((_sw(x, b)[0], d) for d, x in (("directo", a), ("inverso", a[::-1]))), key=lambda t: t[0])
    sa = float(np.isfinite(a).sum())
    sb = float(np.isfinite(b).sum())
    norm = min(sa, sb) or 1.0
    return {"s": best[0] / norm, "score": best[0], "direction": best[1]}

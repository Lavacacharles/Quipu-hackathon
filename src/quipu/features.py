"""Variables intrínsecas por ficha (docs/kb/05_catalogo_patrones.md §9.A).

Contrato común de todas las funciones `f_*`:
- Entrada: DataFrame de colgantes de UNA ficha, ya ordenados (salida de io.pendants filtrada por ficha).
  Sólo se usa el ORDEN DE LAS FILAS, nunca recorded_order: así toda función puede recalcularse sobre una
  ficha permutada (V1), barajando las filas como tuplas (valor, color, grupo, subsidiarias).
- Salida: dict plano {variable: valor}. Las listas se devuelven como texto JSON (evidencia).
- NULL ≠ 0 (05 §0.4, Pitfall 6): se calcula sobre las cuerdas con valor y se informa la cobertura.
- Adyacencia (decisión del equipo, S1): un NULL ROMPE la adyacencia. Las variables de secuencia
  informan además, con un booleano, si algún NULL rompió un par o una suma (`*_null_break`).
- Columnas usadas: total_value, color_token, okr_group_id, sub_n, sub_sum, desc_n.
"""
from __future__ import annotations

import json
import math
from collections import Counter

import numpy as np
import pandas as pd

BENFORD = np.log10(1 + 1 / np.arange(1, 10))


def _vals(p: pd.DataFrame) -> np.ndarray:
    return p["total_value"].to_numpy(dtype=float)


def _js(x) -> str:
    return json.dumps(x, ensure_ascii=False)


# ----------------------------------------------------------------------------- conteos
def f_counts(p: pd.DataFrame) -> dict:
    """Cardinalidad (P08) y cobertura (C1).

    P08: n_pendants en 20–35 es filtro blando; el modelo tiene 26 [R1; L-P14; 02 §7].
    C1: pct_values = % de colgantes con valor (≥50 evaluable, ≥80 fuerte) [Pitfall 6, 9, 15].
    n_subs = descendientes de los colgantes (todos los niveles); el modelo tiene 2 [R2, débil].
    """
    n = len(p)
    nv = int(p["total_value"].notna().sum())
    return {"n_pendants": n, "n_valued": nv, "pct_values": 100 * nv / n if n else np.nan,
            "n_subs": int(p["desc_n"].sum()) if "desc_n" in p else 0,
            "n_pendants_with_subs": int((p["sub_n"] > 0).sum()) if "sub_n" in p else 0}


# ----------------------------------------------------------------------------- total
def f_total(p: pd.DataFrame) -> dict:
    """Total decimal redondo (P07).

    total_sum = Σv sobre colgantes con valor (reportar con la cobertura: "≥ x (n de m)", Pitfall 6).
    dist_round_1000 = min_k |Σ − k·1000| / Σ (k ≥ 1), idem para 100 (huarangas y pachakas).
    Modelo: 4028 ≈ 4000 → 0,007 [R23; L-P08; M-05 p. 79].
    total_sum_with_subs: Σv + todas las subsidiarias (todos los niveles) de los colgantes, por separado
    (Pitfall 7). No incluye las subsidiarias de cuerdas superiores T.
    """
    v = _vals(p)
    s = float(np.nansum(v)) if np.isfinite(v).any() else np.nan

    def dist(unit: int) -> float:
        if not s or np.isnan(s):
            return np.nan
        k = max(1, round(s / unit))
        return abs(s - k * unit) / s
    subs = float(p["desc_sum"].fillna(0).sum()) if "desc_sum" in p else 0.0
    return {"total_sum": s, "total_sum_with_subs": s + subs if not np.isnan(s) else np.nan,
            "total_complete": bool(np.isfinite(v).all()) if len(v) else False,
            "dist_round_1000": dist(1000), "dist_round_100": dist(100),
            "nearest_1000": max(1, round(s / 1000)) * 1000 if s and not np.isnan(s) else np.nan}


# ----------------------------------------------------------------------------- magnitud
def f_magnitude(p: pd.DataFrame) -> dict:
    """Escala de magnitud (P09).

    median_v, mean_v, max_v y log_range = log10(max/min) sobre valores disponibles.
    El modelo está en cientos: mediana 60, rango 40–500 → log_range 1,10 [R3; K-P09 (F06); K-05, K-23].
    Uso: contexto/filtro blando (los valores absolutos no son comparables, D-13).
    """
    v = _vals(p)
    v = v[np.isfinite(v)]
    if not len(v):
        return {"median_v": np.nan, "mean_v": np.nan, "max_v": np.nan, "log_range": np.nan}
    return {"median_v": float(np.median(v)), "mean_v": float(v.mean()), "max_v": float(v.max()),
            "log_range": float(np.log10(v.max() / v.min()))}


# ----------------------------------------------------------------------------- redondez
def f_roundness(p: pd.DataFrame) -> dict:
    """Valores redondos y unidad modal (P06).

    pct_mult{10,20,40,100} = % de valores disponibles múltiplos de k (decadecimal_prop = pct_mult10/100).
    mode_v, mode_count, mode_share: valor modal (empate → el menor). Modelo: 96/88/69/27 %; moda 40 (×10)
    [R4, R5; M-05 p. 81–82; K-P10 (F05) K-37; L-P08]. Caveat KFG: redondo ≠ estatal (K-40).
    """
    v = _vals(p)
    v = v[np.isfinite(v)]
    out = {}
    for k in (10, 20, 40, 100):
        out[f"pct_mult{k}"] = 100 * float(np.mean(v % k == 0)) if len(v) else np.nan
    if len(v):
        cnt = Counter(v.tolist())
        top = max(cnt.values())
        mode = min(x for x, c in cnt.items() if c == top)
        out.update(mode_v=float(mode), mode_count=int(top), mode_share=top / len(v),
                   n_distinct_values=len(cnt))
    else:
        out.update(mode_v=np.nan, mode_count=0, mode_share=np.nan, n_distinct_values=0)
    return out


# ----------------------------------------------------------------------------- pares iguales
def f_equal_pairs(p: pd.DataFrame) -> dict:
    """Pares adyacentes iguales y rachas (P03).

    n_equal_adjacent = #{i : v[i] = v[i+1]}, ambos con valor (un NULL rompe la adyacencia).
    Magnitud RELATIVA de los pares (decisión S1: no se usa un umbral absoluto de "grande", D-13):
      pair_mass_share = Σ v de las cuerdas que participan en algún par / Σv;
      pair_rank_mean  = percentil medio (0–1) del valor de los pares dentro de la ficha.
    Posiciones normalizadas pos/(n-1) y banderas de par al inicio (pos 0–1) y al final (n-2, n-1).
    max_run = racha más larga de valores iguales consecutivos; n_runs_ge3.
    pairs_null_break = True si existe v[i] = v[j], j > i+1, con sólo NULL entre ambos (par roto por NULL).
    Modelo: 400/400, 150/150, 200/200, 500/500 y rachas de 40 [R6, R7, R8, R16; F15; K-P13 K-11; K-P33].
    El conteo bruto se infla con valores repetidos (40): se contrasta con permutación en S3 (V1).
    """
    v = _vals(p)
    n = len(v)
    idx = [i for i in range(n - 1) if np.isfinite(v[i]) and v[i] == v[i + 1]]
    fin = v[np.isfinite(v)]
    total = fin.sum() if len(fin) else np.nan
    members = sorted({j for i in idx for j in (i, i + 1)})
    ranks = pd.Series(fin).rank(pct=True) if len(fin) else pd.Series(dtype=float)
    rank_of = {}
    if len(fin):
        for val, r in zip(fin, ranks):
            rank_of[val] = r
    # rachas
    max_run, runs_ge3, run = (1 if len(fin) else 0), 0, 1
    for i in range(1, n):
        if np.isfinite(v[i]) and v[i] == v[i - 1]:
            run += 1
        else:
            runs_ge3 += run >= 3
            run = 1
        max_run = max(max_run, run)
    runs_ge3 += run >= 3
    # pares rotos por NULL
    broken = 0
    last_i = None
    for i in range(n):
        if np.isfinite(v[i]):
            if last_i is not None and i - last_i > 1 and v[i] == v[last_i]:
                broken += 1
            last_i = i
    den = max(n - 1, 1)
    return {
        "n_equal_adjacent": len(idx),
        "equal_adjacent_rate": len(idx) / max(sum(np.isfinite(v[i]) and np.isfinite(v[i + 1]) for i in range(n - 1)), 1),
        "pos_equal_adjacent": _js([round(i / den, 3) for i in idx]),
        "equal_pair_values": _js([float(v[i]) for i in idx]),
        "pair_mass_share": float(v[members].sum() / total) if members and total else 0.0,
        "pair_rank_mean": float(np.mean([rank_of[v[i]] for i in idx])) if idx else np.nan,
        "equal_pair_at_start": bool(0 in idx), "equal_pair_at_end": bool((n - 2) in idx),
        "max_run": int(max_run), "n_runs_ge3": int(runs_ge3),
        "n_pairs_null_break": int(broken), "pairs_null_break": bool(broken),
    }


# ----------------------------------------------------------------------------- perfil U
def _segment3(logv: np.ndarray, valid: np.ndarray, min_len: int = 2) -> tuple[int, int] | None:
    """Cortes (a, b) que minimizan la SSE de log10 v en 3 tramos contiguos [0,a) [a,b) [b,n).

    Cada tramo debe tener ≥ min_len cuerdas y ≥ 1 cuerda con valor. Programación exhaustiva O(n²)
    con sumas prefijas (n ≤ ~1400).
    """
    n = len(logv)
    if n < 3 * min_len:
        return None
    x = np.where(valid, logv, 0.0)
    c1 = np.concatenate([[0], np.cumsum(x)])
    c2 = np.concatenate([[0], np.cumsum(x * x)])
    cn = np.concatenate([[0], np.cumsum(valid.astype(int))])

    def sse(i, j):  # i, j escalares o arrays
        k = cn[j] - cn[i]
        s = c1[j] - c1[i]
        with np.errstate(divide="ignore", invalid="ignore"):
            r = (c2[j] - c2[i]) - s * s / k
        return np.where(k > 0, r, np.inf)
    idx = np.arange(n + 1)
    first = sse(np.zeros(n + 1, int), idx)
    last = sse(idx, np.full(n + 1, n))
    best, cut = np.inf, None
    for a in range(min_len, n - 2 * min_len + 1):
        if not np.isfinite(first[a]):
            continue
        b = np.arange(a + min_len, n - min_len + 1)
        tot = first[a] + sse(np.full(len(b), a), b) + last[b]
        j = int(np.argmin(tot))
        if tot[j] < best:
            best, cut = float(tot[j]), (a, int(b[j]))
    return cut


def f_u_profile(p: pd.DataFrame, min_len: int = 2) -> dict:
    """Perfil de magnitud "en U" (P02). Dos métodos (decisión S1: ambos, óptimo como principal).

    Principal: 3 tramos contiguos óptimos (mínima SSE de log10 v; tramos ≥ min_len cuerdas).
      u_seg_mean{1,2,3} = media del tramo / media global (valores disponibles).
      u_contrast = log10(min(m1, m3) / m2): > 0 si es U (alto-bajo-alto). u_shape = m1 > m2 < m3.
      u_cuts = posiciones de corte normalizadas (evidencia).
    Secundario: tercios fijos u_tert{1,2,3} (media del tercio / media global) y u_tert_contrast.
    Modelo: tramos c1–6 | c7–24 | c25–26 = 250 / 85 / 500 [R17, R8, R9 M-05; L-P13 L-05].
    """
    v = _vals(p)
    n = len(v)
    valid = np.isfinite(v) & (v > 0)
    out = {k: np.nan for k in ["u_seg_mean1", "u_seg_mean2", "u_seg_mean3", "u_contrast",
                               "u_tert1", "u_tert2", "u_tert3", "u_tert_contrast"]}
    out.update(u_shape=False, u_cuts=_js([]))
    if valid.sum() < 3:
        return out
    gmean = v[valid].mean()

    def seg_mean(i, j):
        s = v[i:j][valid[i:j]]
        return s.mean() / gmean if len(s) else np.nan

    def contrast(a, b, c):
        if any(np.isnan(x) for x in (a, b, c)) or b <= 0:
            return np.nan
        return float(np.log10(min(a, c) / b))
    cut = _segment3(np.log10(np.where(valid, v, 1.0)), valid, min_len)
    if cut:
        a, b = cut
        m = [seg_mean(0, a), seg_mean(a, b), seg_mean(b, n)]
        out.update(u_seg_mean1=m[0], u_seg_mean2=m[1], u_seg_mean3=m[2], u_contrast=contrast(*m),
                   u_shape=bool(m[0] > m[1] < m[2]), u_cuts=_js([a, b]))
    t = [0, round(n / 3), round(2 * n / 3), n]
    mt = [seg_mean(t[i], t[i + 1]) for i in range(3)]
    out.update(u_tert1=mt[0], u_tert2=mt[1], u_tert3=mt[2], u_tert_contrast=contrast(*mt))
    return out


# ----------------------------------------------------------------------------- bipartición
def _best_split(v: np.ndarray) -> tuple[float, int | None, float]:
    """min_k |Σv[:k] − Σv[k:]| / Σv sobre los valores disponibles (NULL = desconocido, no 0)."""
    x = np.where(np.isfinite(v), v, 0.0)
    s = x.sum()
    if len(v) < 2 or s <= 0:
        return np.nan, None, np.nan
    cs = np.cumsum(x)[:-1]
    d = np.abs(cs - (s - cs)) / s
    k = int(np.argmin(d))
    return float(d[k]), k + 1, float(cs[k] / (s - cs[k])) if s - cs[k] > 0 else np.nan


def f_half_split(p: pd.DataFrame) -> dict:
    """Bipartición contigua (P04).

    best_half_split = min_k |Σv[:k] − Σv[k:]| / Σv; half_cut = k (nº de cuerdas a la izquierda, normalizado);
    half_ratio = izquierda / derecha en ese corte.
    Dos niveles: tail_pair_equal = (v[n-2] = v[n-1]); best_half_split_head = mismo cálculo sin las 2 últimas
    cuerdas (bloque inicial frente al central, más el par final).
    Modelo: corte óptimo tras c10 (1860 | 2168, 0,076); sin el par final, c1–6 | c7–24 = 1500 | 1528;
    par final 500 | 500 [R10, R11; K-P14 (F10) K-12; pista de los organizadores].
    half_null_inside = True si hay NULL (las sumas parciales son cotas inferiores).
    """
    v = _vals(p)
    n = len(v)
    d, k, r = _best_split(v)
    dh, kh, rh = _best_split(v[:-2]) if n >= 4 else (np.nan, None, np.nan)
    tail = bool(n >= 2 and np.isfinite(v[-1]) and v[-1] == v[-2])
    return {"best_half_split": d, "half_cut": k / n if k else np.nan, "half_ratio": r,
            "tail_pair_equal": tail, "best_half_split_head": dh,
            "half_cut_head": kh / (n - 2) if kh else np.nan, "half_ratio_head": rh,
            "half_null_inside": bool(np.isnan(v).any())}


# ----------------------------------------------------------------------------- grupos
def contiguous_blocks(p: pd.DataFrame, col: str) -> list[dict]:
    """Bloques contiguos por una etiqueta (okr_group_id, block, macro…), en el orden de las filas.

    Devuelve por bloque: label, start, size, sum (sólo valores disponibles), n_valued, complete.
    Un bloque con NULL es incompleto y su suma es una cota inferior (Pitfall 6).
    Etiqueta 0 o NULL en okr_group_id = "sin grupo" (01 §2.4): se forma un bloque aparte igualmente.
    """
    labels = p[col].tolist()
    v = _vals(p)
    out, start = [], 0
    for i in range(1, len(labels) + 1):
        if i == len(labels) or labels[i] != labels[start] and not (pd.isna(labels[i]) and pd.isna(labels[start])):
            seg = v[start:i]
            fin = np.isfinite(seg)
            out.append({"label": labels[start], "start": start, "size": i - start,
                        "sum": float(seg[fin].sum()), "n_valued": int(fin.sum()), "complete": bool(fin.all())})
            start = i
    return out


def f_groups(p: pd.DataFrame, col: str = "okr_group_id") -> dict:
    """Número y tamaño de grupos (P11), con okr_group_id (agrupación del investigador, Pitfall 10).

    Grupos = tramos contiguos de igual okr_group_id > 0 (las cuerdas con 0 = "sin grupo" no cuentan).
    group_sizes, group_sums (cota inferior si incompleto), group_props = suma/Σ, n_groups_incomplete.
    Modelo (vista model_group_spacing, Pitfall 16): 7 grupos, tamaños [2,4,6,9,3,1,1],
    sumas [800,700,800,580,148,500,500]. Peso bajo: los grupos del modelo son ilustrativos (N5, D-09)
    [K-P01, K-P02 (F01); L-P03; 04 §3].
    """
    bl = [b for b in contiguous_blocks(p, col) if pd.notna(b["label"]) and b["label"] != 0]
    tot = sum(b["sum"] for b in bl)
    sizes = [b["size"] for b in bl]
    return {"n_groups": len(bl), "group_sizes": _js(sizes),
            "group_sums": _js([b["sum"] for b in bl]),
            "group_props": _js([round(b["sum"] / tot, 4) if tot else None for b in bl]),
            "group_size_mode": Counter(sizes).most_common(1)[0][0] if sizes else np.nan,
            "group_size_median": float(np.median(sizes)) if sizes else np.nan,
            "n_groups_incomplete": sum(not b["complete"] for b in bl),
            "n_ungrouped": int(((p[col] == 0) | p[col].isna()).sum())}


# ----------------------------------------------------------------------------- sumas
def f_pp_sums(p: pd.DataFrame, min_addends: int = 3, min_sum: float = 11, window: int = 250) -> dict:
    """Sumas colgante-colgante simples (P10; KFG F08 / K-P12, K-06; lateralidad K-P29).

    Para cada cuerda i con v[i] ≥ min_sum se buscan sumandos CONTIGUOS e INMEDIATAMENTE adyacentes:
    a la derecha v[i+1..k] o a la izquierda v[j..i-1], con ≥ min_addends sumandos, longitud ≤ window y
    coincidencia exacta (KFG: sin off-by-one). Simplificación documentada: el rango de sumandos empieza
    junto a la cuerda suma. Decisión S1: un NULL corta la búsqueda (no se salta como en KFG).
    n_pp_sums = nº de cuerdas suma; handedness_R = fracción con sumandos a la derecha (KFG: ~60/40, V8);
    pp_null_break = True si la búsqueda de alguna cuerda se detuvo en un NULL sin haber encontrado suma.
    Tipológico, no requisito: el modelo casi no tiene sumas (L-P04, L-P05).
    """
    v = _vals(p)
    n = len(v)
    right = left = 0
    broke = False
    evidence = []
    for i in range(n):
        if not (np.isfinite(v[i]) and v[i] >= min_sum):
            continue
        found = False
        for direction in (1, -1):
            acc, cnt, j = 0.0, 0, i + direction
            while 0 <= j < n and cnt < window:
                if not np.isfinite(v[j]):
                    if not found:
                        broke = True
                    break
                acc += v[j]
                cnt += 1
                if acc == v[i] and cnt >= min_addends:
                    found = True
                    right += direction == 1
                    left += direction == -1
                    evidence.append([i, j])
                    break
                if acc > v[i]:
                    break
                j += direction
            if found:
                break
    tot = right + left
    return {"n_pp_sums": tot, "pp_sum_rate": tot / max(int(np.isfinite(v).sum()), 1),
            "handedness_R": right / tot if tot else np.nan, "pp_sums_evidence": _js(evidence[:50]),
            "pp_null_break": broke}


# ----------------------------------------------------------------------------- color
def recode_colors(tokens: list) -> list:
    """Recodifica tokens de color por orden de aparición DENTRO de la ficha (N1: nunca códigos absolutos).

    Ej.: [W, W:KB, KB, KB, W] → [0, 1, 2, 2, 0]. NULL → None.
    """
    seen: dict = {}
    out = []
    for t in tokens:
        if t is None or (isinstance(t, float) and np.isnan(t)):
            out.append(None)
            continue
        if t not in seen:
            seen[t] = len(seen)
        out.append(seen[t])
    return out


def f_color(p: pd.DataFrame, boundary_col: str = "okr_group_id", max_period: int = 8) -> dict:
    """Color relativo recodificado por orden de aparición (P12–P14). Nunca se comparan códigos (N1, N2).

    Token = patrón completo normalizado (decisión S1: W:KB ≠ W), ver io.normalize_color.
    - n_colors_rel: nº de tokens distintos (descriptivo; NO es medida de similitud, N2).
    - color_change_rate: cambios de color entre vecinos / pares de vecinos con color conocido.
    - color_change_at_bound (P12): fracción de cambios que caen en un límite de `boundary_col`
      (okr_group_id en el corpus). Modelo con bloques B01–B12: 11 de 13 [R19; L-P12; K-P08, K-P25].
    - frac_seriated (P13): grupos de ≥ 2 cuerdas con > 1 token / grupos de ≥ 2 cuerdas (KFG banded si
      nunique == 1; los grupos de 1 cuerda no se pueden clasificar y se excluyen) [K-P05, K-P22 (F02, F04); L-P10].
    - n_color_bands_ge4: rachas de ≥ 4 cuerdas consecutivas con el mismo token (F04, K-16).
    - cycle_period / cycle_score (P14): periodo p ∈ [2, max_period] que maximiza mean(c[i] = c[i+p]);
      cycle_lift = cycle_score − Σ f_k² (coincidencia esperada al azar con las frecuencias de la ficha)
      [R20; K-P23 (F03); Puruchuco UR063 K-40].
    - color_coverage: % de colgantes con color.
    """
    codes = recode_colors(p["color_token"].tolist())
    n = len(codes)
    known = [c for c in codes if c is not None]
    out = {"n_colors_rel": len(set(known)), "color_coverage": 100 * len(known) / n if n else np.nan}
    pairs = [(i, codes[i], codes[i + 1]) for i in range(n - 1) if codes[i] is not None and codes[i + 1] is not None]
    changes = [i for i, a, b in pairs if a != b]
    out["color_change_rate"] = len(changes) / len(pairs) if pairs else np.nan
    out["n_color_changes"] = len(changes)
    if boundary_col in p:
        lab = p[boundary_col].tolist()
        at = [i for i in changes if lab[i] != lab[i + 1]]
        out["color_change_at_bound"] = len(at) / len(changes) if changes else np.nan
        n_bounds = sum(lab[i] != lab[i + 1] for i in range(n - 1))
        out["bound_color_change_rate"] = (sum(1 for i in range(n - 1) if lab[i] != lab[i + 1] and i in set(changes))
                                          / n_bounds) if n_bounds else np.nan
        grp: dict = {}
        for b in contiguous_blocks(p.assign(_c=codes), boundary_col):
            seg = [c for c in codes[b["start"]:b["start"] + b["size"]] if c is not None]
            if len(seg) >= 2:
                grp[len(grp)] = len(set(seg)) > 1
        out["frac_seriated"] = float(np.mean(list(grp.values()))) if grp else np.nan
        out["n_groups_color_eval"] = len(grp)
    # bandas
    bands, run = 0, 1
    for i in range(1, n + 1):
        if i < n and codes[i] is not None and codes[i] == codes[i - 1]:
            run += 1
        else:
            bands += run >= 4
            run = 1
    out["n_color_bands_ge4"] = bands
    # ciclos
    best_p, best_s = np.nan, np.nan
    for per in range(2, min(max_period, n // 2) + 1):
        m = [codes[i] == codes[i + per] for i in range(n - per) if codes[i] is not None and codes[i + per] is not None]
        if m and (np.isnan(best_s) or np.mean(m) > best_s):
            best_p, best_s = per, float(np.mean(m))
    freq = np.array(list(Counter(known).values()), dtype=float)
    base = float(((freq / freq.sum()) ** 2).sum()) if len(freq) else np.nan
    out.update(cycle_period=best_p, cycle_score=best_s,
               cycle_lift=best_s - base if not np.isnan(best_s) else np.nan)
    return out


# ----------------------------------------------------------------------------- Benford
def f_benford(p: pd.DataFrame) -> dict:
    """Firma contable (C3; K-P11 (F07) K-19; L-P17).

    benford_cos = coseno entre la frecuencia del primer dígito (v > 0) y Benford, B_d = log10(1 + 1/d).
    KFG: > 0,6 contable; 0,4–0,6 algo contable; < 0,4 posible narrativo. Poco potente con pocos valores:
    benford_n informa el nº de valores usados.
    """
    v = _vals(p)
    v = v[np.isfinite(v) & (v > 0)]
    if not len(v):
        return {"benford_cos": np.nan, "benford_n": 0}
    d = np.array([int(str(int(x))[0]) for x in v])
    f = np.bincount(d, minlength=10)[1:].astype(float)
    cos = float(f @ BENFORD / (np.linalg.norm(f) * np.linalg.norm(BENFORD)))
    return {"benford_cos": cos, "benford_n": int(len(v))}


# ----------------------------------------------------------------------------- todo
FEATURE_FUNCS = [f_counts, f_total, f_magnitude, f_roundness, f_equal_pairs, f_u_profile,
                 f_half_split, f_groups, f_pp_sums, f_color, f_benford]


def ficha_features(p: pd.DataFrame, boundary_col: str = "okr_group_id") -> dict:
    """Todas las variables intrínsecas de una ficha (colgantes ordenados)."""
    out: dict = {}
    for fn in FEATURE_FUNCS:
        out.update(fn(p, boundary_col=boundary_col) if fn is f_color else fn(p))
    return out


def block_sums(p: pd.DataFrame, col: str = "block") -> dict:
    """Sumas por etiqueta contigua (p. ej. bloques B01–B12 del modelo, 05 §1.2)."""
    return {b["label"]: b["sum"] for b in contiguous_blocks(p, col)}

"""Registro de variables intrínsecas para el buscador visual (E2; 05 §9.A).

Cada entrada: name, descripcion (ES, corta), patron (P#/C#), fuentes, rango, direccion, tipo, funcion.
`direccion` ∈ {"más alto = más parecido al modelo", "más bajo = más parecido al modelo", "neutral"}:
"neutral" significa que la similitud se medirá como cercanía al valor del modelo (sesión 2), no como
monotonía. `valor_modelo` se rellena con get_registry() calculando sobre el modelo oficial (E1).
"""
from __future__ import annotations

ALTO = "más alto = más parecido al modelo"
BAJO = "más bajo = más parecido al modelo"
NEUTRAL = "neutral"

REGISTRY: list[dict] = [
    # --- cardinalidad y cobertura
    dict(name="n_pendants", descripcion="Nº de colgantes (nivel 1, sin T/M/K/X)", patron="P08", fuentes="R1; L-P14 [L-02]; C7", rango="0–1404", direccion=NEUTRAL, tipo="int", funcion="f_counts"),
    dict(name="n_subs", descripcion="Nº de subsidiarias (todos los niveles)", patron="P08", fuentes="R2 (débil)", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_counts"),
    dict(name="n_top", descripcion="Nº de cuerdas superiores (nivel −1 o T/TPA)", patron="C5", fuentes="Pitfall 5; L-P05 [L-07]", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="io.quality_flags"),
    dict(name="pct_values", descripcion="% de colgantes con valor (cobertura)", patron="C1", fuentes="Pitfall 6, 9, 15", rango="0–100", direccion=ALTO, tipo="float", funcion="f_counts"),
    # --- total y magnitud
    dict(name="total_sum", descripcion="Suma de colgantes con valor (cota inferior si hay NULL)", patron="P07", fuentes="R23; M-05 p. 79; Pitfall 6", rango="≥0", direccion=NEUTRAL, tipo="float", funcion="f_total"),
    dict(name="dist_round_1000", descripcion="Distancia relativa del total al múltiplo de 1000 más cercano", patron="P07", fuentes="R23; L-P08 [L-01]", rango="0–1", direccion=BAJO, tipo="float", funcion="f_total"),
    dict(name="dist_round_100", descripcion="Distancia relativa del total al múltiplo de 100 más cercano", patron="P07", fuentes="L-P08 [L-01]", rango="0–1", direccion=BAJO, tipo="float", funcion="f_total"),
    dict(name="median_v", descripcion="Mediana de los valores", patron="P09", fuentes="R3; K-P09 (F06) [K-05][K-23]", rango="≥1", direccion=NEUTRAL, tipo="float", funcion="f_magnitude"),
    dict(name="log_range", descripcion="log10(máx/mín) de los valores", patron="P09", fuentes="R3; F06", rango="≥0", direccion=NEUTRAL, tipo="float", funcion="f_magnitude"),
    # --- redondez
    dict(name="pct_mult10", descripcion="% de valores múltiplos de 10 (decadecimal)", patron="P06", fuentes="R4; K-P10 (F05) [K-37]; L-P08", rango="0–100", direccion=ALTO, tipo="float", funcion="f_roundness"),
    dict(name="pct_mult20", descripcion="% de valores múltiplos de 20", patron="P06", fuentes="R4 [M-05 p. 81–82]", rango="0–100", direccion=NEUTRAL, tipo="float", funcion="f_roundness"),
    dict(name="pct_mult40", descripcion="% de valores múltiplos de 40 (1 hogar por pachaka)", patron="P06", fuentes="R4, R5 [M-05 p. 81–82]", rango="0–100", direccion=NEUTRAL, tipo="float", funcion="f_roundness"),
    dict(name="pct_mult100", descripcion="% de valores múltiplos de 100", patron="P06", fuentes="R4", rango="0–100", direccion=NEUTRAL, tipo="float", funcion="f_roundness"),
    dict(name="mode_share", descripcion="Fracción de valores iguales a la moda", patron="P06", fuentes="R5", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_roundness"),
    # --- pares
    dict(name="n_equal_adjacent", descripcion="Nº de pares adyacentes de igual valor (NULL rompe)", patron="P03", fuentes="R6, R7, R8; F15; K-P13 [K-11]; K-P33", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_equal_pairs"),
    dict(name="equal_adjacent_rate", descripcion="Pares iguales / pares de vecinos con valor", patron="P03", fuentes="R6; F15", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_equal_pairs"),
    dict(name="pair_mass_share", descripcion="Peso de las cuerdas en pares iguales sobre el total (magnitud relativa)", patron="P03", fuentes="R6–R8; D-13 (usar proporciones)", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_equal_pairs"),
    dict(name="pair_rank_mean", descripcion="Percentil medio del valor de los pares dentro de la ficha", patron="P03", fuentes="R7, R8", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_equal_pairs"),
    dict(name="equal_pair_at_start", descripcion="Hay un par igual en las cuerdas 1–2", patron="P03", fuentes="R7", rango="bool", direccion=ALTO, tipo="bool", funcion="f_equal_pairs"),
    dict(name="equal_pair_at_end", descripcion="Hay un par igual en las dos últimas cuerdas", patron="P03", fuentes="R8", rango="bool", direccion=ALTO, tipo="bool", funcion="f_equal_pairs"),
    dict(name="max_run", descripcion="Racha más larga de valores iguales consecutivos", patron="P03", fuentes="R16", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_equal_pairs"),
    dict(name="pairs_null_break", descripcion="Algún par igual quedó roto por un NULL intermedio", patron="P03 / C1", fuentes="05 §0.4; decisión S1", rango="bool", direccion=NEUTRAL, tipo="bool", funcion="f_equal_pairs"),
    # --- perfil U
    dict(name="u_contrast", descripcion="Contraste U: log10(min(extremos)/centro), 3 tramos óptimos", patron="P02", fuentes="R17, R8, R9 [M-05]; L-P13 [L-05]", rango="ℝ (>0 = U)", direccion=NEUTRAL, tipo="float", funcion="f_u_profile"),
    dict(name="u_shape", descripcion="Perfil alto-bajo-alto con 3 tramos óptimos", patron="P02", fuentes="R17", rango="bool", direccion=ALTO, tipo="bool", funcion="f_u_profile"),
    dict(name="u_tert_contrast", descripcion="Contraste U con tercios fijos (secundario)", patron="P02", fuentes="R17", rango="ℝ", direccion=NEUTRAL, tipo="float", funcion="f_u_profile"),
    # --- bipartición
    dict(name="best_half_split", descripcion="Desequilibrio mínimo al partir la secuencia en 2 tramos contiguos", patron="P04", fuentes="R10, R11; K-P14 (F10) [K-12]", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_half_split"),
    dict(name="best_half_split_head", descripcion="Idem sin las 2 últimas cuerdas (bloque inicial vs central)", patron="P04", fuentes="R11; 02 §3", rango="0–1", direccion=BAJO, tipo="float", funcion="f_half_split"),
    dict(name="tail_pair_equal", descripcion="Las 2 últimas cuerdas tienen igual valor", patron="P04", fuentes="R8; 02 §3 (500 | 500)", rango="bool", direccion=ALTO, tipo="bool", funcion="f_half_split"),
    # --- grupos
    dict(name="n_groups", descripcion="Nº de grupos OKR (espaciado del investigador)", patron="P11", fuentes="K-P01, K-P02 (F01); L-P03; Pitfall 10, 16", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_groups"),
    dict(name="group_size_median", descripcion="Mediana de cuerdas por grupo", patron="P11", fuentes="K-P02 (F01)", rango="≥1", direccion=NEUTRAL, tipo="float", funcion="f_groups"),
    # --- sumas
    dict(name="n_pp_sums", descripcion="Nº de cuerdas que suman ≥3 vecinas contiguas", patron="P10", fuentes="K-P12 (F08) [K-06]; L-P04", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_pp_sums"),
    dict(name="pp_sum_rate", descripcion="Cuerdas suma / cuerdas con valor", patron="P10", fuentes="K-P12 [K-06]", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_pp_sums"),
    dict(name="handedness_R", descripcion="Fracción de sumas con sumandos a la derecha", patron="P10 / V8", fuentes="K-P29 [K-06]", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_pp_sums"),
    # --- color relativo
    dict(name="n_colors_rel", descripcion="Nº de colores distintos (descriptivo, no similitud: N2)", patron="P12–P14", fuentes="K-P24 [K-39]; N2", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_color"),
    dict(name="color_change_rate", descripcion="Fracción de vecinos con cambio de color", patron="P12", fuentes="R19; L-P12", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_color"),
    dict(name="color_change_at_bound", descripcion="Fracción de cambios de color que caen en límites de grupo", patron="P12", fuentes="R19; K-P08, K-P25", rango="0–1", direccion=ALTO, tipo="float", funcion="f_color"),
    dict(name="frac_seriated", descripcion="Fracción de grupos (≥2 cuerdas) seriados (>1 color)", patron="P13", fuentes="K-P05 (F02) [K-15]; L-P10", rango="0–1", direccion=ALTO, tipo="float", funcion="f_color"),
    dict(name="n_color_bands_ge4", descripcion="Nº de bandas monocromas de ≥4 cuerdas", patron="P13", fuentes="K-P22 (F04) [K-16]", rango="≥0", direccion=NEUTRAL, tipo="int", funcion="f_color"),
    dict(name="cycle_period", descripcion="Periodo de color más repetido (2–8)", patron="P14", fuentes="R20; K-P23 (F03) [K-40]", rango="2–8", direccion=NEUTRAL, tipo="int", funcion="f_color"),
    dict(name="cycle_lift", descripcion="Exceso de repetición del ciclo sobre el azar", patron="P14", fuentes="K-P23 (F03)", rango="−1–1", direccion=NEUTRAL, tipo="float", funcion="f_color"),
    # --- tipo
    dict(name="benford_cos", descripcion="Coseno del primer dígito con Benford (contable > 0,6)", patron="C3", fuentes="K-P11 (F07) [K-19]; L-P17", rango="0–1", direccion=NEUTRAL, tipo="float", funcion="f_benford"),
]


def get_registry() -> list[dict]:
    """Registro con `valor_modelo` calculado sobre el modelo oficial (E1)."""
    from . import features as F
    from . import io
    p = io.model_pendants()
    vals = F.ficha_features(p)
    vals["n_top"] = 0
    return [{**r, "valor_modelo": vals.get(r["name"])} for r in REGISTRY]

"""Tests de la sesión 1: cifras de la KB (02 §3, §7; 05 §1.2; 01 §1.4) sobre el modelo oficial y el corpus.

Ejecutar desde la raíz:  PYTHONIOENCODING=utf-8 python -m pytest src/tests -q
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import features as F  # noqa: E402
from quipu import io  # noqa: E402
from quipu.registry import REGISTRY, get_registry  # noqa: E402


@pytest.fixture(scope="module")
def model():
    return io.model_pendants()


@pytest.fixture(scope="module")
def corpus():
    return io.load_corpus("medium")


# --------------------------------------------------------------- modelo oficial (E1)
def test_sum_pendants(model):
    assert len(model) == 26
    assert model["total_value"].sum() == 4028


def test_blocks_b01_b12(model):
    assert list(F.block_sums(model, "block").values()) == [800, 300, 400, 360, 440, 240, 180, 40, 120, 148, 500, 500]


def test_macro_blocks(model):
    # 05 §1.2: macro (5) = [1500, 1380, 148, 500, 500]; etiquetas contiguas Estatal/Local/otros/Estatal/Local
    assert [b["sum"] for b in F.contiguous_blocks(model, "macro")] == [1500, 1380, 148, 500, 500]


def test_groups(model):
    g = F.f_groups(model)
    assert g["n_groups"] == 7
    assert eval(g["group_sums"]) == [800, 700, 800, 580, 148, 500, 500]
    assert eval(g["group_sizes"]) == [2, 4, 6, 9, 3, 1, 1]


def test_roundness(model):
    r = F.f_roundness(model)
    assert [round(r[f"pct_mult{k}"]) for k in (10, 20, 40, 100)] == [96, 88, 69, 27]
    assert (r["mode_v"], r["mode_count"]) == (40, 10)


def test_subsidiaries():
    m = io.load_model()
    subs = m[m["okr_level"] == 2].set_index("parent_cord_id")["total_value"]
    assert subs["huanuco:cord:3"] == 20 and subs["huanuco:cord:4"] == 10
    p = io.pendants(m).set_index("recorded_order")
    assert p.loc[3, "sub_sum"] == 20 and p.loc[4, "sub_sum"] == 10
    assert F.f_total(io.pendants(m))["total_sum_with_subs"] == 4058


def test_model_other_figures(model):
    t = F.f_total(model)
    assert round(t["dist_round_1000"], 3) == 0.007
    assert round(F.f_magnitude(model)["log_range"], 2) == 1.10
    c = F.f_color(model, boundary_col="block")
    assert (c["n_color_changes"], round(c["color_change_at_bound"] * 13)) == (13, 11)  # R19: 11 de 13
    h = F.f_half_split(model)
    assert h["tail_pair_equal"]
    # 02 §3: sin el par final, el mejor corte es c1–6 | c7–24 = 1500 | 1528
    assert round(h["half_ratio_head"], 4) == round(1500 / 1528, 4)


def test_murra_variant():
    pm = io.model_pendants(murra=True)
    assert len(pm) == 26 and pm["total_value"].sum() == 3938
    assert pm["sub_n"].sum() == 0


# --------------------------------------------------------------- color
@pytest.mark.parametrize("pat,token,base,mods", [
    ("W", "W", "W", []), ("W:KB", "W:KB", "W", ["mottled"]), ("DB -W", "DB-W", "DB", ["barberpole"]),
    ("AB | W", "AB|W", "AB", ["multi_interval"]), (":W", ":W", "W", ["mottled"]), (None, None, None, []),
])
def test_normalize_color(pat, token, base, mods):
    d = io.normalize_color(pat)
    assert (d["token"], d["base"], d["modifiers"]) == (token, base, mods)


def test_recode_colors():
    assert F.recode_colors(["W", "W:KB", "KB", "KB", None, "W"]) == [0, 1, 2, 2, None, 0]


# --------------------------------------------------------------- NULL y permutación
def test_null_breaks_adjacency():
    p = pd.DataFrame({"total_value": [40.0, np.nan, 40.0, 40.0], "color_token": ["W"] * 4, "okr_group_id": [1] * 4})
    e = F.f_equal_pairs(p)
    assert e["n_equal_adjacent"] == 1 and e["pairs_null_break"]


def test_permutation_invariant_counts(model):
    """Las variables dependen sólo del orden de las filas: una permutación conserva los marginales."""
    perm = model.sample(frac=1, random_state=0).reset_index(drop=True)
    a, b = F.ficha_features(model), F.ficha_features(perm)
    for k in ("n_pendants", "total_sum", "pct_mult40", "mode_count", "benford_cos", "n_colors_rel"):
        assert a[k] == b[k]


# --------------------------------------------------------------- corpus (01 §1.4)
def test_kh0002_cords(corpus):
    f = corpus[(corpus["quipu_id"] == "QU0001") & (corpus["okr_id"] == "KH0002")]
    assert len(f) == 31
    assert f["okr_level"].value_counts().to_dict() == {1: 14, 2: 16, 3: 1}


def test_registry_complete(model):
    feats = F.ficha_features(model)
    names = {r["name"] for r in REGISTRY}
    assert names - set(feats) <= {"n_top"}
    assert all(r["valor_modelo"] is not None for r in get_registry())

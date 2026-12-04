"""Tests de la sesión 2: similitudes (V7, V6), combinación y exportación al front."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import front_export as FE  # noqa: E402
from quipu import io, scoring  # noqa: E402
from quipu import similarity as S  # noqa: E402

ORDER_VARS = ["s_blocks12", "s_profile", "s_pairs", "s_halves"]
DIST_VARS = ["s_round", "s_scale", "s_total", "s_card"]


@pytest.fixture(scope="module")
def model():
    return io.model_pendants()


def test_model_self_is_one(model):
    sims = S.all_similarities(model)
    assert all(abs(d["s"] - 1) < 1e-9 for d in sims.values()), {k: d["s"] for k, d in sims.items()}


def test_order_vars_fall_distribution_vars_stay(model):
    sh = [S.all_similarities(model.sample(frac=1, random_state=s)) for s in range(5)]
    for v in ORDER_VARS + ["s_align"]:
        assert np.mean([x[v]["s"] for x in sh]) < 0.9, v
    for v in DIST_VARS:
        assert all(abs(x[v]["s"] - 1) < 1e-9 for x in sh), v


def test_reverse_keeps_align_but_breaks_profile(model):
    r = S.all_similarities(model.iloc[::-1])
    assert r["s_align"]["s"] == 1.0 and r["s_align"]["evidence"]["direction"] == "inverso"
    assert r["s_profile"]["s"] < 0.6


def test_murra_high(model):
    m = io.model_pendants(True)
    W = pd.DataFrame({"x": {k: d["s"] for k, d in S.all_similarities(m).items()}}).T
    assert scoring.combine(W)["S_f"].iloc[0] > 0.85


def test_align_tolerance_t9():
    a = np.array([400.0, 400, 150, 150])
    assert S.match_score(np.array([480.0]), np.array([400.0]))[0, 0] == 1.0   # +20 % dentro de T9
    assert S.match_score(np.array([1000.0]), np.array([400.0]))[0, 0] == -1.0  # ×2,5
    assert S.match_score(np.array([np.nan]), np.array([400.0]))[0, 0] == 0.0   # NULL no evaluado
    assert S._sw(a, a)[0] == 4.0


def test_blocks_dp_exact():
    q = np.array([0.5, 0.25, 0.25])
    l1, cuts = S.segment_blocks(np.array([2.0, 2, 1, 1, 2]), q)
    assert l1 == pytest.approx(0.0) and cuts == [2, 4]


def test_combine_contributions_sum():
    W = pd.DataFrame({"s_align": [1.0, np.nan], "s_round": [0.5, 1.0]}, index=["a", "b"])
    c = scoring.combine(W, {"s_align": 1.0, "s_round": 1.0})
    assert c.loc["a", "S_f"] == pytest.approx(0.75)
    assert c.loc["b", "S_f"] == pytest.approx(0.5) and c.loc["b", "n_missing"] == 1
    assert c.filter(like="contrib_").sum(1).tolist() == pytest.approx(c["S_f"].tolist())


def test_front_group_distances():
    df = pd.DataFrame([
        {"uid": "A:1:G1", "record_key": "A:1", "object_id": "A", "size": 3, "values": [400.0, 400, 200], "tokens": ["W", "W", "KB"]},
        {"uid": "B:1:G1", "record_key": "B:1", "object_id": "B", "size": 3, "values": [40.0, 40, 20], "tokens": ["R", "R", "W"]},
        {"uid": "C:1:G1", "record_key": "C:1", "object_id": "C", "size": 3, "values": [10.0, 300, 7], "tokens": ["R", "W", "R"]},
        {"uid": "D:1:G1", "record_key": "D:1", "object_id": "D", "size": 3, "values": [400.0, np.nan, 200], "tokens": ["W", "W", "KB"]},
    ])
    packs = FE.combined_packs(df)
    hits = packs["A:1:G1"]["neighbors"]
    assert [h["group_uid"] for h in hits][:2] == ["B:1:G1", "C:1:G1"]       # D incompleto: gate
    assert hits[0]["order_distance"] == 0 and hits[0]["color_distance"] == 0  # color relativo (N1)
    assert all(0 <= h["distance"] <= 1 for h in hits)
    assert packs["D:1:G1"]["numeric_gated"] is False

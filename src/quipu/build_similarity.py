"""Sesión 2: similitudes por variable y scores.

Salidas:
- data/processed/similarities.parquet  (largo: ficha × variable, s, evidence JSON)
- data/processed/similarity_matrix.parquet (ancho: ficha × variable, sólo s; lo usa el buscador)
- data/processed/scores.parquet (S_f con pesos por defecto, contribuciones, suman/restan, puertas C1–C4)

Uso (desde la raíz):  PYTHONIOENCODING=utf-8 python -I src/quipu/build_similarity.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import io, scoring  # noqa: E402
from quipu import similarity as S  # noqa: E402


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


def ev_json(ev: dict) -> str:
    return json.dumps(_clean(ev), ensure_ascii=False)


def compute_all(pend: pd.DataFrame, ref: S.Ref | None = None, verbose: bool = True) -> tuple[pd.DataFrame, pd.DataFrame]:
    ref = ref or S.official_ref()
    long_rows, wide = [], {}
    t0 = time.time()
    groups = list(pend.groupby("ficha_id", sort=True))
    for k, (fid, p) in enumerate(groups):
        sims = S.all_similarities(p, ref)
        wide[fid] = {v: d["s"] for v, d in sims.items()}
        for v, d in sims.items():
            long_rows.append({"ficha_id": fid, "variable": v, "s": d["s"], "evidence": ev_json(d["evidence"])})
        if verbose and k % 100 == 0:
            print(f"  {k}/{len(groups)} {time.time() - t0:.1f}s", flush=True)
    return pd.DataFrame(long_rows), pd.DataFrame.from_dict(wide, orient="index")


def main() -> None:
    cords = io.load_corpus("medium")
    pend = io.pendants(cords)
    models = pd.concat([io.model_pendants(False), io.model_pendants(True)], ignore_index=True)
    allp = pd.concat([pend, models], ignore_index=True)
    long, wide = compute_all(allp)
    wide.index.name = "ficha_id"
    feat = pd.read_parquet(io.PROCESSED / "features_ficha.parquet")
    corpus_ids = feat.index[feat["kind"] == "corpus"]
    evaluable = feat.index[(feat["kind"] == "corpus") & feat["evaluable"]]
    med = wide.loc[wide.index.intersection(evaluable)].median()
    sc = scoring.combine(wide, median=med)
    sc = sc.join(scoring.gates(feat))
    sc["kind"] = feat["kind"].reindex(sc.index)
    ranked = scoring.rank(sc.loc[sc.index.intersection(corpus_ids)])
    sc["rank"] = ranked["rank"].reindex(sc.index)
    io.PROCESSED.mkdir(parents=True, exist_ok=True)
    long.to_parquet(io.PROCESSED / "similarities.parquet", index=False)
    wide.to_parquet(io.PROCESSED / "similarity_matrix.parquet")
    sc.to_parquet(io.PROCESSED / "scores.parquet")
    print(f"{len(wide)} fichas × {wide.shape[1]} variables -> {io.PROCESSED}")


if __name__ == "__main__":
    main()

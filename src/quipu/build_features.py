"""Genera data/processed/features_ficha.{parquet,csv} (una fila por ficha + modelo oficial + V-Murra)
y data/processed/registry.json.

Uso (desde la raíz):  PYTHONIOENCODING=utf-8 python -I src/quipu/build_features.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import features as F  # noqa: E402
from quipu import io  # noqa: E402
from quipu.registry import get_registry  # noqa: E402


def build() -> pd.DataFrame:
    cords = io.load_corpus("medium")
    pend = io.pendants(cords)
    flags = io.quality_flags(cords, pend)
    rows = []
    for fid, p in pend.groupby("ficha_id", sort=True):
        rows.append({"ficha_id": fid, **F.ficha_features(p.reset_index(drop=True))})
    feats = pd.DataFrame(rows).set_index("ficha_id")
    keep = ["quipu_id", "record_index", "okr_id", "alias", "provenance", "museum", "n_cords_all", "n_top",
            "order_gaps", "order_dups", "order_not_from_1", "n_orphans", "is_duplicate_of", "suspicious_note",
            "evaluable", "strong_coverage", "not_evaluable_reason"]
    out = flags[keep].join(feats, how="left")
    out.insert(0, "kind", "corpus")
    # fichas sin colgantes: completar conteos
    out["n_pendants"] = out["n_pendants"].fillna(0).astype(int)

    for murra in (False, True):
        mp = io.model_pendants(murra)
        r = {"kind": "model_murra" if murra else "model", "quipu_id": "QU1001", "record_index": 1,
             "alias": mp["alias"].iloc[0], "n_cords_all": len(mp) + int(mp["desc_n"].sum()), "n_top": 0,
             "order_gaps": 0, "order_dups": 0, "order_not_from_1": False, "n_orphans": 0,
             "evaluable": True, "strong_coverage": True, **F.ficha_features(mp)}
        out.loc[mp["ficha_id"].iloc[0]] = pd.Series(r)
    out.index.name = "ficha_id"
    for c in ("evaluable", "strong_coverage", "order_not_from_1"):
        out[c] = out[c].astype(bool)
    return out


def main() -> None:
    out = build()
    io.PROCESSED.mkdir(parents=True, exist_ok=True)
    out.to_parquet(io.PROCESSED / "features_ficha.parquet")
    out.to_csv(io.PROCESSED / "features_ficha.csv", encoding="utf-8")
    reg = get_registry()
    with open(io.PROCESSED / "registry.json", "w", encoding="utf-8") as fh:
        json.dump(reg, fh, ensure_ascii=False, indent=1, default=lambda x: None if x is None or (isinstance(x, float) and np.isnan(x)) else (x.item() if hasattr(x, "item") else str(x)))
    print(f"{len(out)} filas ({(out.kind == 'corpus').sum()} fichas + modelos) -> {io.PROCESSED}")


if __name__ == "__main__":
    main()

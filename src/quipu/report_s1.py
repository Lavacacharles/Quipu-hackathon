"""Cifras para docs/results/s1_reporte.md (distribuciones, percentil del modelo, correlaciones, C1).

Uso (desde la raíz):  PYTHONIOENCODING=utf-8 python -I src/quipu/report_s1.py > data/processed/s1_tablas.md
Lee data/processed/features_ficha.parquet (generado por build_features.py).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import io  # noqa: E402
from quipu.registry import REGISTRY  # noqa: E402


def pct_rank(x: pd.Series, v: float) -> float:
    """Percentil del valor v en x (empates a la mitad, como scipy 'mean')."""
    x = x.dropna().astype(float)
    if not len(x) or pd.isna(v):
        return np.nan
    return 100 * ((x < v).sum() + 0.5 * (x == v).sum()) / len(x)


def fmt(v, nd=3):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "—"
    if isinstance(v, (bool, np.bool_)):
        return "sí" if v else "no"
    if isinstance(v, (int, np.integer)) or float(v).is_integer():
        return f"{int(v)}"
    return f"{v:.{nd}f}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    f = pd.read_parquet(io.PROCESSED / "features_ficha.parquet")
    corpus = f[f.kind == "corpus"].copy()
    ev = corpus[corpus.evaluable]
    model = f.loc[io.MODEL_FICHA]
    murra = f.loc[io.MURRA_FICHA]

    print("## Distribuciones (corpus: todas las fichas con valor definido | evaluables C1)\n")
    print("| Variable | Patrón | n | p5 | p25 | p50 | p75 | p95 | Modelo | Pctl modelo (todas) | Pctl modelo (evaluables) | V-Murra |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    num = []
    for r in REGISTRY:
        name = r["name"]
        x = corpus[name]
        if r["tipo"] == "bool":
            x = x.astype(float)
            print(f"| `{name}` | {r['patron']} | {x.notna().sum()} | — | — | {100 * x.mean():.1f} % sí | — | — | "
                  f"{fmt(bool(model[name]))} | — | {100 * ev[name].astype(float).mean():.1f} % sí (evaluables) | {fmt(bool(murra[name]))} |")
            continue
        x = x.astype(float)
        q = x.quantile([.05, .25, .5, .75, .95]).tolist()
        num.append(name)
        print(f"| `{name}` | {r['patron']} | {x.notna().sum()} | " + " | ".join(fmt(v, 2) for v in q)
              + f" | {fmt(model[name])} | {fmt(pct_rank(x, model[name]), 1)} | {fmt(pct_rank(ev[name], model[name]), 1)} | {fmt(murra[name])} |")

    print("\n## Correlaciones de Spearman |ρ| ≥ 0,7 (fichas evaluables)\n")
    cm = ev[num].astype(float).corr(method="spearman")
    rows = []
    for i, a in enumerate(num):
        for b in num[i + 1:]:
            rho = cm.loc[a, b]
            if pd.notna(rho) and abs(rho) >= 0.7:
                rows.append((abs(rho), a, b, rho))
    print("| Variable A | Variable B | ρ | n |\n|---|---|---|---|")
    for _, a, b, rho in sorted(rows, reverse=True):
        n = ev[[a, b]].dropna().shape[0]
        print(f"| `{a}` | `{b}` | {rho:+.3f} | {n} |")

    print("\n## C1: cobertura\n")
    print(f"- Fichas: {len(corpus)}; evaluables (pct_values ≥ 50 y no duplicado): {int(corpus.evaluable.sum())}; "
          f"con cobertura fuerte (≥ 80 %): {int(corpus.strong_coverage.sum())}; evaluables y fuertes: {int((corpus.evaluable & corpus.strong_coverage).sum())}.")
    ne = corpus[~corpus.evaluable].sort_values("pct_values")
    print(f"- No evaluables: {len(ne)}\n")
    print("| Ficha | Alias | n colgantes | % valores | Motivo |\n|---|---|---|---|---|")
    for fid, r in ne.iterrows():
        print(f"| {fid} | {r.alias} | {int(r.n_pendants)} | {fmt(r.pct_values, 1)} | {r.not_evaluable_reason} |")

    print("\n## C2: fichas con advertencia\n")
    print("| Ficha | Alias | Evaluable | Nota |\n|---|---|---|---|")
    for fid, r in corpus[corpus.suspicious_note.notna() | corpus.is_duplicate_of.notna()].iterrows():
        note = "; ".join(x for x in [r.suspicious_note, f"duplicado de {r.is_duplicate_of}" if isinstance(r.is_duplicate_of, str) else None] if x)
        print(f"| {fid} | {r.alias} | {fmt(bool(r.evaluable))} | {note} |")

    print("\n## Banderas de NULL en secuencias (decisión S1)\n")
    for c in ("pairs_null_break", "pp_null_break", "half_null_inside"):
        print(f"- `{c}`: {int(corpus[c].eq(True).sum())} fichas "
              f"({int(ev[c].eq(True).sum())} evaluables).")
    print(f"\n- Fichas con huecos de orden: {int((corpus.order_gaps > 0).sum())}; con repeticiones: "
          f"{int((corpus.order_dups > 0).sum())}; que no empiezan en 1: {int(corpus.order_not_from_1.sum())}.")


if __name__ == "__main__":
    main()

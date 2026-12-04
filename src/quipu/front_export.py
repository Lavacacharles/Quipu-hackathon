"""Exporta los resultados al esquema del visor React (docs/kb/esquema_de_outputs_para_el_front.md).

NO escribe dentro de hackaton-quipu-2026/ (regla dura): lee sus dos reportes en modo lectura y escribe
los reemplazos en data/processed/front/. Para publicarlos se copian a mano a
hackaton-quipu-2026/dataset/processed/ (ver docs/results/s2_reporte.md §8).

Qué cambia (fase 1, contrato del front sin tocar su código):
- `group-patterns.json`: se reemplaza SÓLO el paquete `combined_neighbors` de cada grupo elegible por la
  similitud explicable de este proyecto, calculada GRUPO contra GRUPO con las mismas variables que se usan
  ficha contra modelo (P01/P02 orden tolerante T9, P03 pares, P06 redondez, P09 escala, P12/P13 color
  relativo). knot/branch/shape/color/distribution se conservan tal cual (no los calculamos: nudos y ramas
  vienen de la edición large).
- `visual-search.json` no cambia (no se tocan registros, valores ni evidencia de grupos), así que
  `input_sha256` y `corpus_revision` siguen siendo los del archivo actual del clon.
- Además `huanuco-ranking.json` (salida nueva, documentada, para la fase 2): ranking ficha contra el
  modelo con s por variable y contribuciones. El front actual no la lee.

Contrato respetado: clave de grupo `<record_key>:G<number>`; hits con `group_uid` y `distance` ascendente
en [0, 1] (React muestra pct = 1 − d); mismo tamaño y distinto objeto (como el paquete original);
8 vecinos; `searched_groups`, `searched_objects`, `numeric_gated`.

Uso (desde la raíz):  PYTHONIOENCODING=utf-8 python -I src/quipu/front_export.py
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quipu import io  # noqa: E402

SRC = io.ROOT / "hackaton-quipu-2026" / "dataset" / "processed"
OUT = io.PROCESSED / "front"
N_NEIGHBORS = 8
METHOD = "quipu-nivel1-s2-explicable-v1"

# Pesos por defecto, mismos grupos de fuerza que ficha contra modelo (05 §2.1): A = 1, B = 0,5, Cr = 0,25.
GROUP_WEIGHTS = {"order": 1.0, "pairs": 1.0, "round": 1.0, "scale": 0.5, "color": 0.25}
TOL = math.log(1.25)   # T9
SPAN = math.log(4.0)   # de ±25 % a ×5 la similitud por posición cae de 1 a 0


# ----------------------------------------------------------------------------- lectura
def load_reports() -> tuple[dict, dict, str]:
    raw = (SRC / "visual-search.json").read_bytes()
    vs = json.loads(raw)
    gp = json.loads((SRC / "group-patterns.json").read_bytes())
    return vs, gp, hashlib.sha256(raw).hexdigest()


def group_table(vs: dict, gp: dict) -> pd.DataFrame:
    """Grupos elegibles: en ambos reportes, ≥ 2 cuerdas, sin `issues`, registro con okr_id (como el server)."""
    rows = []
    for key, rec in vs["records"].items():
        if key == vs.get("reference_record") or not rec.get("okr_id"):
            continue
        cords = {c["cord_id"]: c for c in rec["cords"]}
        for g in rec["groups"]:
            uid = f"{key}:G{g['number']}"
            meta = gp["groups"].get(uid)
            if meta is None or g.get("issues") or len(g["cord_ids"]) < 2:
                continue
            vals = [cords[c].get("total_value") if cords[c].get("value_status") == "available" else None for c in g["cord_ids"]]
            toks = [io.normalize_color(cords[c].get("color_pattern"))["token"] for c in g["cord_ids"]]
            rows.append({"uid": uid, "record_key": key, "object_id": meta["object_id"], "size": len(vals),
                         "values": [np.nan if x is None else float(x) for x in vals], "tokens": toks})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- descriptores
def _canon(tokens: list) -> list:
    seen: dict = {}
    return [None if t is None else seen.setdefault(t, len(seen)) for t in tokens]


def descriptors(df: pd.DataFrame) -> dict[int, dict]:
    """Por tamaño: matrices de valores, proporciones, pares, redondez, escala y color relativo."""
    out = {}
    for n, sub in df.groupby("size"):
        V = np.array(sub["values"].tolist(), float)
        known = np.isfinite(V)
        tot = np.where(known, V, 0).sum(1, keepdims=True)
        P = np.where(known & (tot > 0), V / np.where(tot > 0, tot, 1), np.nan)
        E = np.where(known[:, :-1] & known[:, 1:], (V[:, :-1] == V[:, 1:]).astype(float), np.nan)
        R = np.stack([np.nanmean(np.where(known, (V % k == 0).astype(float), np.nan), 1) for k in (10, 20, 40, 100)], 1)
        with np.errstate(all="ignore"):
            med = np.nanmedian(np.where(V > 0, V, np.nan), 1)
        C = np.array([[np.nan if c is None else c for c in _canon(t)] for t in sub["tokens"]], float)
        out[n] = dict(idx=sub.index.to_numpy(), uid=sub["uid"].to_numpy(), obj=sub["object_id"].to_numpy(),
                      V=V, P=P, E=E, R=R, logmed=np.log10(med), C=C, complete=known.all(1), tot=tot[:, 0])
    return out


def pair_distances(d: dict) -> dict[str, np.ndarray]:
    """Distancias G × G por componente, cada una en [0, 1]. NaN = no evaluable (cuenta como 0,5 o 1)."""
    P, E, R, C = d["P"], d["E"], d["R"], d["C"]
    with np.errstate(all="ignore"):
        lr = np.abs(np.log(P[:, None, :] / P[None, :, :]))
    sp = np.where(lr <= TOL, 1.0, np.clip(1 - (lr - TOL) / SPAN, 0, 1))
    sp = np.where(np.isfinite(lr), sp, 0.0)                         # NULL: no evaluado → similitud 0
    order = 1 - sp.mean(2)
    ee = np.abs(E[:, None, :] - E[None, :, :])
    pairs = np.nanmean(np.where(np.isfinite(ee), ee, 0.5), 2) if E.shape[1] else np.zeros(order.shape)
    rr = np.abs(R[:, None, :] - R[None, :, :]).mean(2)
    rnd = np.where(np.isfinite(rr), rr, 1.0)
    sc = np.abs(d["logmed"][:, None] - d["logmed"][None, :]) / 2
    scale = np.where(np.isfinite(sc), np.minimum(sc, 1.0), 1.0)
    cc = (C[:, None, :] != C[None, :, :]).astype(float)
    cc = np.where(np.isfinite(C[:, None, :]) & np.isfinite(C[None, :, :]), cc, 0.5)
    color = cc.mean(2)
    with np.errstate(all="ignore"):
        l2 = np.sqrt(np.nansum((P[:, None, :] - P[None, :, :]) ** 2, 2))
    return {"order": order, "pairs": pairs, "round": rnd, "scale": scale, "color": color, "l2": l2}


def combined_packs(df: pd.DataFrame, weights: dict | None = None, ficha_scores: dict | None = None) -> dict[str, dict]:
    weights = weights or GROUP_WEIGHTS
    wsum = sum(weights.values())
    packs = {}
    for n, d in descriptors(df).items():
        D = pair_distances(d)
        comb = sum(weights[k] * D[k] for k in weights) / wsum
        G = len(d["uid"])
        same_obj = d["obj"][:, None] == d["obj"][None, :]
        gate = d["complete"][:, None] & ~d["complete"][None, :]   # completo no empareja con incompleto
        comb = np.where(same_obj | gate, np.inf, comb)
        for i in range(G):
            row = comb[i]
            ok = np.isfinite(row)
            if not ok.any():
                continue
            order = np.lexsort((d["uid"], row))[: N_NEIGHBORS]
            order = [j for j in order if np.isfinite(row[j])]
            hits = []
            for j in order:
                h = {"group_uid": str(d["uid"][j]), "distance": round(float(row[j]), 4),
                     "components": list(weights),
                     "order_distance": round(float(D["order"][i, j]), 4),
                     "pairs_distance": round(float(D["pairs"][i, j]), 4),
                     "round_distance": round(float(D["round"][i, j]), 4),
                     "scale_distance": round(float(D["scale"][i, j]), 4),
                     "color_distance": round(float(D["color"][i, j]), 4)}
                if d["complete"][i] and d["complete"][j]:
                    h["shape_distance"] = round(float(D["l2"][i, j]), 4)
                if d["tot"][i] > 0 and d["tot"][j] > 0:
                    h["total_ratio"] = round(float(d["tot"][j] / d["tot"][i]), 3)
                fs = (ficha_scores or {}).get(str(d["uid"][j]).rsplit(":G", 1)[0])
                if fs:
                    h["huanuco_score"] = fs["S_f"]
                    h["huanuco_rank"] = fs["rank"]
                hits.append(h)
            packs[str(d["uid"][i])] = {"searched_groups": int(ok.sum()),
                                       "searched_objects": int(len(set(d["obj"][ok]))),
                                       "numeric_gated": bool(d["complete"][i]), "method": METHOD,
                                       "neighbors": hits}
    return packs


# ----------------------------------------------------------------------------- ficha → modelo
def ficha_scores() -> dict[str, dict]:
    sc = pd.read_parquet(io.PROCESSED / "scores.parquet")
    out = {}
    for fid, r in sc.iterrows():
        if r.get("kind") != "corpus":
            continue
        q, idx = fid.split("#")
        out[f"{q}:{idx}"] = {"S_f": round(float(r["S_f"]), 4),
                             "rank": None if pd.isna(r["rank"]) else int(r["rank"])}
    return out


def huanuco_ranking(vs: dict, digest: str) -> dict:
    """Salida nueva (fase 2): ficha contra el modelo oficial, con s por variable y contribuciones."""
    from quipu import scoring
    sc = pd.read_parquet(io.PROCESSED / "scores.parquet")
    W = pd.read_parquet(io.PROCESSED / "similarity_matrix.parquet")
    long = pd.read_parquet(io.PROCESSED / "similarities.parquet")
    ev = {(r.ficha_id, r.variable): r.evidence for r in long.itertuples()}
    feat = pd.read_parquet(io.PROCESSED / "features_ficha.parquet")
    recs = []
    for fid, r in sc.sort_values("S_f", ascending=False).iterrows():
        if r.get("kind") != "corpus":
            continue
        q, idx = fid.split("#")
        key = f"{q}:{idx}"
        f = feat.loc[fid]
        recs.append({
            "record_key": key, "okr_id": f.get("okr_id"), "alias": f.get("alias"), "provenance": f.get("provenance"),
            "in_visual_search": key in vs["records"], "rank": None if pd.isna(r["rank"]) else int(r["rank"]),
            "S_f": round(float(r["S_f"]), 4), "n_missing": int(r["n_missing"]),
            "gates": {"C1_evaluable": bool(r["C1_evaluable"]), "C1_fuerte": bool(r["C1_fuerte"]),
                      "C2_advertencia": r["C2_advertencia"] or None, "C3_contable": bool(r["C3_contable"]),
                      "C4_procedencia": r["C4_procedencia"]},
            "s": {k: (None if pd.isna(W.loc[fid, k]) else round(float(W.loc[fid, k]), 4)) for k in W.columns},
            "contrib": {c.removeprefix("contrib_"): round(float(r[c]), 4) for c in sc.columns if c.startswith("contrib_")},
            "suman": r["suman"].split(", ") if r["suman"] else [], "restan": r["restan"].split(", ") if r["restan"] else [],
            "evidence": {k: json.loads(ev[(fid, k)]) for k in ("s_align", "s_blocks12") if (fid, k) in ev} if not pd.isna(r["rank"]) and r["rank"] <= 50 else None,
        })
    return {"schema_version": 1, "method": METHOD, "input_sha256": digest,
            "corpus_revision": vs["parameters"]["revision"], "model": "QU1001 V-CSV corregido (E1)",
            "weights": scoring.DEFAULT_WEIGHTS,
            "variables": {k: {kk: vv for kk, vv in v.items() if kk != "w"} for k, v in scoring.VARIABLES.items()},
            "records": recs}


# ----------------------------------------------------------------------------- main
def main() -> None:
    vs, gp, digest = load_reports()
    df = group_table(vs, gp)
    fs = ficha_scores()
    packs = combined_packs(df, ficha_scores=fs)
    replaced = 0
    for uid, pack in packs.items():
        gp["groups"][uid]["combined_neighbors"] = pack
        replaced += 1
    gp["input_sha256"] = digest
    gp["corpus_revision"] = vs["parameters"]["revision"]
    gp["generation_command"] = "python -I src/quipu/front_export.py  (proyecto Quipu Nivel 1, sesión 2)"
    gp["metrics_spec"]["combined"] = {
        "name": "Explainable Huánuco-standard similarity (order with ±25% tolerance + equal pairs + roundness + scale + relative color)",
        "distance": ("Weighted mean of per-component distances in [0, 1]: order = 1 − mean per-position share similarity "
                     "(log-ratio, full within ±25 %, T9); pairs = Hamming of the adjacent-equality pattern; round = L1 of "
                     "multiples of 10/20/40/100; scale = |Δlog10 median| / 2; color = Hamming of first-occurrence recoded "
                     "colors (never absolute codes, N1). Missing values count as not evaluated (similarity 0), never as 0."),
        "weights": GROUP_WEIGHTS, "method": METHOD,
        "eligibility": "Groups with size >= 2, no issues, same size, different physical object; complete-numeric queries only match complete candidates.",
        "hit_fields": ["order_distance", "pairs_distance", "round_distance", "scale_distance", "color_distance",
                       "shape_distance (L2 of shares, complete pairs only)", "total_ratio", "huanuco_score", "huanuco_rank"],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "group-patterns.json").write_text(json.dumps(gp, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUT / "huanuco-ranking.json").write_text(json.dumps(huanuco_ranking(vs, digest), ensure_ascii=False, default=str), encoding="utf-8")
    print(f"{len(df)} grupos elegibles; combined_neighbors reemplazados en {replaced} -> {OUT}")
    verify(OUT / "group-patterns.json")


def verify(path: Path) -> None:
    """Comprobaciones del contrato (las mismas del documento del front, más resolución de cada hit)."""
    raw = (SRC / "visual-search.json").read_bytes()
    vs = json.loads(raw)
    g = json.loads(path.read_bytes())
    assert g["input_sha256"] == hashlib.sha256(raw).hexdigest()
    assert g["corpus_revision"] == vs["parameters"]["revision"]
    bad = 0
    for uid, e in g["groups"].items():
        pack = e.get("combined_neighbors")
        if not pack or pack.get("method") != METHOD:
            continue
        ds = [h["distance"] for h in pack["neighbors"]]
        assert ds == sorted(ds) and all(0 <= x <= 1 for x in ds), uid
        for h in pack["neighbors"]:
            t = g["groups"].get(h["group_uid"])
            rec = vs["records"].get(t["record_key"]) if t else None
            if not rec or t["group_index"] >= len(rec["groups"]):
                bad += 1
    assert bad == 0, f"{bad} hits sin resolver"
    print("Reports match; todos los hits resuelven y las distancias son ascendentes en [0, 1].")


if __name__ == "__main__":
    main()

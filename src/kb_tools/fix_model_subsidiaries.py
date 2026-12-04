"""Corrige la asignación de subsidiarias del modelo QU1001 para que siga la diapositiva (tabla "Protocolo", p. 5).

Decisión del equipo (2026-11-29), ver docs/kb/02_modelo_huanuco.md D-02:
  - El 10 ("Yanaconas de Tupac Inca Yupanqui"; Murra 5 = guarda de sus armas) cuelga de la cuerda 4 (150, Topa Inga Yupanqui).
  - El 20 ("Yanaconas de Huayna Capac"; Murra 8 = guarda del cuerpo de Guayna Capac) cuelga de la cuerda 3 (150, yanaconas de Guaynacaba).
El CSV original las tenía cruzadas: 3.1 = 10 y 4.1 = 20.

Entrada:  data/raw/cords.csv (no se modifica)
Salida:   data/processed/model_qu1001_cords.csv (modelo oficial del equipo)
Uso:      python -I src/kb_tools/fix_model_subsidiaries.py
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "raw" / "cords.csv"
DST = ROOT / "data" / "processed" / "model_qu1001_cords.csv"

FIX = {"huanuco:cord:3.1": "20", "huanuco:cord:4.1": "10"}


def main() -> None:
    with SRC.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys())
    seen = set()
    for r in rows:
        if r["cord_id"] in FIX:
            r["total_value"] = FIX[r["cord_id"]]
            seen.add(r["cord_id"])
    assert seen == set(FIX), f"no se encontraron todas las subsidiarias: {seen}"
    # comprobaciones de sanidad
    pend = [int(r["total_value"]) for r in rows if r["okr_level"] == "1"]
    subs = {r["parent_cord_id"]: int(r["total_value"]) for r in rows if r["okr_level"] == "2"}
    assert len(pend) == 26 and sum(pend) == 4028
    assert subs == {"huanuco:cord:3": 20, "huanuco:cord:4": 10}
    DST.parent.mkdir(parents=True, exist_ok=True)
    with DST.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"OK -> {DST}  (colgantes 26, suma 4028; sub c3=20, sub c4=10)")


if __name__ == "__main__":
    main()

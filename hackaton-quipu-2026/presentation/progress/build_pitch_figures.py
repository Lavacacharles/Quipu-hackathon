"""Draw the two pitch figures without rsvg-convert.

Replicates ``figures()`` in ``presentation/build.py`` but rasterizes the SVG with PyMuPDF
(``pip install pymupdf``), for machines where librsvg is not installed (e.g. Windows).

Writes presentation/generated/top-candidate-window.png and top-candidate-illustrated.png.

    python -X utf8 presentation/progress/build_pitch_figures.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
GEN = ROOT / "presentation" / "generated"
sys.path.insert(0, str(ROOT / "analysis" / "reconstruction"))
sys.path.insert(0, str(ROOT / "visualization"))

from build_scene import build_scene  # noqa: E402
from quipu_renderer import Quipu  # noqa: E402

SCALE = 1.5  # same zoom as build.py


def main() -> None:
    snap = json.loads((ROOT / "presentation" / "data" / "results-snapshot.json").read_text(encoding="utf-8"))
    top = snap["ranking"]["candidates"][0]
    scene = build_scene(top["quipu_id"], top["okr_id"])
    # Keep the ranking window's pendants and all their subsidiaries.
    keep = {c["cord_id"] for c in scene["cords"] if c["level"] == 1 and top["first"] <= c["order"] <= top["last"]}
    grew = True
    while grew:
        extra = {c["cord_id"] for c in scene["cords"] if c["parent_cord_id"] in keep} - keep
        keep |= extra
        grew = bool(extra)
    scene["cords"] = [c for c in scene["cords"] if c["cord_id"] in keep]

    GEN.mkdir(exist_ok=True)
    for name, options in [("top-candidate-window", {"layout": "spaced"}),
                          ("top-candidate-illustrated", {"layout": "illustrated", "theme": "light", "y_scale": 7})]:
        svg = Quipu(scene).svg(**options)
        doc = pymupdf.open(stream=svg.encode("utf-8"), filetype="svg")
        pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE), alpha=True)
        out = GEN / f"{name}.png"
        pix.save(str(out))
        print(f"wrote {out} ({pix.width}x{pix.height})")


if __name__ == "__main__":
    main()

"""Renderiza PDFs fuente a PNG (solo lectura de las fuentes)."""
import pymupdf, pathlib, sys
BASE = pathlib.Path("C:/Users/LENOVO/Documents/home/Hackatones/Quipu")
OUT = BASE / "docs/kb/sources/img"
OUT.mkdir(parents=True, exist_ok=True)
jobs = [
    (BASE / "presentacion_hackathon.pdf", "pres", 1.6),
    (BASE / "hackaton-quipu-2026/dataset/sources/guides/huanuco-quipu.pdf", "guide", 1.6),
    (BASE / "La_mit'a_al_Tawaitinsuyu.pdf", "mita", 2.0),
]
for pdf, tag, zoom in jobs:
    doc = pymupdf.open(pdf)
    for i, page in enumerate(doc, 1):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
        pix.save(OUT / f"{tag}_p{i:02d}.png")
    print(tag, len(doc), "pages", doc.metadata)

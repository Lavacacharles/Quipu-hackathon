"""Verifica la aritmetica del modelo Huanuco (QU1001) a partir de data/raw/cords.csv.
Uso: python -I model_arithmetic.py"""
import csv, pathlib, itertools
BASE = pathlib.Path("C:/Users/LENOVO/Documents/home/Hackatones/Quipu/data/raw")
rows = list(csv.DictReader(open(BASE / "cords.csv", encoding="utf-8-sig")))
l1 = [r for r in rows if r["okr_level"] == "1"]
l1.sort(key=lambda r: int(r["recorded_order"]))
subs = [r for r in rows if r["okr_level"] == "2"]
v = [int(r["total_value"]) for r in l1]
col = [r["color_pattern"] for r in l1]
print("n_level1", len(l1), "n_subs", len(subs))
print("values", v)
print("colors", col)
S1 = sum(v); Ss = sum(int(r["total_value"]) for r in subs)
print("sum level1", S1, "sum subs", Ss, "sum all", S1 + Ss)
# model groups
groups = list(csv.DictReader(open(BASE / "model_group_spacing.csv", encoding="utf-8-sig")))
for g in groups:
    a, b = int(g["first_order"]), int(g["last_order"])
    s = sum(v[a-1:b])
    print(f"group {g['model_group']}: cords {a}-{b} sum={s} ({s/4000:.4f} of 4000, {s/S1:.4f} of S1) spacing={g['group_spacing_cm']} colors={col[a-1:b]}")
# slide blocks (protocol table)
def S(a, b): return sum(v[a-1:b])
blocks = {
 "Estatal-1 (1-6)": S(1,6), "800 (1-2)": S(1,2), "300 (3-4)": S(3,4), "400 (5-6)": S(5,6),
 "Extractores (7-10)": S(7,10), "Tejedores (11-12)": S(11,12), "Pastores (13)": S(13,13),
 "Productores (14-17)": S(14,17), "Cazadores (18)": S(18,18), "Artesanos (19-21)": S(19,21),
 "800 bloque (7-12)": S(7,12), "700 bloque slide (13-21)": S(13,21),
 "Local otros (22-24)": S(22,24), "500 Estatal (25)": S(25,25), "500 Local (26)": S(26,26),
}
for k, s in blocks.items(): print(f"{k}: {s}  /4000={s/4000:.4f}")
print("Estatal = 1-6 + 25 =", S(1,6) + S(25,25), "; +subs =", S(1,6)+S(25,25)+Ss)
print("Local = 7-21 + 26 =", S(7,21) + S(26,26), "; +22-24 =", S(7,24)+S(26,26))
# prefix sums / contiguous halves
pref = list(itertools.accumulate(v))
print("prefix", pref)
best = min(range(1, len(v)), key=lambda k: abs(pref[k-1] - S1/2))
print("best contiguous split after cord", best, pref[best-1], S1 - pref[best-1])
# runs of colors and values
def runs(seq):
    out=[]; i=0
    while i < len(seq):
        j=i
        while j+1 < len(seq) and seq[j+1]==seq[i]: j+=1
        out.append((seq[i], i+1, j+1, j-i+1)); i=j+1
    return out
print("color runs", runs(col))
print("value runs", [r for r in runs(v) if r[3] > 1])
from collections import Counter
print("value counts", Counter(v))
print("multiples of 10:", sum(x%10==0 for x in v), "of 20:", sum(x%20==0 for x in v), "of 40:", sum(x%40==0 for x in v), "of 100:", sum(x%100==0 for x in v))
print("color counts", Counter(col))

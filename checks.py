"""Consistency checks on Supplementary Table S2 that need no random-number generator,
plus a comparison of the two flanking column groups with the generated middle group.

Reads table_S2.csv (the transcription of mmc1.pdf pages 3-4). Prints numbered observations.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLUMNS = ["Brightness", "Transparency", "Color saturation"]
GROUPS = ["group 1", "group 2", "group 3"]

rows = list(csv.DictReader(open(HERE / "table_S2.csv", encoding="utf-8")))
text = {(g, c): [r[f"{c} ({g})"] for r in rows] for g in GROUPS for c in COLUMNS}
val = {k: np.array([float(x) for x in v]) for k, v in text.items()}
n_rows = len(rows)
pages = [r["pdf_page"] for r in rows]

print(f"1. Table S2 has {n_rows} rows ({pages.count('3')} on PDF page 3, {pages.count('4')} on page 4) "
      f"and 3 unlabelled groups of Brightness / Transparency / Color saturation columns: "
      f"{n_rows * 9} cells. The Methods give 'Number of Photos: 40'.")

print("2. Range of each column (the Methods say the data were min-max normalised to [0, 1], "
      "which puts exactly one 0 and one 1 in each column):")
for g in GROUPS:
    for c in COLUMNS:
        v = val[(g, c)]
        n0, n1, ngt1 = int((v == 0).sum()), int((v == 1).sum()), int((v > 1).sum())
        print(f"   {g} {c:<17} min {v.min():.3f}  max {v.max():.3f}  "
              f"exact 0: {n0}  exact 1: {n1}  above 1: {ngt1}")

print("3. Printed precision: number of cells printed with exactly 3 decimals (trailing zeros kept):")
for g in GROUPS:
    k = sum(len(t.split('.')[1]) == 3 if '.' in t else False for c in COLUMNS for t in text[(g, c)])
    short = [t for c in COLUMNS for t in text[(g, c)] if not ('.' in t and len(t.split('.')[1]) == 3)]
    print(f"   {g}: {k} of {3 * n_rows}" + (f"; the others are printed as {sorted(set(short))}" if short else ""))

print("4. Flanking groups compared with the middle group (group 2), same row and attribute:")
for g in ["group 1", "group 3"]:
    for c in COLUMNS:
        a, m = val[(g, c)], val[("group 2", c)]
        d = a - m
        r = np.corrcoef(a, m)[0, 1]
        same = int((d == 0).sum())
        print(f"   {g} {c:<17} r = {r:.4f}; difference mean {d.mean():+.4f}, SD {d.std(ddof=1):.4f}, "
              f"range {d.min():+.3f} to {d.max():+.3f}; identical cells {same} of {n_rows}")

print("5. Descriptive statistics of the middle group (the Methods name mean, median, std and var; "
      "the paper reports no values to compare with):")
for c in COLUMNS:
    v = val[("group 2", c)]
    print(f"   {c:<17} mean {v.mean():.4f}  median {np.median(v):.4f}  "
          f"std {v.std(ddof=1):.4f}  var {v.var(ddof=1):.4f}")

print("6. Pearson correlations between the three middle-group columns (the Methods describe "
      "corrcoef([Lum_norm, Par_norm, Col_norm]); no values are reported):")
m = np.column_stack([val[("group 2", c)] for c in COLUMNS])
cc = np.corrcoef(m.T)
print(f"   Brightness-Transparency {cc[0, 1]:+.3f}, Brightness-Color saturation {cc[0, 2]:+.3f}, "
      f"Transparency-Color saturation {cc[1, 2]:+.3f}")

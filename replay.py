"""Regenerate the middle column group (group 2) of Supplementary Table S2 with NumPy.

Recipe: np.random.seed(42), then 120 uniform draws on [0, 1); draws 0-39 are Brightness,
40-79 Transparency and 80-119 Color saturation, each rounded to 3 decimals.
(MATLAB: rng(42); X = rand(40, 3) gives the same 120 numbers, column by column.)

Reads table_S2.csv (the transcription), writes compare.csv and exits non-zero unless every
cell of group 2 equals the generated value rounded to the printed 3 decimals.
"""

import csv
import sys
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLUMNS = ["Brightness", "Transparency", "Color saturation"]
N_ROWS = 40

rs = np.random.RandomState(42)          # same stream as np.random.seed(42) and MATLAB rng(42)
draws = rs.random_sample(3 * N_ROWS)    # np.random.rand(120)
generated = {c: draws[k * N_ROWS:(k + 1) * N_ROWS] for k, c in enumerate(COLUMNS)}

rows = list(csv.DictReader(open(HERE / "table_S2.csv", encoding="utf-8")))
assert len(rows) == N_ROWS

out, ok, n = [], 0, 0
per_col = {c: 0 for c in COLUMNS}
for i, r in enumerate(rows):
    rec = {"row": r["row"], "pdf_page": r["pdf_page"]}
    for k, c in enumerate(COLUMNS):
        text = r[f"{c} (group 2)"]
        g = float(generated[c][i])
        places = len(text.split(".")[1]) if "." in text else 0
        printed = Decimal(repr(g)).quantize(Decimal(1).scaleb(-places), ROUND_HALF_EVEN)
        match = Decimal(text) == printed
        ok += match
        per_col[c] += match
        n += 1
        d = float(text) - g
        rec[f"{c}_draw"] = k * N_ROWS + i
        rec[f"{c}_published"] = text
        rec[f"{c}_generated"] = repr(g)
        rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if not match:
            print(f"MISMATCH row {r['row']} {c}: published {text}, generated {g!r}")
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Supplementary Table S2, column group 2 (middle), NumPy RandomState(42), uniform draws 0-119")
for k, c in enumerate(COLUMNS):
    print(f"  {c:<17} draws {k * N_ROWS:>3}-{(k + 1) * N_ROWS - 1:<3}  {per_col[c]} of {N_ROWS} cells reproduced")
print("wrote compare.csv")
print(f"{ok} of {n} published cells reproduced at the printed 3 decimals.")
sys.exit(0 if ok == n else 1)

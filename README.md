# Reproducing data in "Color changing object recognition and grabbing technology based on crystal butterfly algorithm and adaptive imitation" with a random number generator

**Summary**

- All 120 cells of the middle column group of Supplementary Table S2 (40 rows × Brightness, Transparency, Color saturation) equal the first 120 uniform draws of NumPy's `RandomState(42)`, rounded to 3 decimals: draws 0–39 are Brightness, 40–79 Transparency and 80–119 Color saturation. MATLAB's `rng(42); rand(40, 3)` gives the same numbers.
- The table is captioned "Attribute data in Multi-modal Fusion Image Model training", and the STAR Methods say the brightness, transparency and colour-saturation data "were collected using the Kinect DK depth camera" from 40 photos. The paper does not say the values were generated.
- The Methods say the data were min–max normalised to [0, 1]. None of the three matched columns contains a 0 or a 1 (Brightness runs from 0.021 to 0.970).
- The two flanking column groups of the same table are not reproduced, but each column follows the matched column closely (r = 0.995 to 0.999, row-by-row differences with SD 0.011 to 0.036).

## Paper

Zuoxun Wang, Chuanyu Cui, Jinxue Sui, Changkun Guo. "Color changing object recognition and grabbing technology based on crystal butterfly algorithm and adaptive imitation". *iScience* 27(8): 110457 (2024). DOI: [10.1016/j.isci.2024.110457](https://doi.org/10.1016/j.isci.2024.110457). Europe PMC: [PMC11363504](https://europepmc.org/article/PMC/PMC11363504).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's supplementary file "Document S1. Tables S1–S3" (`mmc1.pdf`), linked from the article page at <https://doi.org/10.1016/j.isci.2024.110457> and from Europe PMC (<https://europepmc.org/article/PMC/PMC11363504>, Supplementary Materials). Table S2 starts near the bottom of PDF page 3 and continues on page 4. It has 40 rows and three groups of columns headed Brightness, Transparency, Color saturation. The reproduced cells are the **middle group** (the 4th, 5th and 6th columns), all 40 rows. `table_S2.csv` in this repository is a transcription of the whole table (all nine columns, with the PDF page of each row), so you can check it against the original; the middle group is the columns marked `(group 2)`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/iScience-2024-PMC11363504-10.1016--j.isci.2024.110457-transparent-object-attributes.git
   cd iScience-2024-PMC11363504-10.1016--j.isci.2024.110457-transparent-object-attributes
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions. The MATLAB version (`replay.m`) runs in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S2, column group 2 (middle), NumPy RandomState(42), uniform draws 0-119
     Brightness        draws   0-39   40 of 40 cells reproduced
     Transparency      draws  40-79   40 of 40 cells reproduced
     Color saturation  draws  80-119  40 of 40 cells reproduced
   wrote compare.csv
   120 of 120 published cells reproduced at the printed 3 decimals.
   ```
   Success is the last line `120 of 120 ...` and exit status 0. The script writes `compare.csv` with the published value, the generator's exact output and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   x = np.random.rand(120)
   print('Brightness      ', np.round(x[0:3], 3))
   print('Transparency    ', np.round(x[40:43], 3))
   print('Color saturation', np.round(x[80:83], 3))
   ```
   Output:
   ```
   Brightness       [0.375 0.951 0.732]
   Transparency     [0.122 0.495 0.034]
   Color saturation [0.863 0.623 0.331]
   ```
   These are the first three rows of the middle group of Table S2 (PDF page 3): Brightness 0.375, 0.951, 0.732 (4th column); Transparency 0.122, 0.495, 0.034 (5th column); Color saturation 0.863, 0.623, 0.331 (6th column).
6. **The other language.** `octave --no-gui replay.m` (or `replay` in MATLAB) prints, as its last line, `120 of 120 published cells reproduced at the printed 3 decimals (MATLAB/Octave).`

## Table

Supplementary Table S2 is captioned "Table S2: Attribute data in Multi-modal Fusion Image Model training, related to Figure 4 and Figure 5." It has three unlabelled groups of three columns (Brightness, Transparency, Color saturation) and 40 rows.

What the paper says the data are:

- STAR Methods, "Intelligent grasping experiment": "Data Acquisition: Data on the brightness, transparency, and color saturation of transparent objects were collected using the Kinect DK depth camera. Specific experimental parameters are as follows: Number of Photos: 40."
- Main text, on the depth camera: "According to the dynamic trajectory, n action photos of transparent objects are captured through the depth camera. The depth camera model used in the experimental test is Kinect DK." and "For the convenience of testing, let n = 40."
- On preprocessing: "The sample data is normalized after cleaning." followed by min–max formulas (Equation 17) and "Data are compressed into the range [0, 1]."
- Data and code availability: "In the grabbing test of dismantling and stacking, the route data of butterfly trajectory and transparent object attribute data have been deposited at Mendeley Data, which are publicly available as of the date of publication."

The words "simulate" and "simulation" occur in the paper for the coloured balls ("colored balls used to simulate color changes under different lighting and background conditions") and for the grabbing processes of Figure 7 ("a total of five grabbing processes from Grab1 to Grab5 are simulated"), not for the attribute data of Table S2.

## Finding

```python
import numpy as np

# One seed, then 120 uniform numbers on [0, 1), drawn in order.
np.random.seed(42)

# Draws 0-39: Brightness, rows 1-40 of Table S2 (middle group)
brightness = np.random.rand(40)

# Draws 40-79: Transparency, rows 1-40
transparency = np.random.rand(40)

# Draws 80-119: Color saturation, rows 1-40
color_saturation = np.random.rand(40)

# Printed to 3 decimals
for row in range(40):
    print(f"{brightness[row]:.3f}  {transparency[row]:.3f}  {color_saturation[row]:.3f}")
```

- Each of the three columns is 40 uniform draws on [0, 1), rounded to 3 decimals, with no scaling or offset.
- The stream positions are consecutive: draws 0–39, 40–79 and 80–119 of seed 42, with no gap, in the order Brightness, Transparency, Color saturation. In MATLAB, `rng(42); X = rand(40, 3);` fills the same three columns in the same order (MATLAB's `rng(seed)` and NumPy's `RandomState(seed)` are the same Mersenne Twister stream with the same double conversion). The paper says its analyses used "MATLAB R2022a and Python", so either language fits.
- The table splits across two PDF pages (34 rows on page 3, 6 on page 4). The match continues across the page break. The screen, and its kit in `rngdetect_replay_kit/` ("Generator details" below), matched the 34 rows on page 3 (102 cells, draws 0–33, 40–73 and 80–113); the 6 rows on page 4 are draws 34–39, 74–79 and 114–119.
- No derived column is involved.
- The paper does not say these values were simulated or generated.

See "How to reproduce" for running and checking it.

## Published vs generated values

Middle column group of Table S2, first and last five rows; all 40 rows are in `compare.csv`.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">PDF page</th><th colspan="2">Brightness</th><th colspan="2">Transparency</th><th colspan="2">Color saturation</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>3</td><td>0.375</td><td>0.375</td><td>0.122</td><td>0.122</td><td>0.863</td><td>0.863</td></tr>
<tr><td>2</td><td>3</td><td>0.951</td><td>0.951</td><td>0.495</td><td>0.495</td><td>0.623</td><td>0.623</td></tr>
<tr><td>3</td><td>3</td><td>0.732</td><td>0.732</td><td>0.034</td><td>0.034</td><td>0.331</td><td>0.331</td></tr>
<tr><td>4</td><td>3</td><td>0.599</td><td>0.599</td><td>0.909</td><td>0.909</td><td>0.064</td><td>0.064</td></tr>
<tr><td>5</td><td>3</td><td>0.156</td><td>0.156</td><td>0.259</td><td>0.259</td><td>0.311</td><td>0.311</td></tr>
<tr><td colspan="8"><i>rows 6-35 in compare.csv</i></td></tr>
<tr><td>36</td><td>4</td><td>0.808</td><td>0.808</td><td>0.729</td><td>0.729</td><td>0.871</td><td>0.871</td></tr>
<tr><td>37</td><td>4</td><td>0.305</td><td>0.305</td><td>0.771</td><td>0.771</td><td>0.804</td><td>0.804</td></tr>
<tr><td>38</td><td>4</td><td>0.098</td><td>0.098</td><td>0.074</td><td>0.074</td><td>0.187</td><td>0.187</td></tr>
<tr><td>39</td><td>4</td><td>0.684</td><td>0.684</td><td>0.358</td><td>0.358</td><td>0.893</td><td>0.893</td></tr>
<tr><td>40</td><td>4</td><td>0.440</td><td>0.440</td><td>0.116</td><td>0.116</td><td>0.539</td><td>0.539</td></tr>
</table>

## Supporting observations

From `python checks.py`:

1. Table S2 has 40 rows (34 on PDF page 3, 6 on page 4) and three groups of three columns, 360 cells; the Methods give "Number of Photos: 40".
2. **Normalisation.** The Methods say the data were min–max normalised into [0, 1], which leaves exactly one 0 and one 1 in each column. The reproduced middle group has no 0 and no 1: Brightness 0.021–0.970, Transparency 0.006–0.987, Color saturation 0.025–0.930. The left group (group 1) has one 0 in each column, two cells printed as `1` in Transparency and two Transparency values above 1 (1.024, 1.056); the right group (group 3) has one value above 1 (Transparency 1.032).
3. **Printing.** The middle and right groups print every cell with 3 decimals, keeping trailing zeros (`0.200`, `0.020`). The left group prints 18 of its 120 cells with trailing zeros dropped (`0.16`, `0.27`, `0`, `1`).
4. **Flanking groups.** Each flanking column follows the middle column of the same attribute row by row. Left group: r = 0.9966, 0.9952, 0.9982 (Brightness, Transparency, Color saturation), differences from the middle group with SD 0.029, 0.036, 0.032. Right group: r = 0.9990, 0.9989, 0.9993, differences with SD 0.013, 0.019, 0.011. Only 2, 0, 0 (left) and 1, 0, 3 (right) cells are identical to the middle group.
5. The Methods describe computing the mean, median, standard deviation and variance of the normalised datasets in MATLAB, and Pearson correlations with `corrcoef`, but the paper reports none of these numbers, so there is nothing to check them against. For the middle group the means are 0.456, 0.476 and 0.500, and the pairwise correlations are +0.154, +0.246 and +0.048 (printed by `checks.py`).

## Authors' code (Data S1)

The paper's Data S1 (`mmc2.zip`, "Butterfly optimization algorithm, depalletizing and palletizing structure source code, related to Figure 9") contains MATLAB files. Two of them, `multimodalData_Training.m` and `optimization_series.m` (identical to each other), build the multimodal dataset with unseeded `rand`:

```matlab
function [Dt_Lum, Dt_Par, Dt_Col] = GenerateMultimodalDataset()
    num_samples = 100;
    num_features = 100;    
    Dt_Lum = rand(num_samples, num_features);
    Dt_Par = rand(num_samples, num_features);
    Dt_Col = rand(num_samples, num_features);
end
```

This code does not produce Table S2: it draws 100 × 100 matrices with no seed, while the table is 40 × 3 values from seed 42. It does show that the authors' supplied code for the multimodal training step uses random numbers in place of camera data for brightness (`Lum`), transparency (`Par`) and colour (`Col`). Neither the code nor the paper text says that Table S2 holds such values.

## Figure

Table S2 is "related to Figure 4 and Figure 5". Figure 4 ("Multimodal dataset design architecture") and Figure 5 ("Multi-modal fusion image model") are schematic diagrams with no axes or plotted values, so there is no figure comparison for these cells.

## Not explained

- **Left and right column groups of Table S2** (240 cells). They are not reproduced. The six columns and their row-by-row differences from the middle group (`screen/flank_columns.csv`, 12 columns of 40 values) were screened on the CPU against the detector's main index (31 generator and distribution types, 1,105 seeds each). The standard screen (ordered, sorted and trend passes) finished with no match (`screen/flank_columns.screen_standard.json`). The order-free `--deep` pass stopped at its 600-second limit with no match up to that point (`screen/flank_columns.screen_deep.json`), so it is incomplete. Their close agreement with the middle group (observation 4) fits values derived from the generated columns, for example by adding small perturbations, but the perturbations were not found and their source is not known.
- **Why the table has three groups.** The caption and Methods do not say what the three column groups are (for example three conditions, cameras or rounds).
- **Tables S1 and S3** were not examined here beyond the screen of the whole supplementary PDF, whose findings name only Table S2.

## Open checks

- The Mendeley Data deposit (<https://doi.org/10.17632/x9yw8k77vd.1>) is said to hold the "transparent object attribute data", and the code is on Zenodo (<https://doi.org/10.5281/zenodo.12542227>). Neither was downloaded for this reproduction; both should be compared with Table S2 and checked for a seed-42 call.
- Run the order-free (`--deep`) screen of `screen/flank_columns.csv` to completion on a GPU.
- Search for an earlier version of the work (thesis, preprint or conference paper by Chuanyu Cui or Zuoxun Wang). None was looked for.
- Whether Table 1 of the article ("Candidate feature data processing") was computed from the Table S2 values could not be checked; the paper does not give the computation.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-document screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | mmc1.pdf [page 3], column 'p3 col@x235 y2 | `np.random.seed(42)`, then `0 + 1 * np.random.random_sample(34)` | `rng(42)`, then `0 + 1 * rand(34, 1)` | 0–33 | 34 of 34 |
| F1B2 | mmc1.pdf [page 3], column 'p3 col@x299 y2 | `np.random.seed(42)`, then `0 + 1 * np.random.random_sample(74)` | `rng(42)`, then `0 + 1 * rand(74, 1)` | 40–73 | 34 of 34 |
| F1B3 | mmc1.pdf [page 3], column 'p3 col@x362 y2 | `np.random.seed(42)`, then `0 + 1 * np.random.random_sample(114)` | `rng(42)`, then `0 + 1 * rand(114, 1)` | 80–113 | 34 of 34 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_S2.csv` | Supplementary Table S2 transcribed from `mmc1.pdf` pages 3-4: all 40 rows and nine columns, with the PDF page of each row |
| `replay.py` | regenerates the middle column group with NumPy, compares every cell, writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same in MATLAB / GNU Octave (`rng(42); rand(40, 3)`) |
| `mt19937_seed42_state.txt` | the Mersenne Twister state for seed 42, loaded by `replay.m` in Octave |
| `compare.csv` | written by `replay.py`: draw number, published, generated (exact) and difference for every reproduced cell |
| `checks.py` | generator-free checks: ranges, printing, flanking groups, descriptive statistics |
| `screen/` | the flanking columns and their differences from the middle group (`flank_columns.csv`), and the `rngdetect screen` output for them (standard and deep passes) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "This work was funded by the Shandong Provincial Technology Innovation Guidance Program. Project number: YDZX2023030."

"""Figure 4, the authors' own calculation: spread of adoption rates in 2023 and 2024 over places, sectors and firm sizes,
compared with the boxes drawn in the paper (checks/figure_readings.tsv).

Whiskers: furthest value within 1.5 times the interquartile range (note of the figure).
Two things the paper does not say. Both are run in every combination and all are reported:
  quartiles   exclusive (default of box charts in Excel) or inclusive
  regions     strict:   NUTS 2 regions of the EU27, Belgium at NUTS 1 (the note of the figure, word for word)
              +single:  also the EU countries that form one region (Estonia, Latvia, Luxembourg, Cyprus, Malta)
              +norway:  also the regions of Norway (the text and Figure 6 use them)
Default, fixed before the comparison: exclusive, strict."""
import csv, os
import numpy as np
from common import *
a, reg, size = oecd_archived(), eurostat("isoc_r_eb_ain2"), eurostat("isoc_eb_ai")
ALL, SINGLE = "C10-S951_X_K", ["EE", "LV", "LU", "CY", "MT"]
CAPITAL = "AT13 BE1 BG41 CZ01 DK01 EL30 ES30 FI1B FR10 HR05 HU11 IE06 ITI4 LT01 NL32 PL91 PT17 RO32 SE11 SI04 SK01 DE30 NO08".split() + SINGLE
STAT = ["whisker low", "Q1", "median", "Q3", "whisker high", "mean"]
read = {(r["item"], int(r["year"])): float(r["reading"]) for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t") if r["figure"] == "4"}

def table(method, sample):
    def is_region(g):
        return ((len(g) == 4 and (g[:2] in EU27 and g[:2] != "BE" or "+norway" in sample and g[:2] == "NO")) or g in ("BE1", "BE2", "BE3")
                or "+single" in sample and g in SINGLE)
    def regions(y, act, keep=lambda g: True):
        return [v for (g, yy, n, s), v in reg.items() if yy == y and n == act and s == "GE10" and is_region(g) and keep(g)]
    seg = {
        # Korea's value of 2023 was not in the table when the authors read it (they use 2022): left out
        "Countries": lambda y: [a[c, y, "_T", "S_GE10"] for c in OECD + ["BGR", "HRV", "ROU"] if (c, y, "_T", "S_GE10") in a and (c, y) != ("KOR", 2023)],
        "Regions": lambda y: regions(y, ALL), "Capital regions": lambda y: regions(y, ALL, lambda g: g in CAPITAL),
        "Non-capital regions": lambda y: regions(y, ALL, lambda g: g not in CAPITAL),
        "Manufacturing": lambda y: regions(y, "C"), "Services": lambda y: regions(y, "G45-S951_X_K"), "Utilities": lambda y: regions(y, "D_E"),
        "SMEs": lambda y: [size[c, y, ALL, "10-249"] for c in EU27 if (c, y, ALL, "10-249") in size],
        "Large firms": lambda y: [size[c, y, ALL, "GE250"] for c in EU27 if (c, y, ALL, "GE250") in size]}
    for k, f in seg.items():
        for y in (2023, 2024):
            v = np.array(f(y)); q1, m, q3 = np.quantile(v, [.25, .5, .75], method=method); i = 1.5 * (q3 - q1)
            for n, x in zip(STAT, (v[v >= q1 - i].min(), q1, m, q3, v[v <= q3 + i].max(), v.mean())):
                yield k, y, len(v), n, float(x), read[f"{k} {n}", y]

full, summ = [], []
for method, q in (("weibull", "exclusive"), ("linear", "inclusive")):
    for sample in ("strict", "strict+single", "strict+norway", "strict+single+norway"):
        t = list(table(method, sample))
        full += [[q, sample, k, y, n, s, f"{x:.2f}", f"{p:.2f}", f"{x - p:+.2f}"] for k, y, n, s, x, p in t]
        for grp, ks in (("countries, SMEs, large firms", ("Countries", "SMEs", "Large firms")), ("regions and sectors", None)):
            e = [abs(x - p) for k, y, n, s, x, p in t if (k in ks if ks else k not in ("Countries", "SMEs", "Large firms"))]
            summ.append([q, sample, grp, len(e), sum(z <= .15 for z in e), sum(z <= .5 for z in e), f"{np.mean(e):.3f}", f"{max(e):.2f}"])
write(os.path.join(OUT, "figure4.tsv"), ["quartiles", "regions used", "segment", "year", "n", "statistic", "ours", "drawn in the paper", "difference"], full)
H = ["quartiles", "regions used", "group", "values", "within 0.15 points", "within 0.5 points", "mean gap", "largest gap"]
write(os.path.join(CHK, "figure4_variants.tsv"), H, summ); print(*H, sep="\t")
for s in summ: print(*s, sep="\t")

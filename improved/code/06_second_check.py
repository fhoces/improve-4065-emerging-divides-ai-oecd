"""Second check, 23 December 2026: five questions about the results of the other scripts. Writes out/second_check.tsv.

1. Do the published averages enter the calculation? They are removed (and then replaced by 99) before the rule is applied.
2. Is the EU share the same by another path: size class by size class, with the firms of each class?
3. Was Eurostat's table the same on the day the authors read it (7 May 2025)?
4. Do the points of Figure 3 agree with the table? 05_figures_2_3.py did not compare them.
5. Is one region behind the misses for capital regions in Figure 4?"""
import csv, json, os
import numpy as np
from common import *
size, arch, reg = eurostat("isoc_eb_ai"), oecd_archived(), eurostat("isoc_r_eb_ain2")
ALL, A = "C10-S951_X_K", ("_T", "S_GE10"); rows = []
def add(q, what, ours, against, note=""): rows.append([q, what, ours, against, note]); print(*rows[-1], sep="\t")
def eu(t, year=2024):
    w = firms(year, "EGE10"); return sum(w[c] * t[c, year, ALL, "GE10"] for c in EU27) / sum(w.values())

# 1
base = eu(size), oecd_average(arch, 2024)[0]
for label, v in (("removed", None), ("replaced by 99", 99.0)):
    s, o = dict(size), dict(arch)
    for t, areas in ((s, {k[0] for k in size if k[0] not in EU27}), (o, {k[0] for k in arch if k[0] not in OECD})):
        for k in list(t):
            if k[0] in areas:
                if v is None: del t[k]
                else: t[k] = v
    x = eu(s), oecd_average(o, 2024)[0]
    assert x == base
    add(1, f"EU and OECD 2024, every area that is not a member country {label}", f"{x[0]:.3f} and {x[1]:.3f}", f"{base[0]:.3f} and {base[1]:.3f}", "no change: only country shares and numbers of firms enter")

# 2
num = den = 0
for s, z in (("10-49", "E10T49"), ("50-249", "E50T249"), ("GE250", "EGE250")):
    w = firms(2024, z); num += sum(w[c] * size[c, 2024, ALL, s] for c in EU27); den += sum(w.values())
add(2, "EU 2024 from three size classes in 27 countries", f"{num / den:.3f}", f"{base[0]:.3f}", "81 shares and 81 numbers of firms")

# 3
j = json.load(open(os.path.join(INP, "eurostat_2025-05-07.json")))
old = {g: j["value"].get(str(i)) for g, i in j["dimension"]["geo"]["category"]["index"].items()}
add(3, "countries whose 2024 share is the same as on 7 May 2025", sum(old[c] == size[c, 2024, ALL, "GE10"] for c in EU27), 27, "table last updated " + j["updated"][:10])
add(3, "EU 2024 from the shares of 7 May 2025", f"{eu({(c, 2024, ALL, 'GE10'): old[c] for c in EU27}):.3f}", f"{base[0]:.3f}")

# 4. Points and countries are paired by rank of the change from 2023 to 2024, so the rate of 2021, which is tested, plays no part.
read = [r for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t")]
f3 = {r["item"]: float(r["reading"]) for r in read if r["figure"] == "3"}
pts = sorted((f3[f"point {i} change"], f3[f"point {i} rate"]) for i in range(1, len(f3) // 2 + 1))
val = lambda c, y: oecd_average(arch, y, latest={"KOR": 2022})[0] if c == "OECD" else arch.get((c, y) + A)
cs = sorted((val(c, 2024) - val(c, 2023), c) for c in {k[0] for k in arch} - {"BGR"} if None not in (val(c, 2021), val(c, 2023), val(c, 2024)))  # BGR is not drawn
assert len(pts) == len(cs) == 28
for i in range(27):   # two areas with almost the same change (under 0.03 points apart) cannot be told apart by rank: the closer pairing is kept
    if cs[i + 1][0] - cs[i][0] < .03:
        gap = lambda p, q: abs(pts[i][1] - val(p, 2021)) + abs(pts[i + 1][1] - val(q, 2021))
        if gap(cs[i + 1][1], cs[i][1]) < gap(cs[i][1], cs[i + 1][1]): cs[i], cs[i + 1] = cs[i + 1], cs[i]
out = []
for (dy, x), (chg, c) in zip(pts, cs):
    out.append([c, f"{val(c, 2021):.2f}", f"{x:.2f}", f"{val(c, 2020):.2f}" if val(c, 2020) is not None else "", f"{chg:+.2f}", f"{dy:+.2f}", "yes" if abs(x - val(c, 2021)) <= .05 else "no"])
write(os.path.join(CHK, "figure3.tsv"), ["area", "table, rate 2021", "drawn, rate 2021", "table, rate 2020", "table, change 2023 to 2024", "drawn, change", "rate 2021 within 0.05 points"], sorted(out))
add(4, "Figure 3, changes 2023 to 2024 within 0.05 points", sum(abs(float(r[4]) - float(r[5])) <= .05 for r in out), 28)
add(4, "Figure 3, rates of 2021 within 0.05 points", sum(r[-1] == "yes" for r in out), 28, "others: " + "; ".join(f"{r[0]} drawn at {r[2]}, table 2021 {r[1]}, table 2020 {r[3]}" for r in sorted(out) if r[-1] == "no"))
d = {r[0]: float(r[2]) for r in out}
eur = [c for c in d if c not in ("OECD", "EU27", "NOR", "TUR")]; mem = [c for c in d if c in OECD]
add(4, "Figure 3, range of the drawn rates of 2021, EU countries", f"{min(d[c] for c in eur):.1f} to {max(d[c] for c in eur):.1f}", "2 to 16", "the text of pages 7 and 15")
add(4, "Figure 3, range of the drawn rates of 2021, OECD countries", f"{min(d[c] for c in mem):.1f} to {max(d[c] for c in mem):.1f}", "2 to 16", "highest: Denmark; second highest: Finland, " + f"{d['FIN']:.1f}")

# 5. Regions of the EU and Norway, exclusive quartiles, as in 03_figure4.py; the one change is Bratislava (SK01).
CAPITAL = "AT13 BE1 BG41 DK01 ES30 HR05 HU11 LT01 RO32 SI04 SK01 NO08".split()       # those with a value in 2023 or 2024
f4 = {(r["item"], int(r["year"])): float(r["reading"]) for r in read if r["figure"] == "4"}
def box(v):
    v = np.array(v); q1, m, q3 = np.quantile(v, [.25, .5, .75], method="weibull"); i = 1.5 * (q3 - q1)
    return v[v >= q1 - i].min(), q1, m, q3, v[v <= q3 + i].max(), v.mean()
for label, cap in (("counted as a capital region (default)", CAPITAL), ("counted as a non-capital region", [c for c in CAPITAL if c != "SK01"])):
    e = []
    for y in (2023, 2024):
        r = {g: v for (g, yy, n, s), v in reg.items() if yy == y and n == ALL and s == "GE10" and (len(g) == 4 and g[:2] in EU27 + ["NO"] and g[:2] != "BE" or g in ("BE1", "BE2", "BE3"))}
        for seg, keep in (("Capital regions", lambda g: g in cap), ("Non-capital regions", lambda g: g not in cap)):
            e += [abs(x - f4[f"{seg} {n}", y]) for n, x in zip(("whisker low", "Q1", "median", "Q3", "whisker high", "mean"), box([v for g, v in r.items() if keep(g)]))]
    add(5, f"Figure 4, capital and non-capital regions within 0.15 points, Bratislava {label}", sum(z <= .15 for z in e), len(e), f"largest gap {max(e):.2f}")
write(os.path.join(OUT, "second_check.tsv"), ["question", "what", "result", "against", "note"], rows)

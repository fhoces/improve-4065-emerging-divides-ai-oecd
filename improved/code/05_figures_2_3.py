"""Figure 2 (rates of 2023 and 2024) against the drawing, and the points of Figure 3 (rate of 2021, change from 2023 to 2024).
The country values are looked up in the archived OECD table; the OECD point is computed with the OECD rule; the changes are computed."""
import csv, os
from common import *
a = oecd_archived(); rows = []
read = [r for r in csv.DictReader(open(os.path.join(CHK, "figure_readings.tsv")), delimiter="\t") if r["figure"] == "2"]
for r in read:
    c, y, p = r["item"], int(r["year"]), float(r["reading"])
    if c == "OECD": v, k = oecd_average(a, y, latest={"KOR": 2022})[0], "computed (Korea at 2022)"
    else: v, k = a.get((c, y, "_T", "S_GE10")), "looked up"
    rows.append([c, y, k, f"{v:.2f}", f"{p:.2f}", f"{v - p:+.2f}", "yes" if abs(v - p) <= .05 else "no"])
write(os.path.join(CHK, "figure2.tsv"), ["area", "year", "kind", "ours", "drawn in the paper", "difference", "within 0.05 points"], rows)
print("Figure 2:", sum(r[-1] == "yes" for r in rows), "of", len(rows), "within 0.05 points; others:", [r for r in rows if r[-1] == "no"])
fig3 = []
for c in sorted({k[0] for k in a}):
    if c == "OECD": x, b, d = (oecd_average(a, y, latest={"KOR": 2022})[0] for y in (2021, 2023, 2024))
    else: x, b, d = (a.get((c, y, "_T", "S_GE10")) for y in (2021, 2023, 2024))
    if None not in (x, b, d): fig3.append([c, f"{x:.2f}", f"{d - b:+.2f}", f"{d / b:.2f}"])
write(os.path.join(OUT, "figure3_points.tsv"), ["area", "rate 2021", "change 2023 to 2024, points", "2024 over 2023"], fig3)
print("Figure 3:", len(fig3), "points (the paper labels 28)")

"""Read the drawn positions of Figures 2, 3 and 4 from the PDF of the paper (they are vector drawings) and turn them into
percentages with the grid lines of each axis. Result: checks/figure_readings.tsv, kept so that the PDF is not needed again.
Needs PyMuPDF. Usage: python3 04_read_figures.py <paper.pdf>"""
import os, sys
import fitz
from common import CHK, write
d = fitz.open(sys.argv[1]); rows = []
near = lambda c, t: c is not None and all(abs(x - y) < .02 for x, y in zip(c, t))
def words(p): return [(w[4], (w[0] + w[2]) / 2, (w[1] + w[3]) / 2) for w in d[p].get_text("words")]

# Figure 2, page 14. Left panel: 0 at 334.96, 30 at 217.20. Triangles are the 2023 values (their centre is the value).
y0, u = 334.96, (334.96 - 217.20) / 30
names = [(w, x) for w, x, y in words(13) if 339 < y < 358 and x < 425 and w.isupper() and len(w) > 2]
name = lambda x: min(names, key=lambda n: abs(n[1] - x))[0]
for g in d[13].get_drawings():
    r, x = g["rect"], (g["rect"].x0 + g["rect"].x1) / 2
    if r.y0 < 215 and r.width < 10: continue                                   # legend
    if g["type"] == "fs" and x < 425 and r.width < 6: rows.append(["2", name(x), "2023", (y0 - (r.y0 + r.y1) / 2) / u])
    if g["type"] == "f" and near(g["fill"], (.75, 0, 0)) or (g["type"] == "f" and near(g["fill"], (0, .12, .38)) and r.width < 10):
        rows.append(["2", name(x), "2024", (y0 - r.y0) / u])
    if g["type"] == "f" and near(g["fill"], (0, .12, .38)) and 300 < r.width < 340:  # the other bars are one path: one rectangle each
        pts = [it[1] if it[0] == "re" else None for it in g["items"]]
        for q in pts:
            if q is not None: rows.append(["2", name((q.x0 + q.x1) / 2), "2024", (y0 - q.y0) / u])
        P = [it for it in g["items"] if it[0] == "l"]
        for it in P:                                                            # tops: short horizontal lines above the base line
            a, b = it[1], it[2]
            if abs(a.y - b.y) < .01 and abs(a.x - b.x) > 3 and min(a.y, b.y) < y0 - .5: rows.append(["2", name((a.x + b.x) / 2), "2024", (y0 - a.y) / u])

# Figure 4, page 16: three panels, each with its own axis (position of 0, position of the top grid line, value there).
AX = [(105, 240, 389.40, 297.59, 40, ["Countries", "Regions", "Capital regions", "Non-capital regions"]),
      (300, 410, 392.75, 298.01, 45, ["Manufacturing", "Services", "Utilities"]), (445, 515, 392.33, 296.76, 80, ["SMEs", "Large firms"])]
dr = d[15].get_drawings()
for a, b, zero, top, val, seg in AX:
    box = sorted((g for g in dr if g["type"] == "fs" and a < g["rect"].x0 < b), key=lambda g: g["rect"].x0)
    assert len(box) == 2 * len(seg), (seg, len(box))
    v = lambda y: (zero - y) / (zero - top) * val
    for i, g in enumerate(box):
        r = g["rect"]; mid = (r.x0 + r.x1) / 2
        L = [h["rect"] for h in dr if h["type"] == "s" and abs((h["rect"].x0 + h["rect"].x1) / 2 - mid) < 1.5 and h["rect"].width < 20]
        flat = sorted(h.y0 for h in L if h.height < .05 and h.width > 2.5)
        cross = [(h.y0 + h.y1) / 2 for h in L if h.height > 3 and h.width > 3]
        inside = [y for y in flat if r.y0 + .3 < y < r.y1 - .3]
        assert len(inside) == 1 and cross, (seg[i // 2], flat, cross)
        for n, y in (("whisker low", flat[-1]), ("Q1", r.y1), ("median", inside[0]), ("Q3", r.y0), ("whisker high", flat[0]), ("mean", cross[0])):
            rows.append(["4", seg[i // 2] + " " + n, str(2023 + i % 2), v(y)])
# Figure 3, page 15: 28 points. x = rate of 2021 (0 at 165.66, 30 at 461.09), y = change 2023 to 2024 (0 at 443.88, 16 at 257.23).
# The labels stand left, right, above or below the points, so the points are saved without a name.
pt = sorted(((g["rect"].x0 + g["rect"].x1) / 2, (g["rect"].y0 + g["rect"].y1) / 2) for g in d[14].get_drawings()
            if g["type"] in ("f", "fs") and 3 < g["rect"].width < 8 and abs(g["rect"].width - g["rect"].height) < 1)
assert len(pt) == 28, len(pt)
for i, (x, y) in enumerate(pt, 1):
    rows.append(["3", f"point {i} rate", "2021", (x - 165.66) / (461.09 - 165.66) * 30])
    rows.append(["3", f"point {i} change", "2024", (443.88 - y) / (443.88 - 257.23) * 16])
write(os.path.join(CHK, "figure_readings.tsv"), ["figure", "item", "year", "reading"], [[f, i, y, f"{x:.3f}"] for f, i, y, x in rows])
print(len(rows), "readings")

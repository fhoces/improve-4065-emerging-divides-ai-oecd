"""Main output: share of firms using AI in 2024, EU27 (paper: 13.5) and OECD area (paper: 13.9).

COMPUTED   the share of the area from the shares of its countries.
           EU27: sum(share x number of firms) / sum(number of firms), the ratio Eurostat describes in its survey manual.
           OECD: plain mean over member countries, newest value of the year or the three years before.
LOOKED UP  the area's own cell in the published table. Nothing is calculated there. Kept apart in the output.
The shares of the countries are always read from the published tables: the survey answers are private."""
import os, statistics
from common import *
size, arch, now = eurostat("isoc_eb_ai"), oecd_archived(), oecd_today()
ALL, Z = "C10-S951_X_K", {"GE10": "EGE10", "10-49": "E10T49", "50-249": "E50T249", "GE250": "EGE250"}

def eu(year, s="GE10"):
    w = firms(year, Z[s]); cs = [c for c in EU27 if (c, year, ALL, s) in size]
    return sum(w[c] * size[c, year, ALL, s] for c in cs) / sum(w[c] for c in cs), len(cs), statistics.mean(size[c, year, ALL, s] for c in cs)

rows, chk = [], []
def add(what, kind, paper, value, how, n=""):
    rows.append([what, kind, paper, f"{value:.3f}", f"{100 * (value / paper - 1):+.1f}%", "yes" if abs(value / paper - 1) <= .04 else "no",
                 "yes" if round(value, len(str(paper).partition(".")[2])) == paper else "no", n, how])

v, n, plain = eu(2024)
add("EU27 2024", "computed", 13.5, v, "country shares (Eurostat isoc_eb_ai) weighted by the number of firms of the same survey year", n)
add("EU27 2024", "looked up", 13.5, size["EU27_2020", 2024, ALL, "GE10"], "cell of Eurostat isoc_eb_ai")
add("EU27 2024", "contrast", 13.5, plain, "plain mean of the 27 countries, no counts: not the rule, shows that the weights matter", n)
v, n, _ = eu(2023)
add("EU27 2023", "computed", 8, v, "as for 2024", n)
v, u = oecd_average(arch, 2024)
add("OECD 2024", "computed", 13.9, v, "OECD rule on the table archived 16 July 2025, all its values", len(u))
write(os.path.join(OUT, "oecd_2024_countries.tsv"), ["country", "year used", "share"], [[c, y, f"{x:.4f}"] for c, (y, x) in u.items()])
v, u = oecd_average(arch, 2024, latest={"KOR": 2022})
add("OECD 2024", "computed", 13.9, v, "same, with Korea at 2022, the year the paper uses for Korea (Figure 2 and executive summary)", len(u))
v, u = oecd_average(now, 2024)
add("OECD 2024", "computed", 13.9, v, "OECD rule on the table as served today (Korea 2024 and Japan 2023 were added since)", len(u))
add("OECD 2024", "looked up", 13.9, arch["OECD", 2024, "_T", "S_GE10"], "cell of the OECD table archived 16 July 2025")
add("OECD 2024", "looked up", 13.9, now["OECD", 2024, "_T", "S_GE10"], "cell of the OECD table as served today")
only = [arch[c, 2024, "_T", "S_GE10"] for c in OECD if (c, 2024, "_T", "S_GE10") in arch]
add("OECD 2024", "contrast", 13.9, statistics.mean(only), "plain mean of the members with a 2024 value only: not the rule", len(only))
H = ["output", "kind", "paper", "value", "difference", "within 4 percent", "rounds to the paper", "countries", "how"]
write(os.path.join(OUT, "main_output.tsv"), H, rows)

# The two rules are tested on every cell where the agency prints its own average. The paper's numbers play no part here.
for y in (2021, 2023, 2024, 2025):
    for s in Z:
        v, n, _ = eu(y, s); p = size["EU27_2020", y, ALL, s]
        chk.append(["EU27 rule", y, "all", s, f"{v:.3f}", p, "yes" if abs(v - p) <= .05 else "no", n])
for label, t in (("OECD rule, archived table", arch), ("OECD rule, table of today", now)):
    for (c, y, a, s), p in sorted(t.items()):
        if c == "OECD":
            v, u = oecd_average(t, y, a, s)
            chk.append([label, y, a, s, f"{v:.6f}", f"{p:.6f}", "yes" if abs(v - p) < 1e-6 else "no", len(u)])
write(os.path.join(CHK, "rules_against_agency_cells.tsv"), ["rule", "year", "activity", "size", "computed", "agency cell", "agrees", "countries"], chk)
for r in rows: print(*r[:8], sep="\t")
for l in dict.fromkeys(c[0] for c in chk):
    q = [c for c in chk if c[0] == l]; print(l, sum(c[6] == "yes" for c in q), "of", len(q), "cells agree")
for w in (0, 1, 2, 4):
    q = [(k, p) for k, p in arch.items() if k[0] == "OECD"]
    print("  OECD rule with a window of", w, "years:", sum(abs((oecd_average(arch, k[1], k[2], k[3], w)[0] or 0) - p) < 1e-6 for k, p in q), "of", len(q))

"""Other numbers printed in the text on firms' use of AI. kind = computed (a calculation on table cells) or looked up (one cell)."""
import os
from common import *
a, sec, reg, size = oecd_archived(), eurostat("isoc_eb_ain2"), eurostat("isoc_r_eb_ain2"), eurostat("isoc_eb_ai")
T, G, ALL = "_T", "S_GE10", "C10-S951_X_K"
rows = []
def add(page, what, paper, value, kind, note=""):
    d = len(str(paper).partition(".")[2])
    if "above" in note: ok = value > paper                      # the paper gives a bound, not a value
    else: ok = abs(round(value, d) - paper) < 1e-9
    rows.append([page, what, paper, f"{value:.2f}", "yes" if ok else "no", kind, note])
def r(c, y, act=T, s=G): return a[c, y, act, s]
EUA = "AUT BEL BGR HRV CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX NLD POL PRT ROU SVK SVN ESP SWE".split()
def rng(y, area): v = {c: r(c, y) for c in area if (c, y, T, G) in a}; return min(v.values()), max(v.values()), min(v, key=v.get), max(v, key=v.get)
for c, p in (("DNK", 28), ("SWE", 25), ("FIN", 24), ("BEL", 25)): add(7, f"{c} 2024", p, r(c, 2024), "looked up", "the paper gives Nordic countries as 24 to 28" if c != "BEL" else "")
add(7, "KOR 2022", 28, r("KOR", 2022), "looked up")
for y, lo, hi in ((2021, 2, 16), (2024, 4, 28)):     # page 7 says OECD area, page 15 says EU27 area: both are shown
    for lab, area in (("EU", EUA), ("OECD", OECD)):
        m, M, cm, cM = rng(y, area)
        add("7, 15", f"lowest {lab} country {y}", lo, m, "computed", cm); add("7, 15", f"highest {lab} country {y}", hi, M, "computed", cM)
        add("7, 15", f"gap between {lab} countries {y}, points", hi - lo, M - m, "computed")
for c, p in (("EST", 2.7), ("SWE", 2.4), ("GRC", 2.4), ("NOR", 2.3)): add(14, f"{c} 2024 over 2023", p, r(c, 2024) / r(c, 2023), "computed", "above" if c in ("SWE", "GRC") else "")
for act, p, nm in (("J", 44, "information and communication"), ("M", 26, "professional, scientific and technical")): add(19, f"OECD 2024, {nm}", p, oecd_average(a, 2024, act)[0], "computed", "OECD rule")
add(19, "SWE 2024, professional, scientific and technical", 53, r("SWE", 2024, "M"), "looked up", "above")
for c in ("DNK", "SWE", "FIN"): add(19, f"{c} 2024, information and communication ", 66.7, r(c, 2024, "J"), "looked up", "above (more than two thirds)")
s, l = oecd_average(a, 2024, T, "S10T49")[0], oecd_average(a, 2024, T, "S_GE250")[0]
add(21, "OECD 2024, small firms", 12, s, "computed", "OECD rule"); add(21, "OECD 2024, large firms", 39, l, "computed", "OECD rule"); add(21, "large over small, OECD 2024", 3.3, l / s, "computed")
sk, lk = (oecd_average(a, 2024, T, z, latest={"KOR": 2022})[0] for z in ("S10T49", "S_GE250"))
add(21, "OECD 2024, small firms, Korea at 2022", 12, sk, "computed"); add(21, "OECD 2024, large firms, Korea at 2022", 39, lk, "computed"); add(21, "large over small, Korea at 2022", 3.3, lk / sk, "computed")
for c, p in (("FIN", 70), ("BEL", 66), ("DNK", 63), ("EU27", 41)): add(21, f"{c} 2024, large firms", p, r(c, 2024, T, "S_GE250"), "looked up")
u = {c: sec.get((c, 2024, "D35", "GE10")) for c in ("EU27_2020", "DK", "NL", "NO")}
for c, x in u.items():
    if x is not None: add(19, f"{c} 2024, electricity, gas, steam (utilities)", 26 if c == "EU27_2020" else 44, x, "looked up", "" if c == "EU27_2020" else "above")
for g, p23, p24, nm in (("BE1", None, 32, "Brussels (more than)"), ("AT13", 16, 26, "Vienna"), ("NO08", 12, 26, "Oslo and Viken (almost)"), ("DK04", None, 35, "Central Jutland"), ("DK02", None, 28, "Region Zealand"),
                        ("DK03", None, 21, "Southern Denmark"), ("AT33", None, 21, "Tirol (around)"), ("AT34", None, 21, "Vorarlberg (around)"), ("AT31", None, 21, "Upper Austria (around)"), ("BE2", None, 25, "Flemish region")):
    for y, p in ((2023, p23), (2024, p24)):
        if p: add("17, 18", f"{nm} {y}", p, reg[g, y, ALL, "GE10"], "looked up", g)
write(os.path.join(OUT, "text_numbers.tsv"), ["pdf page", "number", "paper", "ours", "agrees (rounds to the paper, or respects its bound)", "kind", "note"], rows)
for x in rows: print(*x, sep="\t")
for k in ("computed", "looked up"): q = [x for x in rows if x[5] == k]; print(k, sum(x[4] == "yes" for x in q), "of", len(q))

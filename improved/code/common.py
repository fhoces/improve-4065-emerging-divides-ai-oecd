"""Shared readers. All inputs are public tables saved in inputs/ by 00_fetch.py."""
import csv, gzip, os, re, statistics
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INP, OUT, CHK = (os.path.join(ROOT, d) for d in ("inputs", "out", "checks"))

# OECD members (38). A member with no row in the table simply does not enter an average.
OECD = ("AUS AUT BEL CAN CHE CHL COL CRI CZE DEU DNK ESP EST FIN FRA GBR GRC HUN IRL ISL ISR ITA JPN KOR LTU LUX LVA "
        "MEX NLD NOR NZL POL PRT SVK SVN SWE TUR USA").split()
EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()

def oecd_archived():
    """OECD table as the Internet Archive saved it on 16 July 2025: {(area, year, activity, size): percent}."""
    g = "{http://www.sdmx.org/resources/sdmxml/schemas/v2_1/data/generic}"
    t = {}
    for o in ET.parse(os.path.join(INP, "oecd_archived_2025-07-16.xml")).iter(g + "Obs"):
        k = {v.get("id"): v.get("value") for v in o.find(g + "ObsKey")}
        x = o.find(g + "ObsValue")
        if x is not None and x.get("value") not in (None, "", "NaN"):
            t[k["REF_AREA"], int(k["TIME_PERIOD"]), k["ACTIVITY"], k["SIZE_CLASS"]] = float(x.get("value"))
    return t

def oecd_today():
    """The same table as the OECD serves it on the day of the download."""
    with open(os.path.join(INP, "oecd_today.csv")) as f:
        return {(r["REF_AREA"], int(r["TIME_PERIOD"]), r["ACTIVITY"], r["SIZE_CLASS"]): float(r["OBS_VALUE"])
                for r in csv.DictReader(f) if r["OBS_VALUE"]}

def eurostat(name, indicator="E_AI_TANY", unit="PC_ENT"):
    """One Eurostat table: {(geo, year, activity, size): percent}. Flags (b, u) are dropped, ':' is missing."""
    t = {}
    with open(os.path.join(INP, name + ".tsv")) as f:
        head = f.readline().rstrip("\n").split("\t")
        dims, years = head[0].split("\\")[0].split(","), [int(y) for y in head[1:]]
        for line in f:
            k, *v = line.rstrip("\n").split("\t")
            d = dict(zip(dims, k.split(",")))
            if d["indic_is"] != indicator or d["unit"] != unit: continue
            for y, x in zip(years, v):
                m = re.match(r"\s*(-?[\d.]+)", x)
                if m: t[d["geo"], y, d["nace_r2"], d["size_emp"]] = float(m[1])
    return t

def firms(year, size):
    """Number of enterprises (thousand) behind the survey, by EU country, from Eurostat's reference population workbook.
    Belgium is left blank there: taken as the EU total of the same file minus the other 26 countries."""
    import openpyxl
    wb = openpyxl.load_workbook(os.path.join(INP, "refpop_ENT_2009-2025.xlsx"), read_only=True)
    p = {}
    for y, c, v, s, a, u, x, fl in wb["2025"].iter_rows(min_row=3, values_only=True):
        if y == year and s == size and a == "C10TS951XK" and v == "ENT" and isinstance(x, (int, float)): p[c] = x
    w = {c: p[c] for c in EU27 if c in p}
    missing = [c for c in EU27 if c not in w]
    assert missing == ["BE"], missing
    w["BE"] = p["EU27_2020"] - sum(w.values())
    return w

def oecd_average(t, year, activity="_T", size="S_GE10", window=3, latest=None):
    """The OECD's own average: plain mean over member countries of the newest value of `year` or the `window` years before.
    latest = {country: year} ignores that country's values after the given year (an older state of the table)."""
    used = {}
    for c in OECD:
        for y in range(year, year - window - 1, -1):
            if latest and y > latest.get(c, 9999): continue
            if (c, y, activity, size) in t:
                used[c] = (y, t[c, y, activity, size]); break
    return (statistics.mean(v for _, v in used.values()) if used else None), used

def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(header); w.writerows(rows)

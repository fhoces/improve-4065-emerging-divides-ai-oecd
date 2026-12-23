"""Download the public inputs into inputs/ (standard library only). Existing files are kept; use --again to replace them.
Every line of inputs/SOURCES.tsv gives address, date, version and sha256 of the files used for the published results.
A later download of the living tables can differ: the agencies revise them."""
import csv, hashlib, os, sys, urllib.request
from common import INP
E = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/%s/?format=TSV&compressed=false"
Q = ("https://sdmx.oecd.org/public/rest/data/OECD.STI.DEP,DSD_ICT_B@DF_BUSINESSES,1.0/.A.G14_B.PT_ENT."
     "N+M+K+L+J+H+I+G47+F+G46+C+_T.S_GE250+S50T249+S10T49+S_GE10?startPeriod=2012&dimensionAtObservation=AllDimensions")
FILES = {
    "isoc_eb_ai.tsv": E % "isoc_eb_ai", "isoc_eb_ain2.tsv": E % "isoc_eb_ain2", "isoc_r_eb_ain2.tsv": E % "isoc_r_eb_ain2",
    "refpop_ENT_2009-2025.xlsx": "https://circabc.europa.eu/d/d/workspace/SpacesStore/30b07a98-c721-4bd5-ad4b-8c37ccaef8e0/refpop.xlsx",
    "oecd_archived_2025-07-16.xml": "https://web.archive.org/web/20250716084317id_/" + Q,
    "oecd_today.csv": Q + "&format=csvfile",
    # Eurostat's country shares of 2024 as saved on 7 May 2025, the day the authors read the table (used by 06_second_check.py only)
    "eurostat_2025-05-07.json": "https://web.archive.org/web/20250507082518id_/https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
        "isoc_eb_ai?format=JSON&lang=EN&unit=PC_ENT&indic_is=E_AI_TANY&size_emp=GE10&nace_R2=C10-S951_X_K" + "".join("&geo=" + g for g in
        "EU27_2020 AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK NO CH IS LI".split()) + "&time=2024",
}
known = {}
if os.path.exists(os.path.join(INP, "SOURCES.tsv")):
    known = {r["file"]: r["sha256"] for r in csv.DictReader(open(os.path.join(INP, "SOURCES.tsv")), delimiter="\t")}
os.makedirs(INP, exist_ok=True)
for name, url in FILES.items():
    p = os.path.join(INP, name)
    if not os.path.exists(p) or "--again" in sys.argv:
        req = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
        with urllib.request.urlopen(req, timeout=180) as r, open(p, "wb") as f: f.write(r.read())
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    print(name, os.path.getsize(p), h, "same file as in SOURCES.tsv" if h == known.get(name) else "DIFFERS from SOURCES.tsv: the table was revised")

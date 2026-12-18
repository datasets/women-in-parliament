"""Build women's share of seats in national parliaments (World Bank WDI SG.GEN.PARL.ZS, from IPU).

Queries the World Bank API (no key) and writes:
  data/countries.csv  one row per country and year
  data/regions.csv    the world, regions and income groups, one row per group and year

Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://api.worldbank.org/v2/"


def get(path, tries=4):
    for i in range(1, tries + 1):
        try:
            req = urllib.request.Request(API + path, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read())
        except Exception:
            if i == tries:
                raise
            time.sleep(30 * i)


def main():
    meta, data = get("country/all/indicator/SG.GEN.PARL.ZS?format=json&per_page=20000")
    countries = get("country?format=json&per_page=400")[1]
    info = {c["id"]: c for c in countries}
    agg = {c["id"] for c in countries if c["region"]["value"] == "Aggregates"}
    iso2 = {c["iso2Code"]: c["id"] for c in countries}
    rows_c, rows_r = [], []
    for x in data:
        # Income-group aggregates come with an empty ISO3 code; map their 2-letter id.
        code, v = x["countryiso3code"] or iso2.get(x["country"]["id"], ""), x["value"]
        if v is None or not code or code not in info:
            continue
        rec = [x["country"]["value"], code, int(x["date"]), f"{v:.2f}"]
        if code in agg:
            rows_r.append(rec)
        else:
            c = info[code]
            rows_c.append(rec + [c["region"]["value"].strip(), c["incomeLevel"]["value"].strip()])
    if len(rows_c) < 5000 or not any(r[1] == "WLD" for r in rows_r):
        sys.exit(f"unexpected response: {len(rows_c)} country rows")
    rows_c.sort(key=lambda r: (r[0], r[2]))
    rows_r.sort(key=lambda r: (r[1] != "WLD", r[0], r[2]))
    with open(ROOT / "data" / "countries.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "iso3", "year", "women_seats_pct", "region", "income_group"])
        w.writerows(rows_c)
    with open(ROOT / "data" / "regions.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["group", "code", "year", "women_seats_pct"])
        w.writerows(rows_r)
    print(f"{len(rows_c)} country rows, {len(rows_r)} group rows, {min(r[2] for r in rows_c)}-{max(r[2] for r in rows_c)}; WDI updated {meta.get('lastupdated')}")


if __name__ == "__main__":
    main()

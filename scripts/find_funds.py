"""List Direct-Growth scheme codes for a shortlist of fund names (mfapi.in search).
Run from the project folder:  python scripts/find_funds.py"""
import time

import requests

QUERIES = [
    "UTI Nifty 50 Index Fund Direct",
    "Parag Parikh Flexi Cap Direct",
    "HDFC Flexi Cap Direct",
    "ICICI Prudential Large Cap Direct",
    "HDFC Mid Cap Direct",
    "Nippon India Small Cap Direct",
    "Mirae Asset ELSS Tax Saver Direct",
    "UTI Value Fund Direct",
    "ICICI Prudential Balanced Advantage Direct",
    "SBI Contra Fund Direct",
]

for q in QUERIES:
    r = requests.get("https://api.mfapi.in/mf/search", params={"q": q}, timeout=30)
    r.raise_for_status()
    hits = [h for h in r.json()
            if "direct" in h["schemeName"].lower()
            and "growth" in h["schemeName"].lower()
            and "idcw" not in h["schemeName"].lower()
            and "dividend" not in h["schemeName"].lower()]
    print(f"\n== {q}  ({len(hits)} matches)")
    for h in hits[:5]:
        print(f"  {h['schemeCode']}  {h['schemeName']}")
    time.sleep(0.5)
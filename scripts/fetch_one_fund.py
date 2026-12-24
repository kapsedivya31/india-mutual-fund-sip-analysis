"""Fetch ONE fund's NAV history from mfapi.in and show its structure (first look, before building anything).
Run from the project folder:  python scripts/fetch_one_fund.py"""
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

CODE = 100822          # example scheme code from the mfapi documentation; we pick our real funds later

r = requests.get(f"https://api.mfapi.in/mf/{CODE}", timeout=30)
r.raise_for_status()
j = r.json()
print("top-level keys:", list(j.keys()))
print("meta:", j.get("meta"))

nav = pd.DataFrame(j["data"])
print("columns:", list(nav.columns))
nav["date"] = pd.to_datetime(nav["date"], format="%d-%m-%Y")
nav["nav"] = pd.to_numeric(nav["nav"])
nav = nav.sort_values("date").reset_index(drop=True)

print(nav.head(3).to_string(index=False))
print(nav.tail(3).to_string(index=False))
print(f"rows {len(nav)} | first {nav.date.min().date()} | last {nav.date.max().date()}")
print("duplicate dates:", int(nav.date.duplicated().sum()), "| missing NAV:", int(nav.nav.isna().sum()))
nav.to_csv(RAW / f"nav_{CODE}.csv", index=False)
print("saved", RAW / f"nav_{CODE}.csv")
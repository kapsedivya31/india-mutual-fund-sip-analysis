"""Download NAV history for our 10 Direct-Growth funds from mfapi.in and print a data-quality summary.
Run from the project folder:  python scripts/fetch_funds.py"""
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

FUNDS = {                      # scheme code: short label (category)
    120716: "UTI Nifty 50 Index (Index)",
    122639: "Parag Parikh Flexi Cap (Flexi Cap)",
    118955: "HDFC Flexi Cap (Flexi Cap)",
    120586: "ICICI Pru Large Cap (Large Cap)",
    118989: "HDFC Mid Cap (Mid Cap)",
    118778: "Nippon India Small Cap (Small Cap)",
    135781: "Mirae Asset ELSS Tax Saver (ELSS)",
    120751: "UTI Value (Value)",
    120377: "ICICI Pru Balanced Advantage (Hybrid)",
    119835: "SBI Contra (Contra)",
}
NEED_FROM = pd.Timestamp("2016-12-01")   # a 10-year SIP window needs history from here
rows = []
for code, label in FUNDS.items():
    r = requests.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
    r.raise_for_status()
    j = r.json()
    nav = pd.DataFrame(j["data"])
    nav["date"] = pd.to_datetime(nav["date"], format="%d-%m-%Y")
    nav["nav"] = pd.to_numeric(nav["nav"])
    nav = nav.sort_values("date").reset_index(drop=True)
    nav.to_csv(RAW / f"nav_{code}.csv", index=False)
    gap = nav.date.diff().dt.days.max()
    rows.append({"code": code, "label": label, "scheme_name": j["meta"]["scheme_name"][:45],
                 "first": nav.date.min().date(), "last": nav.date.max().date(), "rows": len(nav),
                 "dup_dates": int(nav.date.duplicated().sum()), "missing": int(nav.nav.isna().sum()),
                 "max_gap_days": int(gap), "covers_10y": bool(nav.date.min() <= NEED_FROM)})
    time.sleep(0.5)

summary = pd.DataFrame(rows)
print(summary.to_string(index=False))
summary.to_csv(RAW / "fund_summary.csv", index=False)
print("\nfunds without 10 years of history:", summary.loc[~summary.covers_10y, "code"].tolist())
"""Write tidy tables for Power BI into powerbi/data/.
Run after q1_q2_sip_trend.py and q3_sip_returns.py:   python scripts/export_powerbi.py"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW, MAN, RES = ROOT / "data" / "raw", ROOT / "data" / "manual", ROOT / "results"
OUT = ROOT / "powerbi" / "data"
OUT.mkdir(parents=True, exist_ok=True)

# --- monthly SIP contribution, with the Nifty return of the same month and of the month before
sip = pd.read_csv(RES / "q1_monthly_sip.csv", parse_dates=["month_start"]).rename(columns={"month_start": "month_date"})
nav = pd.read_csv(RAW / "nav_100822.csv", parse_dates=["date"]).set_index("date")["nav"]
me = nav.resample("ME").last()
me.index = me.index.to_period("M").to_timestamp()
nifty = (me.pct_change() * 100).rename("nifty_ret_pct")
sip = sip.merge(nifty, left_on="month_date", right_index=True, how="left")
sip["nifty_ret_pct_prev_month"] = sip.nifty_ret_pct.shift(1)       # the lag-1 link tested in Q2
num = sip.select_dtypes("number").columns
sip[num] = sip[num].round(3)
sip.to_csv(OUT / "fact_sip_monthly.csv", index=False)

# --- accounts, new and stopped SIPs (monthly rows) and full-year rows, with the stoppage ratio
det = pd.read_csv(MAN / "amfi_sip_table.csv")
det["stoppage_pct"] = (det.discontinued_or_completed_lakh / det.new_sips_lakh * 100).round(1)
det[det.period_type == "month"].rename(columns={"month_start": "month_date"}).to_csv(OUT / "fact_sip_detail_monthly.csv", index=False)
det[det.period_type == "fy"].to_csv(OUT / "fact_sip_detail_fy.csv", index=False)

# --- funds
summ = pd.read_csv(RAW / "fund_summary.csv")
dim = summ[["code", "label"]].copy()
dim["fund"] = dim.label.str.replace(r" \(.*\)", "", regex=True)
dim["category"] = dim.label.str.extract(r"\((.*)\)")[0]
dim[["code", "fund", "category"]].to_csv(OUT / "dim_fund.csv", index=False)

rows = []                                                        # month-end NAV of each fund
for code in dim.code:
    n = pd.read_csv(RAW / f"nav_{code}.csv", parse_dates=["date"]).set_index("date")["nav"].resample("ME").last()
    n.index = n.index.to_period("M").to_timestamp()
    rows.append(n.rename("nav").reset_index().rename(columns={"date": "month_date"}).assign(code=code))
pd.concat(rows).to_csv(OUT / "fact_nav_month_end.csv", index=False)

# --- results
for name in ["q3_sip_returns", "q3_sip_paths", "q2_lag_correlation", "q1_stoppage"]:
    f = RES / f"{name}.csv"
    if f.exists():
        pd.read_csv(f).to_csv(OUT / f"{name}.csv", index=False)
    else:
        print("missing (run the analysis scripts first):", f.name)

print("Power BI tables written to", OUT)
for f in sorted(OUT.glob("*.csv")):
    print(f"  {f.name:30s} {len(pd.read_csv(f)):>6} rows")
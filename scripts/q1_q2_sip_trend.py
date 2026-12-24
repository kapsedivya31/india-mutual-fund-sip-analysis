"""Q1 and Q2: SIP contribution momentum, and SIP contribution vs the market.
Reads  data/manual/amfi_sip_contribution_monthly.csv, data/manual/amfi_sip_table.csv, data/raw/nav_100822.csv
Writes results/q1_monthly_sip.csv, results/q1_stoppage.csv, results/q2_lag_correlation.csv, results/q1_sip_trend.png
Run from the project folder:  python scripts/q1_q2_sip_trend.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
RES.mkdir(exist_ok=True)

sip = pd.read_csv(ROOT / "data/manual/amfi_sip_contribution_monthly.csv", parse_dates=["month_start"])
sip = sip.set_index("month_start")["sip_contribution_cr"].sort_index()
nav = pd.read_csv(ROOT / "data/raw/nav_100822.csv", parse_dates=["date"]).set_index("date")["nav"]

# ---------- Q1: momentum ----------
df = pd.DataFrame({"sip_cr": sip})
df["mom_pct"] = df.sip_cr.pct_change() * 100
df["yoy_pct"] = df.sip_cr.pct_change(12) * 100
df.round(2).to_csv(RES / "q1_monthly_sip.csv")

print("== Q1 ==")
print(f"peak month {df.sip_cr.idxmax():%b %Y} = {df.sip_cr.max():,.0f} cr | latest {df.index[-1]:%b %Y} = {df.sip_cr.iloc[-1]:,.0f} cr")
print("YoY growth, last 12 months (%):")
print(df.yoy_pct.tail(12).round(1).to_string())
ytd26 = df.loc["2026-04":"2026-11", "sip_cr"].sum()
ytd25 = df.loc["2025-04":"2025-11", "sip_cr"].sum()
print(f"Apr-Nov 2026 {ytd26:,.0f} vs Apr-Nov 2025 {ytd25:,.0f}: {100 * (ytd26 / ytd25 - 1):+.1f}%  (same 8 months, so comparable)")

det = pd.read_csv(ROOT / "data/manual/amfi_sip_table.csv")
det["stoppage_pct"] = (det.discontinued_or_completed_lakh / det.new_sips_lakh * 100).round(1)
det[["period", "period_type", "new_sips_lakh", "discontinued_or_completed_lakh",
     "contributing_sip_accounts_lakh", "stoppage_pct"]].to_csv(RES / "q1_stoppage.csv", index=False)
print("\nstoppage ratio (discontinued / new, %):")
print(det[["period", "period_type", "stoppage_pct"]].to_string(index=False))
print("NOTE: FY2024-25 includes the April 2025 legacy clean-up, so it is not comparable with other years.")

# ---------- Q2: market vs SIP growth ----------
me = nav.resample("ME").last()
me.index = me.index.to_period("M").to_timestamp()
df["nifty_ret_pct"] = (me.pct_change() * 100).reindex(df.index)

rows = []
for lag in range(4):
    d = pd.DataFrame({"x": df.nifty_ret_pct.shift(lag), "y": df.mom_pct}).dropna()
    rho, p = stats.spearmanr(d.x, d.y)
    rows.append({"lag_months": lag, "n": len(d), "spearman_rho": round(rho, 3), "p_raw": p})
q2 = pd.DataFrame(rows)
order = q2.p_raw.sort_values().index           # Holm correction over the 4 lags tested
prev = 0.0
for rank, i in enumerate(order):
    prev = max(prev, min(1.0, (len(q2) - rank) * q2.p_raw[i]))
    q2.loc[i, "p_holm"] = prev
q2.round(4).to_csv(RES / "q2_lag_correlation.csv", index=False)
print("\n== Q2: Nifty monthly return (lagged) vs SIP contribution month-on-month growth ==")
print(q2.round(3).to_string(index=False))

bad = df[df.nifty_ret_pct < -5]
nxt = df.mom_pct.shift(-1)[bad.index]
print(f"\nmonths with Nifty below -5%: {len(bad)}; SIP contribution rose the next month in {int((nxt > 0).sum())} of them")
print(pd.DataFrame({"nifty_pct": bad.nifty_ret_pct.round(1), "sip_mom_same_month": bad.mom_pct.round(1),
                    "sip_mom_next_month": nxt.round(1)}).to_string())

# ---------- chart ----------
fig, ax = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
ax[0].plot(df.index, df.sip_cr / 1000, color="#2a6f97", lw=2)
ax[0].set_ylabel("SIP contribution (₹ '000 crore)")
ax[0].set_title("Monthly SIP contribution, Apr 2016 to Nov 2026 (AMFI)", loc="left")
ax[1].plot(df.index, df.yoy_pct, color="#2a6f97", lw=2)
ax[1].axhline(0, color="#888", lw=0.8)
ax[1].set_ylabel("Year-on-year growth (%)")
ax[1].set_title("Growth versus the same month a year earlier", loc="left")
for a in ax:
    a.spines[["top", "right"]].set_visible(False)
    a.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(RES / "q1_sip_trend.png", dpi=150)
print("\nsaved results/q1_sip_trend.png")
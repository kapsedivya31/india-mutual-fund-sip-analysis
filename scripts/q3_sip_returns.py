"""Q3: what would a Rs 10,000 monthly SIP have delivered, and how bumpy was it?
Rule: invest on the first trading day on or after the 5th of each month, Dec 2016 to Nov 2026 (120 instalments),
valued at the last NAV in each file. Money-weighted return = XIRR.
Reads  data/raw/fund_summary.csv and data/raw/nav_<code>.csv
Writes results/q3_sip_returns.csv, results/q3_sip_paths.csv (value of each SIP over time), results/q3_sip_returns.png
Run from the project folder:  python scripts/q3_sip_returns.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent.parent
RAW, RES = ROOT / "data" / "raw", ROOT / "results"
RES.mkdir(exist_ok=True)
AMOUNT, SIP_DAY = 10_000, 5
FIRST, LAST = pd.Timestamp("2016-12-01"), pd.Timestamp("2026-11-01")


def xirr(cashflows):
    """cashflows: list of (date, amount). Annual rate that makes the net present value zero."""
    t0 = cashflows[0][0]
    f = lambda r: sum(a / (1 + r) ** ((d - t0).days / 365.0) for d, a in cashflows)
    return brentq(f, -0.95, 10.0)


def sip_run(nav):
    """nav: Series indexed by date. Returns (instalment dates, invested, value, xirr, months underwater, drawdown, path)."""
    months = pd.date_range(FIRST, LAST, freq="MS")
    targets = [m + pd.Timedelta(days=SIP_DAY - 1) for m in months]
    idx = nav.index.searchsorted(targets)               # first NAV date on or after the 5th
    dates, prices = nav.index[idx], nav.values[idx]
    units = np.cumsum(AMOUNT / prices)
    invested = AMOUNT * np.arange(1, len(dates) + 1)
    value_then = units * prices                          # portfolio value on each instalment date
    end_value = units[-1] * nav.iloc[-1]
    cfs = [(d, -AMOUNT) for d in dates] + [(nav.index[-1], end_value)]
    window = nav.loc[dates[0]:]
    dd = (window / window.cummax() - 1).min()
    path = pd.DataFrame({"date": list(dates) + [nav.index[-1]],
                         "invested_rs": list(invested) + [invested[-1]],
                         "value_rs": list(value_then) + [end_value]})    # last row = valued at the latest NAV
    return dates, invested[-1], end_value, xirr(cfs), int((value_then < invested).sum()), dd, path


# ---- self-test of the maths before using it on real funds ----
flat = pd.Series(100.0, index=pd.date_range("2016-11-01", "2026-12-31", freq="D"))
_, inv, val, r, under, dd, _ = sip_run(flat)
assert abs(val - inv) < 1e-6 and abs(r) < 1e-6 and dd == 0, "flat NAV must give 0% return"
growth = pd.Series(100 * 1.12 ** ((flat.index - flat.index[0]).days / 365.0), index=flat.index)
_, _, _, r, _, _, _ = sip_run(growth)
assert abs(r - 0.12) < 0.002, "a NAV compounding at 12% a year must give about 12% XIRR"
print("self-tests passed (flat NAV -> 0%, steady 12% NAV -> 12%)\n")

summary = pd.read_csv(RAW / "fund_summary.csv")
out, paths = [], []
for _, f in summary.iterrows():
    nav = pd.read_csv(RAW / f"nav_{f.code}.csv", parse_dates=["date"]).set_index("date")["nav"].sort_index()
    dates, inv, val, r, under, dd, path = sip_run(nav)
    paths.append(path.assign(code=f.code, fund=f.label))
    out.append({"code": f.code, "fund": f.label, "invested_rs": round(inv), "value_rs": round(val),
                "gain_x": round(val / inv, 2), "xirr_pct": round(r * 100, 1),
                "max_drawdown_pct": round(dd * 100, 1), "months_underwater_of_120": under,
                "valued_on": nav.index[-1].date()})
res = pd.DataFrame(out).sort_values("xirr_pct", ascending=False).reset_index(drop=True)
res.to_csv(RES / "q3_sip_returns.csv", index=False)
allpaths = pd.concat(paths)
allpaths[["invested_rs", "value_rs"]] = allpaths[["invested_rs", "value_rs"]].round(2)
allpaths.to_csv(RES / "q3_sip_paths.csv", index=False)
print(res.drop(columns="code").to_string())
print("\nNOTE: survivorship bias. These 10 are well-known funds that exist today; funds that were closed or merged are not here.")

fig, ax = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
names = res.fund.str.replace(r" \(.*\)", "", regex=True)
y = np.arange(len(res))[::-1]
ax[0].barh(y, res.xirr_pct, color="#2a6f97")
ax[1].barh(y, res.max_drawdown_pct, color="#9aa5b1")
for a, col in zip(ax, ["xirr_pct", "max_drawdown_pct"]):
    for yi, v in zip(y, res[col]):
        a.text(v + (0.3 if v >= 0 else -0.3), yi, f"{v:.1f}", va="center", ha="left" if v >= 0 else "right", fontsize=9)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_yticks(y); ax[0].set_yticklabels(names)
ax[0].set_title("SIP return, XIRR (% a year)", loc="left")
ax[1].set_title("Worst fall of the fund price (%)", loc="left")
ax[1].set_xlim(res.max_drawdown_pct.min() * 1.2, 0)
fig.suptitle("Rs 10,000 monthly SIP, Dec 2016 to Nov 2026, Direct-Growth plans", x=0.01, ha="left")
fig.tight_layout()
fig.savefig(RES / "q3_sip_returns.png", dpi=150)
print("saved results/q3_sip_returns.png")
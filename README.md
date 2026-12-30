# India SIP Trends and Returns

**Is SIP growth in India slowing, do SIPs fall when the stock market falls, and what did a monthly SIP actually deliver over ten years?**

An analysis of 128 months of AMFI SIP data (Apr 2016 to Nov 2026) and the price histories of 10 Direct-Growth mutual funds, written for a growth or product lead at a SIP investing app whose question is retention. See [`docs/memo.md`](docs/memo.md) for the one-page recommendation.

Each finding is tagged **[measured]** (computed from the data), **[inferred]** (a reasoned explanation I did not test) or **[assumed]** (an input I chose and labelled).

## Key findings

1. **SIP money is near a record, but growth is slowing fast.** Monthly SIP contribution peaked at ₹32,490 crore in Sep 2026 and was ₹31,965 crore in Nov 2026. Year-on-year growth fell from 17.2% (Dec 2025) to 8.6% (Nov 2026), the lowest since Apr 2021. Full years: FY2024-25 +45.2%, FY2025-26 +20.8%. **[measured]**
2. **New SIP registrations are falling.** They went from 66.40 lakh in Aug 2026 to 49.62 lakh in Nov 2026 (-25%). Contributing accounts fell from 1,006.47 lakh (Sep) to 998.92 lakh (Nov). **[measured]**
3. **More SIPs ended than started in Oct and Nov 2026** (ratio 116.7% and 102.5%). This ratio counts SIPs that completed their tenure or had three failed instalments, so it does not show how many investors chose to quit. **[measured]**
4. **No reliable link between market falls and SIP growth in the same month** (Spearman rho -0.11, corrected p = 0.66). One lagged link looked significant (Nifty return one month earlier, rho +0.22, raw p = 0.014) but is not after correcting for four lags tested (p = 0.054). **[measured]**
5. **Market falls seem to slow SIP growth with a delay rather than break it.** After Mar 2020 the monthly contribution slid 15% over eight months (₹8,641 crore to ₹7,302 crore). This is eight data points, so it is not proof. **[inferred]**
6. **A ₹10,000 monthly SIP from Dec 2016 to Nov 2026 earned between 11.7% and 21.1% a year** across the 10 funds, but the ride was rough: the worst price falls were -27% to -49%, and the SIP was worth less than the money put in on up to 19 of 120 instalment dates. Small cap had the highest return and the deepest fall; Parag Parikh Flexi Cap had the smoothest ride for its return. **[measured]**

![Monthly SIP contribution and year-on-year growth](results/q1_sip_trend.png)

![SIP return and worst fall by fund](results/q3_sip_returns.png)

## Power BI report

A four-page report built from the tables in `powerbi/data/`: SIP momentum, stoppage ratio, market link, and fund returns.
Open [`powerbi/india_sip_report.pdf`](powerbi/india_sip_report.pdf) to read it, or `powerbi/india_sip_report.pbix` in the free Power BI Desktop.

![Page 1: SIP momentum](powerbi/screenshots/page1_momentum.png)
![Page 4: fund returns](powerbi/screenshots/page4_funds.png)

## Questions and answers

| # | Question | Answer in one line | Details |
|---|---|---|---|
| Q1 | Is SIP momentum slowing? | Yes. Year-on-year growth is 8.6%, down from over 50% in 2024. | `scripts/q1_q2_sip_trend.py` |
| Q2 | Do SIP contributions hold up when the market falls? | No reliable same-month link; a delayed slowdown is possible but not proven. | `scripts/q1_q2_sip_trend.py` |
| Q3 | What did a monthly SIP deliver, and how bumpy? | 11.7% to 21.1% a year, with falls of 27% to 49% on the way. | `scripts/q3_sip_returns.py` |

The rules written before the analysis, the results, and a log of plan changes are in [`docs/analysis_plan.md`](docs/analysis_plan.md).

## Data

- **AMFI month-wise SIP table** (public): contribution, outstanding and contributing SIP accounts, new SIPs registered, SIPs discontinued or completed, and SIP AUM. Copied by hand from the [AMFI website](https://www.amfiindia.com/mutual-fund) on 24 Dec 2026 into `data/manual/`. The 128 monthly figures add up to AMFI's own published total for all 11 financial years.
- **Fund price histories** (NAV) from the free [mfapi.in](https://www.mfapi.in/) API: 10 Direct-Growth funds (UTI Nifty 50 Index, Parag Parikh Flexi Cap, HDFC Flexi Cap, ICICI Prudential Large Cap, HDFC Mid Cap, Nippon India Small Cap, Mirae Asset ELSS Tax Saver, UTI Value, ICICI Prudential Balanced Advantage, SBI Contra). Downloaded by script into `data/raw/` (not committed).
- **Market proxy:** the UTI Nifty 50 Index Fund (Regular plan, code 100822), used for market direction only.

## Method (the parts that matter)

- **Growth is measured year on year**, each month against the same month a year earlier, so year-end spikes do not fake a trend. A part-year (FY2026-27 has 8 months) is compared with the same months of the year before, never with a full year.
- **Stoppage ratio** = SIPs discontinued or completed / new SIPs registered.
- **Q2 uses month-on-month growth, not the level**, because both SIP money and the market trend upward and two trending lines always look related. The link is measured with Spearman rank correlation (robust to extreme months such as March 2020) at lags 0 to 3 months. Because four lags are tested, p-values are corrected with the Holm method.
- **Q3 return = XIRR**, the yearly rate that fits money added on 120 different dates. **[assumed]** ₹10,000 on the first trading day on or after the 5th of each month, Dec 2016 to Nov 2026, valued at the 23 Dec 2026 price, no tax and no exit load. Worst fall = largest peak-to-trough drop of the fund price in the window.

## How to reproduce

```text
pip install pandas scipy matplotlib requests
```

1. `python scripts/fetch_one_fund.py` downloads the Nifty 50 index fund prices (market proxy).
2. `python scripts/fetch_funds.py` downloads the 10 fund price histories and prints a data-quality table.
3. `python scripts/q1_q2_sip_trend.py` runs Q1 and Q2.
4. `python scripts/q3_sip_returns.py` runs Q3. It first checks its own maths (a flat price must give 0%, a steady 12% price must give 12%).
5. `python scripts/export_powerbi.py`

## Repository layout

```text
data/manual/    the AMFI SIP tables (hand-copied, public, small)
docs/           analysis plan with results, one-page memo
scripts/        price downloads, Q1/Q2 trend and market link, Q3 SIP returns
results/        output tables and charts
powerbi/        tables, report file and PDF for Power BI
```

## Limitations

- **Survivorship bias.** The 10 funds are well-known funds that exist today. Funds that closed or merged are not included, so the fund returns look better than a random pick would.
- **One ten-year window.** Different start or end dates would change the ranking. Past returns do not predict future ones.
- **Monthly stoppage data exists for Apr to Nov 2026 only.** Earlier years are full-year totals, so Q2 rests mainly on SIP contribution growth.
- **April 2025 is a series break** (legacy inactive SIPs were moved into the discontinued count), so FY2024-25 stoppage is not comparable with other years.
- **Data oddities, logged and not used for conclusions:** Dec 2025 and Jan 2026 both show ₹31,002 crore, Jun and Jul 2018 both ₹7,554 crore, Oct and Nov 2018 both ₹7,985 crore (the year totals still tie out); contributing accounts is blank for FY2023-24.
- **Correlation only.** One market proxy and monthly data. Nothing here shows why individual investors stopped.

## About

Divya Kapse. B.Tech in Computer Science, Pandit Deendayal Energy University (GPA 9.02). Six months at Jio Platforms working on speech data pipelines. Looking for Data/Business Analyst roles in fintech in Pune and Hyderabad. My other project: [UPI bank reliability analysis](https://github.com/kapsedivya31/upi-bank-reliability-analysis).

[GitHub](https://github.com/kapsedivya31) · [LinkedIn](https://www.linkedin.com/in/divya-31-kapse/) · divyakapse31@gmail.com
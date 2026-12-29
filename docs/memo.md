# SIP growth is slowing: where a SIP app should act

**To:** growth or product lead at a SIP investing app **From:** Divya Kapse **Data:** AMFI, Apr 2016 to Nov 2026; mfapi.in fund prices

## What to do

1. **Put more effort into getting new SIPs started.** The industry's new SIP registrations fell from 66.40 lakh in Aug 2026 to 49.62 lakh in Nov 2026 (-25%), while SIPs ending were 50.87 lakh in Nov. Year-on-year growth in SIP money is 8.6%, down from over 50% in 2024. A slowdown driven by fewer starts is a signal to focus on first-time SIP investors. **[measured]**
2. **Look at failed instalments as a retention lever.** A SIP counts as stopped after three failed instalments, so some of the "stoppage" is payment failure, not a decision to quit. Retry the debit, warn the investor before it fails, and offer to restart. I did not test how many stops come from failed debits; your own data can show this. **[inferred]**
3. **Do not expect a market fall to empty the base straight away.** In the 8 months when the Nifty fell more than 5%, SIP contribution rose the next month in only 2, but I found no reliable same-month link, and after Mar 2020 the contribution slid slowly (-15% over 8 months) rather than at once. Plan communication for the weeks after a fall, not only the day of it. **[measured / inferred]**

## Evidence

| Measure | Result | Tag |
|---|---|---|
| SIP contribution, Nov 2026 vs peak (Sep 2026) | ₹31,965 crore vs ₹32,490 crore | measured |
| Year-on-year growth, Dec 2025 vs Nov 2026 | 17.2% to 8.6% | measured |
| Full-year growth, FY2024-25 / FY2025-26 | +45.2% / +20.8% | measured |
| New SIPs registered, Aug vs Nov 2026 | 66.40 lakh to 49.62 lakh | measured |
| Stoppage ratio, Oct / Nov 2026 | 116.7% / 102.5% | measured |
| Contributing accounts, Sep vs Nov 2026 | 1,006.47 lakh to 998.92 lakh | measured |
| Same-month link, Nifty return vs SIP growth | rho -0.11, corrected p 0.66 (none) | measured |
| Link one month later | rho +0.22, corrected p 0.054 (a hint, not significant) | measured |
| ₹10,000 monthly SIP, 10 years, 10 Direct-Growth funds | 11.7% to 21.1% a year; worst falls -27% to -49% | measured |

For your messaging: even the best outcomes were rough. The SIP was worth less than the money put in on up to 19 of 120 instalment dates, so investors who start SIPs should be told to expect falls of a third or more.

## What this cannot tell you

- **Who stopped and why.** AMFI publishes industry totals. The stoppage ratio includes SIPs that completed their tenure and SIPs stopped after three failed instalments, so it overstates investors who chose to quit.
- **Cause.** The market link is correlation only, using one market proxy and monthly data.
- **Your app's numbers.** These are industry-wide, not your app's.
- **Fund returns.** The 10 funds are well-known funds alive today (survivorship bias) over one ten-year window, so they flatter the typical result and do not predict the future.
- **Data quality.** April 2025 is a series break, and a few months have repeated values in the source (logged in the analysis plan).

## Next step

Use your own data: retention by the month a SIP was registered (does it drop after the first three instalments?) and the share of stopped SIPs that came from failed debits. That answers what the industry data cannot.
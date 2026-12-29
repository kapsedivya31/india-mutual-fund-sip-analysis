# Project 2: Indian investors and SIPs (plan, written before analysis)

Reader: growth or product lead at a SIP investing app. Business question: retention.

Q1. Is SIP momentum slowing?
    Monthly SIP contribution, Apr 2016 to Nov 2026 (128 months); accounts, new SIPs and
    stoppage ratio for Apr to Nov 2026 plus full-year totals.
Q2. Do SIP contributions hold up when the market falls?
    Monthly change in SIP contribution vs Nifty 50 monthly return, lag 0 to 3 months.
    Supporting evidence: 8 months of monthly stoppage ratio and full-year stoppage ratios.
    Correlation only.
Q3. What would a monthly SIP have delivered, and how bumpy?
    XIRR and maximum drawdown for 10 Direct-Growth funds over a 10-year window.

Data sources:
- SIP table: AMFI website, copied by hand on 24 Dec 2026 into data/manual/ (committed, small, public).
- Fund prices: mfapi.in (NAV history), saved in data/raw/ (not committed).
- Market proxy: UTI Nifty 50 Index Fund, Regular plan (code 100822). Used for market direction only.
- Fund returns (Q3) use Direct-Growth plans only.

Rules:
- AMFI's own files are the source of truth for monthly figures, not news articles.
- Stoppage ratio = SIPs discontinued or completed / new SIPs registered. It is not "% of investors who quit".
- April 2025 is a series break (legacy SIPs moved into the discontinued count). Never compare across it silently.
- Monthly stoppage data exists for Apr to Nov 2026 only. Earlier years are full-year totals, so Q2 cannot rest on stoppage alone.
- A part-year (FY 2026-27 has 8 months) is never compared with a full year. Compare the same months instead.
- The 10 funds are well-known funds that exist today, so results have survivorship bias (stated in the README).
- Tag every finding: measured / inferred / assumed.

Methods:
- Spearman rank correlation, because SIP growth and Nifty returns are skewed (March 2020) and the link need not be a straight line.
- Four lags tested in Q2, so p-values are Holm-corrected. Raw p-values are shown next to the corrected ones.
- SIP growth is month-on-month % change, not the level, because both series trend and levels would give a false link.
- XIRR for the SIP return (money goes in on 120 dates). Max drawdown = worst peak-to-trough fall of the fund price in the window.
- SIP rule (assumed): Rs 10,000 on the first trading day on or after the 5th of each month, Dec 2016 to Nov 2026.

Known data oddities (logged, not hidden):
- Dec 2025 and Jan 2026 both show 31,002 crore; Jun and Jul 2018 both 7,554; Oct and Nov 2018 both 7,985. Year totals tie out, so no conclusions rest on these months.
- Contributing accounts is blank for FY 2023-24.
- The "Apr 26-Nov 26" cumulative row shows 1,079.46 lakh outstanding accounts, not the same as Nov-26 (1,079.21). Not used as a month.

Changes from the first plan (written down so nothing is hidden):
- 24 Dec 2026, before Q2 was run: Q2 was first "does the stoppage ratio rise after market falls". Monthly stoppage exists for only
  8 months, so Q2 now uses monthly SIP contribution growth (about 10 years) and keeps stoppage as supporting evidence.
- 29 Dec 2026: the plan listed "net flows by category from AMFI Monthly Excel files" as supporting evidence for Q2. It was not used in v1.
  The Nov 2026 AMFI Excel was downloaded as a reference only. It can be added later if time allows.


## Q1 result
- Measured: SIP contribution peaked at 32,490 crore (Sep 2026); Nov 2026 was 31,965 crore.
- Measured: year-on-year growth fell from 17.2% (Dec 2025) to 8.6% (Nov 2026), the lowest since Apr 2021.
  Apr-Nov 2026 is +12.9% on the same eight months of 2025. Full years: FY25 +45.2%, FY26 +20.8%.
- Measured: stoppage ratio was above 100% in Apr, Oct and Nov 2026 (Oct 116.7%). It counts completed SIPs
  and failed instalments, so it does not show how many investors chose to quit.
- Trap avoided: FY 2026-27 is only 8 months, so it was compared with the same 8 months of 2025, not a full year.

## Q2 result
- Measured: no same-month link between Nifty return and SIP growth (rho -0.11, Holm p 0.66).
- Measured: Nifty return one month earlier vs SIP growth, rho +0.22, raw p 0.014, Holm p 0.054 (4 lags tested).
  Not significant after correction. Treated as a hint only.
- Measured: after the 8 months with a Nifty fall over 5%, SIP contribution rose in the next month in only 2.
- Inferred: market falls seem to slow SIP growth with a delay rather than break it. After Mar 2020 the
  contribution slid 15% over 8 months (8,641 to 7,302 crore). Eight data points, so this is not proof.
- Limit: correlation only, one market proxy, monthly data.

## Q3 result
Method (assumed): Rs 10,000 on the first trading day on or after the 5th, Dec 2016 to Nov 2026 (120 instalments,
Rs 12 lakh invested), valued at the 23 Dec 2026 NAV. Direct-Growth plans. No tax, no exit load.
- Measured: SIP XIRR ranged from 21.1% (Nippon India Small Cap) to 11.7% (UTI Nifty 50 Index).
  Mid cap 19.1%, HDFC Flexi Cap 18.1%, Parag Parikh Flexi Cap 17.3%, SBI Contra 17.1%, ELSS 15.9%,
  UTI Value 14.3%, ICICI Large Cap 14.0%, Balanced Advantage 11.9%.
- Measured: worst price fall ranged from -27.0% (Balanced Advantage) to -48.6% (Small Cap).
  Months underwater: from 1 (Parag Parikh) to 19 (SBI Contra), out of 120.
- Inferred: the deepest falls are mostly the March 2020 crash (not checked fund by fund).
- Limit: survivorship bias (10 well-known funds alive today), a single 10-year window, past returns do not predict future ones.
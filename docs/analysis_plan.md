# Project 2: Indian investors and SIPs (plan, written before analysis)

Reader: growth or product lead at a SIP investing app. Business question: retention.

Q1. Is SIP momentum slowing?
    Monthly SIP contribution, Apr 2016 to Nov 2026 (128 months); accounts, new SIPs and
    stoppage ratio for Apr to Nov 2026 plus full-year totals.
Q2. Do SIP contributions hold up when the market falls?
    Monthly change in SIP contribution vs Nifty 50 monthly return, lag 0 to 3 months.
    Supporting evidence: 8 months of monthly stoppage ratio, full-year stoppage ratios,
    and net flows by category from AMFI Monthly Excel files. Correlation only.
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
- The 10 funds are well-known funds that exist today, so results have survivorship bias (stated in the README).
- Tag every finding: measured / inferred / assumed.

Known data oddities (logged, not hidden):
- Dec 2025 and Jan 2026 both show 31,002 crore; Jun and Jul 2018 both 7,554; Oct and Nov 2018 both 7,985. Year totals tie out, so no conclusions rest on these months.
- Contributing accounts is blank for FY 2023-24.
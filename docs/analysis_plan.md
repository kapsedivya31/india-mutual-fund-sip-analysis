# Project 2: Indian investors and SIPs (plan, written before analysis)

Reader: growth or product lead at a SIP investing app. Business question: retention.

Q1. Is SIP momentum slowing? (monthly contributions, accounts, new registrations, stoppage ratio)
Q2. Do investors stop SIPs after market falls? (stoppage ratio vs market return, lag 0-3 months; correlation only)
Q3. What would a monthly SIP have delivered, and how bumpy? (XIRR and max drawdown, ~10 direct-growth funds)

Rules:
- Source of truth for monthly figures = AMFI's own monthly files, not news articles.
- Stoppage ratio = SIPs discontinued or matured / new SIPs registered. It is not "% of investors who quit".
- Treat April 2025 as a series break (SIP folio clean-up). Never compare across it without saying so.
- Use direct-growth plans only. Funds that exist today only, so results have survivorship bias (stated).
- Market proxy = a Nifty 50 index fund's NAV.
- Tag every finding: measured / inferred / assumed.
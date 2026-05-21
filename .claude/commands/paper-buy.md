---
description: Record a paper-portfolio buy after Decision Journal Coach gating
argument-hint: <TICKER> <SHARES>   e.g. /paper-buy COST 10
---

You will record a paper-portfolio BUY of **$2 shares of $1** — but ONLY after the Decision Journal Coach is satisfied.

1. Invoke the **decision-journal-coach** agent (subagent_type=decision-journal-coach) with:

> "The student wants to paper-buy $2 shares of $1. Open `journal/$(date +%Y-%m-%d)-$1-buy.md`. Walk them through all 9 required fields. Refuse to allow the trade until every field is filled with substance (not boilerplate). If the bear case probability (P_bear) is greater than 30% AND `research/$1/04-bull-bear-base.md` has NOT been reviewed, halt and demand the bear case be re-reviewed."

2. **Only after** the journal entry is complete and the Coach explicitly approves, run:
   ```bash
   python scripts/portfolio.py buy $1 $2
   ```
   This script:
   - Pulls the current price via yfinance
   - Deducts cash + adds the position
   - Appends to `portfolio/transactions.csv`
   - Updates `portfolio/positions.json` and `portfolio/cash.json`
   - Echoes the new NAV and position size as % of NAV

3. Append a 1-line confirmation entry to the journal file with the actual fill price and timestamp.

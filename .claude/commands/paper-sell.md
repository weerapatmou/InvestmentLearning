---
description: Record a paper-portfolio sell after Decision Journal Coach gating
argument-hint: <TICKER> <SHARES>   e.g. /paper-sell COST 5
---

You will record a paper-portfolio SELL of **$2 shares of $1** — but ONLY after the Decision Journal Coach is satisfied.

1. Invoke the **decision-journal-coach** agent (subagent_type=decision-journal-coach) with:

> "The student wants to paper-sell $2 shares of $1. Open `journal/$(date +%Y-%m-%d)-$1-sell.md`. Required sell-specific fields:
> 1. Sell reason — categorize as one of: (a) thesis broke, (b) hit price target / margin of safety gone, (c) found a better idea (state which), (d) sizing reduction (still own remainder), (e) tax/cash need, (f) emotional / I cannot defend any other reason.
> 2. Specific thesis-break trigger that fired (cite from the original buy journal entry).
> 3. What did I get RIGHT and what did I get WRONG in the original thesis? (process post-mortem)
> 4. Lessons captured.
> Refuse the trade if reason is (f) without explicit acknowledgment."

2. After the journal entry is approved, run:
   ```bash
   python scripts/portfolio.py sell $1 $2
   ```

3. Update the original buy journal entry with a back-reference to this sell entry so the round trip is traceable.

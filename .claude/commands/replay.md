---
description: Historical case-study replay with information-leakage protection
argument-hint: <TICKER> <YEAR>   e.g. /replay COST 2010
---

You will set up a historical case study: invest in **$1** as if it were **$2**.

1. Create `case-studies/$1-$2/` if missing. Place these files:
   - `briefing.md` — the setup
   - `decision.md` — student writes their decision here (initially empty)
   - `post-mortem.md` — revealed after decision is committed

2. Invoke the **historian** agent (subagent_type=historian):
> "Set up a case-study replay for $1 as if today were Q4 $2. Write to `case-studies/$1-$2/briefing.md`:
> - The closing stock price on the case-study date (or quarter-end)
> - Market cap, P/E, EV/EBITDA at that date
> - The most recently filed 10-K and last 4 10-Qs (links to EDGAR)
> - Macro context: Fed funds rate, S&P 500 level, GDP growth, prevailing sentiment
> - Brief the student: 'It is Q4 $2. Here is what you know. What do you do?'
>
> CRITICAL: Do not reveal any post-$2 information. If the student asks 'what happened?', refuse until `case-studies/$1-$2/decision.md` is committed with a full thesis."

3. After student commits decision, invoke the historian again:
> "Reveal the actual outcomes year-by-year for $1 from $2 to present. Then conduct a post-mortem: what did the student get right, what did they miss, what was knowable at the time vs hindsight. Write to `case-studies/$1-$2/post-mortem.md`."

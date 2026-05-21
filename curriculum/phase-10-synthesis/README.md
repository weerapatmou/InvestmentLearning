# Phase 10 — Synthesis & Live Practice (Capstone)

**Duration:** Weeks 27+, ongoing
**Prerequisite:** Phases 0–9 passed.

This is where the program stops being a course and becomes a practice. You will continue to use this repo for years.

## What changes from Phase 9 to Phase 10

In Phase 9 and earlier, you were learning concepts and applying them to assigned exercises. In Phase 10, you operate the full process end-to-end, on your own choice of names, with no training wheels. The agents are now your colleagues, not your teachers.

## Standard ongoing workflow

### Idea sourcing pipeline
- **Screens** — `python scripts/screener.py` over a growing universe (start S&P 500, expand to Russell 1000, then global where you have edge)
- **13F follows** — pick 5–8 fund managers you respect; track their new buys and adds via Whalewisdom or 13F filings
- **Industry expert podcasts** — *Acquired*, *Capital Allocators*, *Invest Like the Best*, *MOI Global*
- **Your own observations** (Lynch's "invest in what you see")
- **Spin-off list** — Stock Spinoffs newsletter / quarterly screens
- **52-week lows** — for cyclically dislocated quality names
- **Earnings-day overreactions** — when a quality name gaps down 15%+ on a Q miss

### Per-name research workflow
For every candidate, run `/build-thesis <ticker>` — this triggers the full Analyst → Filing Reader → Red Flag Detector → Moat Classifier → Valuation Engineer → Bull → Bear → Devil's Advocate → Mentor pipeline. Output lives in `research/<ticker>/`.

### Watchlist hygiene
Maintain `portfolio/watchlist.md` as the staging area for "researched, ready when price is right" names. Each entry includes:
- Thesis status (intact / watch / abandoned)
- Target buy price (your margin-of-safety price)
- Last reviewed date
- Trigger for re-review

### Monthly review cadence
`/portfolio-review` once a month. Marks to market, thesis-status check, attribution, IPS compliance.

### Quarterly review
Earnings cycle (4 weeks of earnings per quarter). For each position, read the 10-Q + earnings call within 7 days of release. Update `research/<ticker>/06-monitoring.md`.

### Annual review
Around the anniversary of starting the program (May each year):
- IPS revision (does it still match how you actually invest?)
- Factor exposure analysis
- Behavioral audit (review decision journals from the year)
- Performance attribution
- Lessons captured

## Capstone deliverable

One complete investment thesis (~15–25 pages of structured markdown across `research/<ticker>/`) that:

1. Could be handed to a sharp investor friend and read in 30 minutes
2. Survives a hostile review by the Bear + Devil's Advocate + Mentor in sequence
3. Includes a written, signed (committed) decision: "I would buy this with real money at $X, in size Y% of portfolio, with thesis-break triggers Z"

The Mentor must grade ≥90 (not 80) for the capstone to pass. This is the highest bar in the program.

Once the capstone passes, you have completed the formal program. You then own the practice for the rest of your investing life.

## What ongoing development looks like after capstone

- Annual re-read of Berkshire letter, *Margin of Safety* (Klarman), Marks memos
- Each year, write a 1-page reflection on what changed in your investing approach
- Each year, retire 1–2 names that no longer fit your IPS and add 1–2 that do
- Continue logging every decision in `journal/`
- Each quarter, monthly review + earnings updates

The portfolio you build with this discipline over a decade is the goal. Process, not outcome.

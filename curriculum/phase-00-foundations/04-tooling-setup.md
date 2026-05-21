# Chapter 0.4 — Tooling Setup

> *"Compound interest is the eighth wonder of the world. He who understands it, earns it; he who doesn't, pays it."* — attributed to Einstein (probably misattributed; Munger uses it anyway)

The goal of this chapter is to make your learning OS *real* — running, callable, and used at least once before you move on to Phase 1.

## 1. Python environment

You need Python 3.10+. Check with:
```bash
python --version
```

If you don't have it, install via:
- **Windows:** `winget install Python.Python.3.12`
- Or download from python.org

Create a virtualenv and install deps:
```bash
cd "c:/Users/weerapat.moungsouy/OneDrive - Accenture/AI Project/Investment Learning"
python -m venv .venv
.venv\Scripts\Activate.ps1            # Windows PowerShell
# Or: source .venv/bin/activate       # Bash
pip install -r scripts/requirements.txt
```

If `yfinance` fails to install on Windows due to a build tools issue, install Visual Studio Build Tools first (Microsoft's free toolset).

## 2. Verify the scripts work

Test the price fetcher:
```bash
python scripts/prices.py quote AAPL MSFT GOOG
```
Expected: three lines with current prices.

Test the portfolio module:
```bash
python scripts/portfolio.py status
```
Expected: NAV $100,000, cash $100,000 (100%), no positions.

Test EDGAR (set your email in the user agent first, but the default should work):
```bash
python scripts/edgar.py search AAPL
```
Expected: prints Apple's CIK, recent 15 filings.

## 3. Test the DCF script

Create a sample DCF input to confirm the math works. Save this as `scripts/sample_dcf.yaml`:

```yaml
ticker: SAMPLE
as_of_date: 2026-05-21
currency: USD
fcf_starting_m: 10000
shares_diluted_m: 1000
net_debt_m: 0
forecast_years: 10
fcf_growth_pct: 5
terminal_growth_pct: 2.5
wacc_pct: 9.0
sensitivity:
  wacc_pct: [7, 8, 9, 10, 11]
  terminal_growth_pct: [1.5, 2, 2.5, 3, 3.5]
```

Run:
```bash
python scripts/dcf.py scripts/sample_dcf.yaml
```

Expected: a value per share, an EV breakdown, and a sensitivity table.

## 4. First journal entry

Use `/journal day-1-setup` or manually create `journal/2026-05-21-setup.md`:

```markdown
# 2026-05-21 — Phase 0 Setup

## What I worked on / read today
- Set up the Python env
- Ran prices, portfolio, EDGAR, DCF scripts — all working
- Read Chapters 0.1–0.3

## What I learned
- (your top 3 takeaways)

## What I'm still confused about
- (be honest)

## Decision made (if any)
- (none yet)

## Emotional / behavioral observations
- (your honest state)

## Next session intent
- Phase 0 Chapter 4 + take the Phase 0 exam
```

## 5. Verify Claude Code can see the agents

In Claude Code, type `/start-chapter 0 4` (this chapter). The Professor agent should be invoked automatically by the slash command and begin Socratic teaching.

If something doesn't work, ask in chat — that itself is part of the learning.

## 6. Set up a watchlist (optional, recommended)

Open `portfolio/watchlist.md` and add 5–10 companies you're curious about (consumer staples, tech, healthcare — whatever genuinely interests you). You will research these throughout the program. **Don't pre-decide what's "good"** — pick on curiosity, not on prior reputation.

Save it as a `.txt` for the screener too — `portfolio/watchlist.txt`:
```
AAPL
MSFT
COST
V
GOOG
BRK-B
TSM
LLY
```

You can then run:
```bash
python scripts/screener.py portfolio/watchlist.txt --min-roe 0.15 --max-pe 35
```
in later phases to slice down to candidates worth deep-diving.

## 7. Sanity-check the agent system

Pick any agent file in `.claude/agents/` and read it. Ask yourself: do I understand what this agent should and shouldn't do? If something feels off (an agent's anti-patterns missing something important to you, or its model assignment too cheap/expensive), edit the file — they're yours.

---

## Exercises

1. Successfully run all four CLI scripts (`prices.py`, `portfolio.py`, `edgar.py`, `dcf.py`) and paste one line of output for each into your journal entry.
2. Commit at least 5 names to `portfolio/watchlist.md` and `portfolio/watchlist.txt`.
3. Invoke `/start-chapter 0 1` in Claude Code and have a 5-minute Socratic exchange with the Professor about anything from Chapter 0.1. Confirm the agent system works.

## Student notes

_(Notes.)_

---

## Self-check before the exam

- [ ] All scripts run
- [ ] Paper portfolio shows $100,000 cash
- [ ] Watchlist populated
- [ ] First journal entry committed
- [ ] Slash commands work

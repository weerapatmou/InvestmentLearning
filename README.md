# Stock Investing Mastery Program

A self-directed, multi-month curriculum + Claude Code learning OS for becoming a competent fundamental + quality/growth investor in US equities.

**Target outcome:** You can independently research a company, build a defensible valuation, write a thesis that survives hostile review, and run a small concentrated portfolio with sound risk discipline.

---

## How to use this repo

Every session starts and ends inside Claude Code. The repo contains the *materials* and *state*; Claude Code (via specialized agents and slash commands) is the *teacher, sparring partner, and bookkeeper*.

### First-time setup (one-time, ~30 min)

1. Open this folder in Claude Code (or VS Code with the Claude Code extension).
2. Install Python deps:
   ```bash
   python -m venv .venv
   .venv/Scripts/activate    # Windows PowerShell: .venv\Scripts\Activate.ps1
   pip install -r scripts/requirements.txt
   ```
3. Initialize the paper portfolio (already done — `portfolio/positions.json` and `portfolio/cash.json` start at $100,000 virtual USD).
4. Read `curriculum/phase-00-foundations/README.md`.

### Daily 1.5-hour weekday session

```
/start-chapter 0 1
```
- The **Professor** agent loads the chapter, asks calibration questions, walks you through Socratically.
- You take notes *in your own words* directly in the chapter file (or a side note).
- End with a 2-minute reflection in `journal/`.

### 3-hour weekend session — project work

Examples:
- `/dissect-10k AAPL` → Filing Reader walks you through Apple's latest 10-K.
- `/build-thesis COST` → Full thesis pipeline (Analyst → Moat Classifier → Valuation Engineer → Bull → Bear).
- `/exam 1` → Quiz Master + Mentor administer + grade the Phase 1 exam.

### Monthly cadence

```
/portfolio-review
```
Portfolio Manager marks paper portfolio to market; Mentor reviews positions; you update `journal/` with a "what I learned this month" entry.

---

## The 10 Phases

See `PROGRESS.md` for your live progress.

| # | Phase | Weeks | Hours | Focus |
|---|---|---|---|---|
| 0 | Foundations & Tooling | 1 | 12 | Market mechanics, brokers, paper portfolio setup |
| 1 | Accounting & Financial Statements | 2–5 | 55 | The three statements, quality of earnings, forensic accounting |
| 2 | Reading SEC Filings | 6–7 | 25 | 10-K/Q/8-K, earnings calls, proxies |
| 3 | Business Analysis & Moats | 8–11 | 50 | Porter, 7 Powers, unit economics, capital allocation |
| 4 | Valuation | 12–16 | 65 | DCF, reverse DCF, multiples, owner earnings |
| 5 | Value Investing | 17–18 | 25 | Graham, Buffett, Munger, Greenblatt, Marks |
| 6 | Growth & Quality | 19–20 | 25 | Lynch, Fisher, Akre, Smith, Nomad |
| 7 | Behavioral Finance | 21–22 | 22 | Biases, decision journals, pre-mortems |
| 8 | Portfolio Construction | 23–24 | 28 | Sizing, Kelly, IPS, tax-aware investing |
| 9 | Macro & Market History | 25–26 | 22 | Cycles, bubbles, primary-source bubble reading |
| 10 | Synthesis & Live Practice | 27+ | ongoing | Capstone thesis, monthly review cadence |

---

## Repo Layout

- `.claude/agents/` — 14 specialized agents (Professor, Mentor, Filing Reader, Bear, etc.)
- `.claude/commands/` — 9 slash commands (daily-driver shortcuts)
- `curriculum/phase-XX-*/` — chapter notes, exercises, exams
- `glossary/` — bilingual EN/TH glossary + framework one-pagers
- `reading-list/by-phase.md` — books/papers per phase
- `case-studies/` — historical replays
- `research/<ticker>/` — your investment theses (the real output)
- `portfolio/` — paper portfolio state
- `journal/` — decision journal (most important file in the repo)
- `scripts/` — Python tooling (yfinance, EDGAR, DCF)
- `exams/` — your written exam answers + Mentor grading

---

## Ground Rules

1. **No surface-level shortcuts.** If the Professor explains a concept and you nod without being able to explain it back, you haven't learned it.
2. **Write in your own words.** Copy-pasting a definition into the glossary doesn't count. Rewrite it.
3. **Every paper trade must be journaled BEFORE it's recorded.** No exceptions. The Decision Journal Coach enforces this.
4. **Primary sources beat secondary ones.** Read the 10-K, not the article about the 10-K.
5. **Process > outcome.** A good decision with a bad outcome is still a good decision. The Mentor grades reasoning, not P&L.

Now go open `PROGRESS.md` and `curriculum/phase-00-foundations/README.md`.

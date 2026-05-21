# Phase 0 — Foundations & Tooling Setup

**Duration:** Week 1, ~12 hours total
**Why it exists:** You've invested in funds before, but the *mechanics* of equity markets are often glossed over by retail brokers and ETF dashboards. Also: we need the learning OS (paper portfolio, scripts, agents) live before any real curriculum work begins.

## Learning objectives

By the end of Phase 0 you can:
1. Explain how a buy order is matched and settled on a US exchange — naming the limit order book, NBBO, market makers, and T+1 settlement.
2. Describe the difference between an investor, a trader, and a speculator, using Graham's definition of an "investment operation".
3. Choose a US broker as a Thai resident, list the tax implications, and know what W-8BEN does.
4. Run `python scripts/portfolio.py status` and see your $100,000 paper portfolio.

## Chapters

1. **`01-how-markets-work.md`** — Exchanges, order books, market makers, settlement, taxonomy of orders (~3h)
2. **`02-investor-vs-trader.md`** — Graham's definition; mental model of equity as part-ownership of a business (~2h)
3. **`03-brokers-and-taxes.md`** — Brokers from Thailand, W-8BEN, treaty, Thai tax angle (~3h)
4. **`04-tooling-setup.md`** — Python setup, paper portfolio sanity check, first journal entry (~2h)

Plus: reading (Phase-0 reading-list entries) and the exam (~2h).

## Deliverables

- [ ] All four chapter files have your notes in the "Student notes" section
- [ ] Glossary updated with: order book, NBBO, settlement (T+1), W-8BEN, ADR, market maker, slippage
- [ ] First journal entry committed in `journal/`
- [ ] `python scripts/portfolio.py status` runs and reports $100,000 cash
- [ ] Exam taken, Mentor-graded ≥80%
- [ ] Tick the boxes in `PROGRESS.md`

## How to run this phase

Start each chapter with `/start-chapter 0 <chapter-number>`. The Professor will calibrate, teach Socratically, and push you to write definitions in your own words.

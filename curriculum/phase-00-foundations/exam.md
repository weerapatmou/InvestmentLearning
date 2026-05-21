# Phase 0 Exam — Foundations

**Format:** Closed-book, free-text. Save your answers to `exams/phase-0-results.md` then run `/exam 0` to have Mentor grade.

**Time:** 90 minutes.

**Pass:** ≥80/100.

---

## Q1 (10 pts) — Order book mechanics

Draw or describe a limit order book for a hypothetical stock with:
- 5 levels of bid and 5 of ask
- Spread of $0.02

Then: a market BUY order arrives for 3,000 shares. The top 3 ask levels have 800 / 1,500 / 1,200 shares at $50.01 / $50.02 / $50.03 respectively. What's the average fill price? Show your work.

**Rubric:**
- Correct LOB structure (3 pts)
- Correct application of price-time priority (3 pts)
- Correct math: (800×50.01 + 1500×50.02 + 700×50.03) / 3000 = $50.0190 (4 pts)

---

## Q2 (10 pts) — Settlement and PFOF

In your own words:
(a) What does T+1 settlement mean and why does it matter to you as an investor?
(b) What is payment for order flow, and what's one argument for it and one against it?

**Rubric:**
- Accurate description of T+1 (3 pts)
- Practical implications named (cash availability, tax-lot tracking) (2 pts)
- Accurate PFOF mechanic (2 pts)
- Balanced pro/con (3 pts)

---

## Q3 (10 pts) — Investor vs trader vs speculator

State Graham's three-part test for an investment operation. Then classify each of the following and justify in one sentence:
(a) Buying SPY and holding for 10 years
(b) Buying a meme stock based on Reddit sentiment
(c) Buying $10k of Apple after reading the latest 10-K and concluding the stock is 25% undervalued
(d) Buying calls on TSLA the day before earnings
(e) Buying a small-cap industrial trading at 0.6x book value after dissecting its balance sheet

**Rubric:**
- Graham's three parts stated correctly (3 pts)
- Each classification correctly justified (1.5 pts × 4) — note (a) is investing if SPY itself was a thoughtful choice; (b) speculation; (c) investing; (d) speculation (gambling on a binary catalyst); (e) investing

---

## Q4 (10 pts) — Mr. Market

Explain Graham's Mr. Market parable in your own words and state two implications for how you'll behave during the program when your paper portfolio is down 20% over six months.

**Rubric:**
- Accurate retelling of the parable (5 pts)
- Two specific, *applicable* behavioral implications (5 pts) — not platitudes

---

## Q5 (10 pts) — Broker choice

You decided to open an IBKR account. Defend that choice over (a) using a Thai broker like Finansia HERO and (b) using Robinhood (assume both were available to you). Three specific reasons for each comparison.

**Rubric:**
- Specific, accurate distinctions (not generic "IBKR is better") (10 pts)

---

## Q6 (10 pts) — W-8BEN and dividend tax

You receive a $1,000 dividend from a US stock. Compute the cash you actually receive in each case:
(a) No W-8BEN on file
(b) W-8BEN filed claiming Thailand treaty benefits
(c) Same as (b), and you remit the dividend into Thailand the same year, and your Thai marginal rate is 25%

Show your work. Note any assumptions.

**Rubric:**
- (a) $700 — 30% WHT (3 pts)
- (b) $850 — 15% WHT (3 pts)
- (c) Net after Thai tax: $1000 × 25% = $250 Thai tax; minus 15% foreign tax credit ($150) = $100 Thai tax due. Net: $850 − $100 = $750. (4 pts — full credit only if FTC mechanism is explained)

---

## Q7 (10 pts) — US estate tax

Explain why a Thai resident with a $2M US-listed stock portfolio held directly at IBKR has a meaningful US tax problem on death, even though they pay no US tax on capital gains while alive. Name two mitigation strategies.

**Rubric:**
- US estate tax applies to US-situs assets above $60k for NRAs (4 pts)
- Two specific mitigation strategies (3 pts each) — e.g., Irish-domiciled UCITS, foreign holding entity

---

## Q8 (10 pts) — 2024 Thai foreign income rule

Explain in your own words what changed in Thai taxation of foreign-source income effective 2024. How does it change your behavior re: remittance of US investment income into Thailand?

**Rubric:**
- Accurate description of pre-2024 rule (same-year remittance only) (3 pts)
- Accurate description of new rule (year of remittance, regardless of earning year) (3 pts)
- Practical implication for the student's behavior (4 pts)

---

## Q9 (10 pts) — Order types in practice

For each scenario, name the most appropriate order type and justify:
(a) You want to buy 50 shares of Costco at no worse than the current ask, today
(b) You want to buy if Apple drops to $180, with patience to wait weeks or months
(c) You want to limit a loss on a position you own to ~10% downside
(d) You're trying to exit a thinly-traded micro cap and don't want to crater the bid

**Rubric:**
- (a) Limit at current ask, day order (2.5)
- (b) Limit at $180 GTC (2.5)
- (c) Stop-loss or stop-limit; bonus if student notes for long-term investing this is often unhelpful (2.5)
- (d) Limit at or above the current bid, sliced over time; mention market impact awareness (2.5)

---

## Q10 (10 pts) — Synthesis

In one page (~300 words), describe the kind of investor you intend to become through this program, citing concepts from chapters 0.1–0.4 to justify each element. Include: your archetype, your structural edges, your behavioral commitments, and one thing you expect to be hardest for you.

**Rubric:**
- All four elements addressed with specifics (8 pts)
- Honest about the difficulty (2 pts)

---

## Total: 100 points

After submitting, Mentor will grade and write feedback to the bottom of `exams/phase-0-results.md`.

Pass threshold: 80/100.

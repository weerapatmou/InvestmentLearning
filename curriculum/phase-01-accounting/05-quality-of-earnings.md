# Chapter 1.5 — Quality of Earnings

> *"Without numbers, there are no odds and no probabilities; without odds and probabilities, the only way to deal with risk is to appeal to the gods and the fates."* — Peter Bernstein

## Why this chapter matters

Two companies can report the same earnings — one "high quality" (mostly cash, sustainable, conservative), one "low quality" (mostly accruals, unsustainable, aggressive). The market eventually figures this out, but it can take years. The investor who reads quality of earnings has a real edge.

By the end of this chapter you can:
- Compute the accrual ratio (Sloan's measure)
- Compute the cash conversion ratio
- Identify the four quality-of-earnings buckets
- Apply a 5-minute quality scan to any company

---

## 1. Sloan's accrual ratio

In 1996, Richard Sloan published the **accrual anomaly**: companies with high accruals (NI > CFO by a lot) underperform low-accrual companies over the next 1–3 years. The market doesn't fully distinguish between cash earnings and accrual earnings.

Sloan's classic measure (balance-sheet accruals):
```
Accruals = (ΔCurrent Assets − ΔCash) − (ΔCurrent Liabilities − ΔShort-term Debt) − Depreciation
Accrual Ratio = Accruals / Average Total Assets
```

A simpler, more commonly-used version (CFS-based):
```
Accrual Ratio = (Net Income − CFO) / Average Total Assets
```

High positive accrual ratio = earnings are being driven by non-cash accruals (lower quality).
Low or negative accrual ratio = earnings are backed by cash (higher quality).

### How to use it
Rank companies by accrual ratio. Top decile (highest accruals) tend to underperform; bottom decile tend to outperform. The signal is statistical, not deterministic — high accruals don't mean fraud, but they correlate with future disappointment.

---

## 2. Cash conversion ratio

```
Cash Conversion = CFO / Net Income
```

Over a multi-year window:
- **> 1.10**: high-quality earnings, conservative (or under-investment in growth)
- **0.90 – 1.10**: in line — typical for mature businesses
- **0.70 – 0.90**: yellow flag — accruals are running high
- **< 0.70**: red flag — earnings aren't converting to cash

For a single year, the ratio can be noisy due to timing (working capital swings, one-time items). Use a 3-year average.

### Subtle: SBC-adjusted version
For tech companies, add SBC subtraction:
```
SBC-Adjusted Cash Conversion = (CFO − SBC) / Net Income
```
This penalizes companies whose CFO is propped up by the SBC add-back.

---

## 3. The four quality-of-earnings buckets

A useful taxonomy:

### Bucket 1: High quality — cash-backed, conservative
- CFO ≥ NI consistently
- Low accruals
- Earnings would be even higher if accounting were aggressive
- Examples: many old-school industrials, well-run consumer staples

### Bucket 2: Acceptable — in line
- CFO ≈ NI
- Working capital growth in line with revenue
- No unusual non-recurring items
- Examples: most healthy mature companies

### Bucket 3: Watch — accruals growing
- CFO < NI for 2+ years
- Receivables and/or inventory growing faster than revenue
- Frequent "one-time" charges that add up
- Examples: companies stretching to maintain reported growth

### Bucket 4: Distrust — fundamental disconnect
- CFO << NI for years
- Heavy reliance on non-GAAP / adjusted metrics
- Footnotes reveal aggressive recognition policies
- Auditor concerns, restatements, CFO turnover
- Examples: classic shenanigans cases (Schilit's catalog)

---

## 4. The Beneish M-Score (academic, useful as one input)

Messod Beneish (1999) developed a model predicting earnings manipulation using 8 ratios. It correctly flagged ~75% of manipulators in his sample.

The 8 components:
1. **DSRI** — Days Sales in Receivables Index — receivables growing relative to sales
2. **GMI** — Gross Margin Index — deteriorating gross margin (motivation to manipulate)
3. **AQI** — Asset Quality Index — non-current assets ex-PP&E growing (capitalization of expenses?)
4. **SGI** — Sales Growth Index — high growth correlates with manipulation pressure
5. **DEPI** — Depreciation Index — slowing depreciation rate
6. **SGAI** — SG&A Index
7. **LVGI** — Leverage Index
8. **TATA** — Total Accruals to Total Assets

M-Score > −1.78 historically indicated likely manipulation. **Don't apply this mechanically** — it's a screen, not a verdict. But it's worth computing for any name that fails your other quality screens.

The full formula and a calculator are easy to find online. The point isn't the exact threshold — it's that *multiple specific signals* combine to indicate trouble.

---

## 5. Five practical quality-of-earnings checks (5 minutes per company)

Apply these to every name before you decide whether to dig deeper:

1. **3-yr CFO / 3-yr NI**: should be 0.90 or higher. Below 0.80 → dig.
2. **Receivables growth % vs Revenue growth %**: should be similar. Receivables growing 2× revenue → dig.
3. **Inventory growth % vs Revenue growth %**: should be similar. Inventory growing faster → dig.
4. **Adjusted EPS minus GAAP EPS as % of GAAP EPS**: routine for tech (10–30%), worrying above 40% on a recurring basis.
5. **D&A / Capex**: should be close to 1.0 in steady state. Persistent gap (capex >> D&A) means growth investment; persistent gap (capex << D&A) means under-investment.

If 3 of 5 fail, the name probably isn't worth your time even if the multiples look attractive. Cheap for a reason.

---

## 6. The Sloan accrual anomaly in practice

You can build a simple ranked screen across the S&P 500:

```
For each company:
    Accrual Ratio = (NI - CFO) / Average Total Assets

Sort ascending.
```

The bottom decile (lowest accruals, highest cash-quality) has historically outperformed the top decile by ~3–6% per year, gross of fees. This is part of "quality factor" investing.

You don't need to mechanically run this. The point is: when you do find a company that ranks well on accruals AND otherwise looks attractive (good business, fair price), it's even more attractive.

---

## 7. When low quality is a buy signal

Sometimes low-quality earnings are a *temporary* phenomenon — for example, a SaaS company aggressively investing in customer acquisition has low GAAP earnings but high deferred revenue (a high-quality liability that will convert to revenue). The "quality" looks bad but the economics are excellent.

This is the bull case for many growth investments: the GAAP optics are ugly but the underlying unit economics are healthy. **You can tell the difference by reading the unit economics**, not by the headline accrual ratio.

In short: quality screens are useful for filtering out garbage, not for picking winners. The high-quality screen has a low false-positive rate (it rarely flags good companies as bad) but a high false-negative rate (it can miss great growth companies that look low-quality on paper).

---

## Exercises

1. For 5 companies you might consider for the program (e.g. AAPL, MSFT, COST, V, NVDA), compute the 3-year cash conversion ratio. Rank them.

2. Find a historical case (Enron, WorldCom, Valeant 2015, Wirecard, Luckin Coffee 2019). Compute the cash conversion ratio for the 3 years before the scandal broke. Was it elevated?

3. Compute the Beneish M-Score for one current company on your watchlist. Show all 8 components. Interpret the result.

## Student notes

_(Notes.)_

---

## Self-check

- [ ] I can compute accrual ratio and cash conversion ratio
- [ ] I know my own thresholds for "high quality" vs "yellow flag" vs "red flag"
- [ ] I can apply the 5-minute quality scan to any company in 5 minutes
- [ ] I understand when low-quality optics hide healthy underlying economics

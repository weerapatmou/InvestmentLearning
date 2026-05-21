# Chapter 1.6 — Forensic Accounting (Schilit's Shenanigans)

> *"The numbers tell a story. Sometimes the company writes that story honestly. Sometimes they edit it. The forensic accountant's job is to spot the edits."* — paraphrased Howard Schilit

## Why this chapter matters

This is the chapter that prevents catastrophic losses. You can be a perfectly good investor and miss out on great companies because you were too cautious. That's recoverable. But if you put 10% of your portfolio into an accounting fraud and it goes to zero, you may never recover the capital. Forensic accounting is downside insurance.

By the end of this chapter you can:
- List Schilit's 7 categories of financial shenanigans
- Recognize the canonical patterns in real filings
- Run a structured red-flag scan on any 10-K in ~30 minutes

---

## 1. Schilit's seven shenanigans

From *Financial Shenanigans* (4th ed., Schilit, Perler, Engelhart):

### Earnings manipulation

**#1 — Recording revenue too soon (or that is bogus)**
- Bill-and-hold arrangements
- Recognizing revenue before delivery or customer acceptance
- Loading the channel at quarter-end
- Round-trip transactions / barter
- Recognizing revenue on related-party transactions
- Recognizing revenue net of contra-revenue items that should reduce it

**#2 — Boosting income using one-time or unsustainable activities**
- Gain on sale of asset booked in operating income
- Releasing reserves (warranty, bad debt) to boost current period
- "Big bath" charges in a bad year that release back in good years
- Pension accounting gains from asset returns (vs cash funding)
- Reclassifying items between operating and non-operating

**#3 — Shifting current expenses to a later (or earlier) period**
- Capitalizing operating expenses (most famous: WorldCom)
- Stretching depreciation lives
- Failing to write down impaired assets timely
- Amortizing intangibles too slowly
- Deferring costs as prepaid assets

**#4 — Shifting future expenses to the current period (the "big bath")**
- Recording huge restructuring charges (one-time hit), then drawing them down quietly over years to boost ongoing earnings
- Pre-acquisition expense recognition by the target

### Cash flow manipulation

**#5 — Boosting cash flow from operations**
- Stretching payables at quarter-end
- Securitizing receivables and classifying proceeds as CFO
- Selling receivables (factoring) without de-recognition
- Boosting CFO with refundable customer deposits
- Capitalizing what should be operating costs (moves to CFI)
- Classifying purchases of investments as CFI when economically they should be CFO

**#6 — Boosting key metrics (non-GAAP shenanigans)**
- Defining "users" or "customers" loosely
- Cherry-picking metrics that flatter the company; quietly dropping ones that don't
- Same-store sales definitions that change over time
- "Adjusted" anything where adjustments are aggressive

### Acquisition accounting

**#7 — Acquisition-related shenanigans**
- Pre-acquisition charges (target writes things down before the deal closes; acquirer's reported earnings benefit thereafter)
- Inflating goodwill / undervaluing other intangibles to avoid amortization
- "Cookie jar" reserves established at acquisition that release later
- Earnouts hidden as "contingent consideration"

---

## 2. The forensic mindset

You are not assuming fraud — you're stress-testing reported results against what's economically plausible. Most companies aren't manipulating. But the ones that are, will fool you unless you look for the signals.

### Three questions to ask every quarter on a position
1. **Does CFO confirm reported earnings?** If NI is growing but CFO isn't, why?
2. **Do the working capital accounts move with the business?** Receivables, inventory, deferred revenue in proportion to revenue.
3. **Are non-GAAP adjustments growing or recurring?** "One-time" charges that recur 8 quarters in a row aren't one-time.

---

## 3. The canonical cases

### Enron (2001)
- Off-balance-sheet special-purpose entities (SPEs) hid debt
- "Mark-to-market" accounting on energy contracts: booked entire NPV of multi-year contracts as current revenue
- Round-trip energy trades inflated revenue
- **Tell:** revenue was growing rapidly but CFO was flat to negative. Quality of earnings ratio screaming.

### WorldCom (2002)
- Capitalized "line costs" (payments to other carriers — clearly an operating expense)
- $11B in operating expenses moved to PP&E over 2.5 years
- **Tell:** capex growing way faster than revenue; D&A trailing capex; pristine reported earnings vs cash earnings.

### Valeant Pharmaceuticals (2015)
- Specialty pharmacy (Philidor) was an undisclosed related party doing channel stuffing
- Aggressive non-GAAP "cash EPS" excluded $1B+ of amortization
- M&A-driven growth masked organic decline
- **Tell:** non-GAAP earnings 3x GAAP; goodwill > 50% of assets; CFO trailing reported earnings.

### Wirecard (2020)
- $2B in cash reportedly held in escrow in the Philippines that *did not exist*
- Auditor (EY) failed to confirm bank balances for years
- **Tell:** consistently strong reported margins in a generally low-margin industry; reported growth far exceeded the visible business; bank confirmation issues.

### Luckin Coffee (2019)
- Fabricated transactions inflating revenue
- Whistleblower revealed the fraud
- **Tell:** revenue growth disconnect from underlying store economics; outside short-seller (Muddy Waters) report.

### Lessons across cases
- Multi-year, persistent disconnect between reported earnings and cash
- Aggressive non-GAAP frameworks
- Complex related-party relationships
- Auditor changes or signaling
- CFO/audit committee turnover
- Footnote inconsistencies vs. press release narratives

---

## 4. The structured 30-minute red-flag scan

For any 10-K, run through:

### Step 1 — Quality of earnings (5 min)
- CFO / NI for 3 years
- Receivables vs revenue growth
- Inventory vs revenue growth
- Cash conversion deteriorating?

### Step 2 — Revenue recognition (5 min)
- Read Note 2 (Revenue Recognition Policy)
- Any changes vs prior year?
- Any percentage-of-completion or long-cycle recognition?
- Concentration in one customer or country?

### Step 3 — Non-GAAP review (5 min)
- Compare GAAP EPS to adjusted EPS
- List every adjustment
- Are they truly one-time?
- Stock-based compensation as % of revenue and as % of FCF

### Step 4 — Balance sheet quality (5 min)
- Goodwill as % of total assets
- Net debt / EBITDA
- Operating lease intensity
- Off-balance-sheet items in Commitments and Contingencies footnote

### Step 5 — Capital allocation (5 min)
- Buybacks: at what price ranges historically? Net of SBC?
- M&A: how much was paid for acquisitions and what's the implied IRR?
- Dividends: covered by FCF?
- Insider ownership and recent transactions (from proxy)

### Step 6 — Governance (5 min)
- Audit firm — has it changed recently?
- CFO tenure
- Auditor opinion: clean? Going concern? Material weakness?
- Item 9A controls disclosure
- Restatements in past 3 years
- Related-party transactions in proxy

If you find 3+ red flags across these 6 sections, the company is probably not worth a deeper dive. The opportunity cost of researching a fraud is enormous — and the universe of clean companies is large enough.

---

## 5. When red flags are explainable

Not every red flag is a fraud. Examples:

- **Receivables growing faster than revenue** because the company entered a new market with different payment terms (e.g., Europe vs US). Disclosed in MD&A.
- **CFO lagging NI** because deferred revenue is being run down (no longer growing). Healthy mature SaaS dynamics.
- **Big goodwill** because the company just did a transformational acquisition that integrates well. Time will tell.
- **High SBC** because the company is in scaling mode and pays tech talent in equity. The question is whether per-share value creation exceeds dilution.

The forensic mindset isn't paranoia — it's *demanding an explanation* for things that look unusual. If the explanation is satisfactory and disclosed, you're fine. If not, walk away.

---

## Project B briefing

The Mentor will assign you a historical 10-K from a company that *was* committing accounting shenanigans (chosen so the "answer key" exists in published academic / journalistic accounts).

Your task: read the 10-K cold and produce a red-flag memo identifying 3 specific accounting issues. Don't research what actually happened until after you submit. The Mentor will compare your memo to the documented history and grade.

Possible assignments: pre-collapse 10-K of Enron, WorldCom, Valeant, or Luckin.

---

## Exercises

1. For one company you currently own or plan to own, run the structured 30-minute red-flag scan and write the result. Even healthy companies have one or two yellow flags — it's the *pattern* that matters.

2. Read the executive summary of one Muddy Waters or Hindenburg Research short report on a public company. List the specific accounting claims and the evidence offered. (Do this for educational purposes only — short reports are advocacy, not gospel.)

3. Identify one company where the cash conversion ratio is excellent (>1.1) over 5 years. What does this signal about either earnings quality or business model?

## Student notes

_(Notes.)_

---

## Self-check

- [ ] I can list Schilit's 7 shenanigan categories from memory
- [ ] I can run the 30-min red-flag scan on a 10-K and produce a meaningful memo
- [ ] I know the canonical fraud cases and what their tells were in advance
- [ ] I can distinguish a red flag with a satisfying explanation from one without

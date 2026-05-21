# Chapter 1.1 — The Income Statement

> *"Earnings are an opinion, cash is a fact."* — adapted from Alfred Rappaport

## Why this chapter matters

The income statement (also called the **profit and loss statement** or "P&L") looks the simplest of the three statements. It's deceptive. Almost every accounting controversy — when to book revenue, how aggressively to capitalize costs, whether SBC is "real", how to treat one-time items — shows up here. Understanding the income statement is understanding accrual accounting, and accrual accounting is the source of almost all earnings manipulation.

By the end of this chapter you can:
- Read every line of a US GAAP income statement
- Compute gross / operating / net / EBITDA margins from first principles
- Explain SBC and why "EBITDA before SBC" is dangerous
- Distinguish GAAP from non-GAAP earnings and decide when to use which

---

## 1. The basic structure

A simplified US GAAP income statement:

```
Revenue (Net sales)                                       1,000
  Cost of goods sold (COGS / Cost of revenue)             (400)
Gross profit                                                600          [Gross margin = 60%]

  Research & development                                  (100)
  Selling, general & administrative (SG&A)                (200)
  Other operating expenses / (income)                      (10)
Operating income (EBIT)                                     290          [Operating margin = 29%]

  Interest expense                                         (30)
  Interest income                                            5
  Other non-operating income / (expense)                     2
Income before tax (Pre-tax income / EBT)                    267

  Income tax expense                                       (62)
Net income                                                  205          [Net margin = 20.5%]

  Weighted average shares — basic                          100M
  Weighted average shares — diluted                        105M

EPS basic                                                  $2.05
EPS diluted                                                $1.95
```

### Key relationships
- Gross profit = Revenue − COGS
- Operating income (EBIT) = Gross profit − operating expenses
- EBITDA = EBIT + Depreciation + Amortization (note: NOT a GAAP measure)
- Net income = After-tax bottom line, attributable to common equity holders
- EPS = Net income / weighted average shares

---

## 2. Revenue — the first and most-manipulated line

### Revenue recognition under ASC 606 (since 2018)

US GAAP's revenue recognition framework is a 5-step model:

1. **Identify the contract** with the customer
2. **Identify the performance obligations** (the distinct goods/services promised)
3. **Determine the transaction price**
4. **Allocate the transaction price** to the performance obligations
5. **Recognize revenue** when (or as) each performance obligation is satisfied

**Plain English:** revenue is booked when the goods or services have been delivered (or substantially delivered), the price is reasonably certain, and collection is probable. NOT when cash is received, and NOT when the contract is signed.

### Where this gets interesting
- **Subscription SaaS:** revenue is recognized ratably over the subscription term, not upfront. The cash upfront becomes **deferred revenue** (a liability) and is released to revenue as the service is delivered.
- **Long-term construction:** revenue can be recognized over time (percentage-of-completion method) — but this requires estimates of total contract cost, which is where games get played.
- **Hardware + service bundles:** the transaction price must be allocated across performance obligations. If you sell an iPhone with iCloud and AppleCare, each gets its own recognition pattern.

### Red flag patterns
- **Bill-and-hold:** customer "buys" but seller continues to hold inventory. Revenue recognition allowed only under narrow circumstances.
- **Channel stuffing:** quarter-end push of product to distributors who don't actually need it. Revenue is booked but returns will come.
- **Multi-element arrangements** with aggressive allocation of price to delivered elements (booked immediately) vs undelivered ones (deferred).
- **Round-trip transactions:** Company A sells to Company B and simultaneously buys equal value from Company B. Both book revenue; no real economic activity. (This sank Enron and several telecoms in 2000–02.)

### What you should look for in a 10-K
- Note 2 (or similar) — the **Revenue Recognition Policy footnote**. Companies disclose how they recognize revenue. If it's vague or has changed recently, raise an eyebrow.
- Look at **revenue growth vs receivables growth**. If receivables are growing faster than revenue persistently, customers are paying slower (sales-channel weakness or aggressive recognition).
- Look at **deferred revenue trend**. For a SaaS company, growing deferred revenue is healthy — it means committed future revenue.

---

## 3. COGS vs OpEx — the boundary matters

Costs above gross margin are **direct** costs of producing the goods/services sold:
- Raw materials and components
- Direct labor
- Manufacturing overhead
- Hosting / data center costs for SaaS
- Royalties paid per unit sold
- Shipping (sometimes — varies)

Costs below gross margin are **operating expenses**:
- R&D (developing future products)
- SG&A (sales force, marketing, corporate overhead, legal, HR, etc.)
- Restructuring charges
- Impairments

### Why the boundary matters
- **Gross margin** is one of the cleanest signals of business quality. Coca-Cola at 60%+ gross margin tells you something durable; a contract manufacturer at 8% gross margin tells you something else entirely.
- Companies sometimes shift costs across the boundary to "improve" gross margin optics. (E.g. moving customer support from COGS to SG&A.) Look for accounting policy changes.

### Capitalizing vs expensing
A cost that produces benefits beyond the current period can be **capitalized** — turned into an asset on the balance sheet — and then **depreciated/amortized** over its useful life. This shifts the expense from the current period to multiple future periods.

Aggressive accounting capitalizes things that should be expensed. **WorldCom** famously capitalized line-cost operating expenses, inflating earnings by $11B. Other patterns:
- **Software development costs** (ASC 350-40): some are required to be capitalized once technological feasibility is reached. Honest companies disclose how much.
- **Cloud computing arrangements**: there's a specific accounting standard about which implementation costs are capitalizable.
- **Customer acquisition costs**: some SaaS companies capitalize sales commissions and amortize them; others expense immediately. The choice materially affects margins.

When you see something capitalized that you suspect is really operating, the **cash flow statement reveals it**: capex sits in CFI, operating cost would sit in CFO. The total cash out is the same; the income statement looks different.

---

## 4. Stock-based compensation (SBC) — the trickiest line

SBC is equity (stock, options, RSUs) granted to employees. Under GAAP:
- The fair value of the grant is **expensed** over the vesting period
- The expense appears as part of COGS, R&D, or SG&A (depending on the employee's function)
- The expense is **non-cash** — no cash leaves the company when employees receive shares

### Why SBC is controversial
1. **It's a real cost.** Granting shares dilutes existing shareholders. If the company didn't pay in stock, it would pay in cash. So the cost is real and economic, even if it's non-cash.
2. **Companies report "non-GAAP" or "adjusted" earnings that exclude SBC.** This is *aggressive*. Excluding SBC is excluding a real cost.
3. **The cash flow statement often "adds back" SBC to CFO** (because it's non-cash). This makes CFO look better than economic reality.
4. **The number is large for tech.** Snowflake's SBC ~25% of revenue. Salesforce ~10%. Apple ~4%. Compounded over years, the dilution is meaningful.

### How to think about SBC correctly
- **Treat SBC as a real expense** in your valuation, even though it's "non-cash"
- **Subtract SBC from FCF** when valuing (or alternatively, count the share dilution explicitly in your per-share math)
- **Don't trust adjusted earnings that exclude SBC** without doing your own normalization
- **Look at SBC/Revenue trend** — is the company growing into the SBC, or is dilution outpacing per-share value creation?

### Mental shortcut
"Adjusted EBITDA before SBC" is one of the most misleading metrics in equity research. When you see it, mentally retranslate: "EBITDA assuming we don't have to pay our employees."

---

## 5. Non-GAAP / adjusted earnings — when useful, when dangerous

US companies report:
- **GAAP earnings** (mandatory, audited)
- **Non-GAAP earnings** (optional, voluntary disclosure; usually labeled "Adjusted EBITDA", "Pro Forma EPS", etc.)

### Legitimate adjustments
- One-time legal settlement
- Acquisition-related expenses (genuinely non-recurring)
- Restructuring charges (if truly one-time)
- Loss on sale of a discontinued business
- Mark-to-market on hedges that will reverse

### Aggressive / suspicious adjustments
- **Stock-based compensation** — discussed above; this is a real cost
- **Restructuring charges that recur every year** — at some point, restructuring IS the business model
- **"Transformation costs"** — if you've been transforming for 5 years, it's not transformation
- **Bad debt expense** — that's the cost of doing business
- **Litigation losses** — sometimes legitimate one-offs, sometimes recurring (depends on the company)

### A useful test
For each adjustment a company makes, ask: would I expect this to recur next year? If yes, it's not really "one-time" — pull it back into GAAP.

A useful exercise: compute your own **owner-earnings-equivalent** by starting with operating income, subtracting SBC, subtracting maintenance capex, subtracting cash taxes, and call it good. This is closer to economic reality than either GAAP net income or "adjusted EBITDA".

---

## 6. EPS — basic and diluted

- **Basic EPS** = Net income / weighted average basic shares outstanding
- **Diluted EPS** = Net income / weighted average diluted shares outstanding

Diluted shares include:
- Outstanding options (treasury stock method — only count the net-new shares that would be issued after the company "buys back" with proceeds)
- Restricted stock units (RSUs) — included as if they're already vested
- Convertible debt or preferred (if dilutive)

**Always use diluted.** Companies report basic EPS first because it's higher. The dilution from options and RSUs is real and ongoing.

### Subtle point: buybacks and EPS
Companies sometimes use cash to buy back stock specifically to offset SBC dilution. The buybacks are funded by cash earnings; the SBC is non-cash but real. If a company does $500M of buybacks AND $500M of SBC, the net per-share effect is roughly nothing — but the headline "we returned $500M to shareholders" is misleading.

**Net of SBC buybacks** is a useful metric: buybacks − SBC. That's how much the company *actually* reduced its share count in real terms.

---

## 7. Reading an income statement well — the four questions

When you open any income statement, ask:

1. **What is the revenue growth, and is it organic or M&A-driven?** Look for the MD&A's decomposition; if missing, dig into segment data and prior-period acquisitions.
2. **How are gross and operating margins trending over 5–10 years?** Stable or expanding margins suggest pricing power. Declining margins suggest competitive pressure.
3. **What's the gap between operating income and FCF?** If they diverge persistently, something's off — either capex is unusually high/low, or working capital is bloating, or revenue quality is poor.
4. **What's SBC as a % of revenue and as a % of operating income?** This tells you how much of "earnings" is actually dilution.

---

## 8. Quick worked example — read Costco's most recent income statement

Open Costco's most recent 10-K (search SEC EDGAR for "Costco Wholesale Corporation"). Find the income statement (it's in Item 8). You'll see:

- Revenue split into "Net sales" and "Membership fees" — note that membership fees are ~95% gross margin
- COGS includes merchandise costs AND store operating costs (Costco classifies it this way)
- A relatively low gross margin (~13%) because Costco is fundamentally a low-margin distributor
- A very low operating margin (~3–3.5%)
- But: ROIC is high because the asset turnover is huge (they spin inventory faster than almost any retailer)

This is your first taste of how the income statement alone doesn't tell the full story — you need the balance sheet (for assets) and the cash flow statement (for capex) to see the full economic picture. That's why we have three statements.

---

## Exercises

1. Pull the most recent annual income statement for Costco (COST) and Microsoft (MSFT). Compute gross, operating, and net margins for the last 3 fiscal years for each. What does the difference tell you about the businesses?

2. Find a company whose adjusted EPS materially exceeds GAAP EPS. List all the adjustments they make and judge each: legitimate one-time, gray, or aggressive?

3. For one tech company you know well (Microsoft, Adobe, Salesforce, Snowflake — pick one), compute SBC as a % of revenue and as a % of operating cash flow. Then compute "FCF excluding SBC add-back" — i.e., subtract SBC from reported FCF. By how much does FCF drop?

## Student notes

_(Notes.)_

---

## Self-check

- [ ] I can read every line of a typical income statement without referring to a glossary
- [ ] I can compute the four key margins
- [ ] I understand the 5-step revenue recognition model
- [ ] I can explain why SBC is a real cost despite being "non-cash"
- [ ] I know which non-GAAP adjustments are typically aggressive
- [ ] I always use diluted EPS, not basic

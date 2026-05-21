# Chapter 1.2 — The Balance Sheet

> *"The balance sheet is a snapshot of cumulative decisions, not just a single period's activity. Read it like an archeology dig."* — paraphrased Damodaran

## Why this chapter matters

The balance sheet is a point-in-time photograph of what the company owns, what it owes, and what's left for equity holders. It accumulates the residue of every prior period's decisions — acquisitions, capex, debt issued and repaid, equity issued, dividends paid, earnings retained. It's where the entire history of the company is summarized in numbers.

For valuation, the balance sheet tells you the **invested capital** (denominator of ROIC), the **financial leverage** (risk of equity), and the **liquidation value** (floor under valuation in a worst case).

For forensic accounting, the balance sheet tells you when earnings are real (receivables growing in line with revenue) vs fictional (receivables exploding while revenue is flat).

By the end of this chapter you can:
- Read every line of a US GAAP balance sheet
- Compute working capital and net debt
- Distinguish between goodwill and intangibles
- Identify off-balance-sheet items
- Spot the "balance sheet first" red flags (receivables ↑, inventory ↑, goodwill > 50% of assets)

---

## 1. The accounting identity

```
Assets = Liabilities + Equity
```

This is not a convention — it's a tautology of double-entry bookkeeping. Every dollar of assets is funded either by a creditor (a liability) or by an owner (equity). The balance sheet must balance, always.

```
Total assets
├─ Current assets (convertible to cash within one year)
│   ├─ Cash and cash equivalents
│   ├─ Short-term investments / marketable securities
│   ├─ Accounts receivable, net
│   ├─ Inventory
│   ├─ Prepaid expenses
│   └─ Other current assets
└─ Non-current assets
    ├─ Property, plant & equipment (PP&E), net
    ├─ Operating lease right-of-use assets (post ASC 842)
    ├─ Goodwill
    ├─ Other intangible assets, net
    ├─ Long-term investments
    ├─ Deferred tax assets
    └─ Other assets

Total liabilities
├─ Current liabilities (due within one year)
│   ├─ Accounts payable
│   ├─ Accrued expenses
│   ├─ Short-term debt and current portion of long-term debt
│   ├─ Deferred revenue (current)
│   ├─ Operating lease liabilities, current
│   └─ Other current liabilities
└─ Non-current liabilities
    ├─ Long-term debt
    ├─ Operating lease liabilities, non-current
    ├─ Deferred revenue (non-current)
    ├─ Deferred tax liabilities
    ├─ Pension and OPEB obligations
    └─ Other long-term liabilities

Stockholders' equity
├─ Common stock + additional paid-in capital
├─ Treasury stock (negative — shares bought back)
├─ Retained earnings
└─ Accumulated other comprehensive income / (loss)
```

---

## 2. Working capital

```
Working capital = Current assets - Current liabilities
```

**Why it matters:** working capital is cash tied up in the operations of the business. A retailer with $5B of inventory, $1B of receivables, and $4B of payables has $2B of working capital — that's $2B of capital that has to be funded by debt or equity, that can't be returned to shareholders.

**Change in working capital is a cash item** that appears on the cash flow statement:
- Receivables ↑ → cash out (customers haven't paid yet)
- Inventory ↑ → cash out (you bought stuff that didn't sell)
- Payables ↑ → cash in (you owe vendors but haven't paid)

### A great business has *negative* working capital
Costco, Amazon, McDonald's: customers pay before suppliers do. As the business grows, *cash inflows* grow with it. Compare to a defense contractor that builds a jet over 3 years and gets paid on milestones — working capital intensive, cash-flow-burning during growth.

### The "cash conversion cycle"
```
CCC = Days Sales Outstanding (DSO) + Days Inventory Outstanding (DIO) − Days Payable Outstanding (DPO)
```

A lower CCC is better. Amazon's CCC is negative — they spin inventory and collect from customers faster than they pay suppliers. The negative CCC is why Amazon could grow for years burning GAAP income while *generating* operating cash.

---

## 3. PP&E and intangibles — the long-duration assets

### Property, plant & equipment
- Recorded at historical cost less accumulated depreciation
- Depreciated over its useful life (varies: 30–40 years for buildings, 3–7 for equipment)
- **Useful life is a management estimate.** Stretching it lowers annual depreciation and inflates earnings. Always read Note X on PP&E for the useful-life schedule.

### Goodwill
- Created only via acquisition: the price paid for an acquired company in excess of the fair value of its identifiable net assets
- **Not amortized** under GAAP — instead tested for impairment annually
- A growing goodwill balance reveals a company growing primarily through M&A
- **Goodwill > 50% of total assets** is a red flag — what happens to growth if M&A stops?

### Other intangibles
- Customer relationships, developed technology, trademarks, patents, in-process R&D — all identified in an acquisition's purchase price allocation
- These ARE amortized, typically over 5–20 years
- For acquisitive companies, the **intangible amortization** suppresses GAAP earnings vs cash earnings — this is one legitimate non-GAAP adjustment (cash-based earnings adds back amortization of acquired intangibles)

### Internally-developed intangibles
- Generally NOT on the balance sheet under US GAAP
- Coca-Cola's brand isn't on its balance sheet (worth ~$80B by external estimates)
- This means GAAP book value materially understates economic value for brand-rich companies
- P/B as a valuation metric is therefore unreliable for asset-light businesses

---

## 4. Debt and capital structure

### What counts as debt?
- Term loans, bonds, notes, revolving credit drawn
- Capital lease obligations (these are now "Finance leases" under ASC 842)
- Operating leases (under ASC 842, also on the balance sheet — see below)
- Convertible debt (typically all of it, plus the embedded option separately)

### Net debt
```
Net debt = Total debt − Cash and equivalents − Marketable securities
```

A company with $10B debt and $15B cash has *negative* net debt — it's net-cash. This affects enterprise value and signals capital allocation flexibility.

### Operating leases (ASC 842, effective 2019)
Pre-2019, operating leases were off-balance-sheet — only the rent expense showed up in the income statement. Investors had to estimate the lease liability for valuation.

Post-2019, operating leases create:
- **Right-of-use (ROU) asset** on the balance sheet
- **Lease liability** on the balance sheet
- The income statement still shows rent expense (no change there)
- The cash flow statement classifies lease payments as CFO (operating leases) or part CFO / part CFF (finance leases)

This standardized things and made comparison easier. But: it inflated balance sheet size for lease-heavy businesses (retailers, airlines), so historical metrics (ROA, debt-to-assets) need adjustment if comparing pre/post 2019.

### Convertible debt
- Hybrid security: debt with an embedded option to convert into equity at a set strike price
- Under recent GAAP (post-2021 ASU), more conv debt is treated entirely as debt with conversion as a non-bifurcated feature
- For valuation: if the strike is well below current stock price, treat conv debt as equivalent equity (it will convert); if well above, treat as debt
- Diluted EPS already accounts for in-the-money conversion under the if-converted method

### Debt covenants
- Lenders impose constraints: max leverage ratio, min interest coverage, etc.
- Breach = default trigger, even if cash payments are current
- Covenants are disclosed in the long-term debt footnote
- Worth reading for companies trading near the edge of their leverage capacity

---

## 5. Stockholders' equity — the residual

### Components
- **Common stock + APIC (additional paid-in capital):** the total amount investors paid for shares the company issued (par value + premium)
- **Retained earnings:** cumulative net income since inception, minus cumulative dividends paid
- **Treasury stock:** shares the company has bought back (a contra-equity account, sits as negative)
- **Accumulated other comprehensive income (AOCI):** FX translation adjustments, unrealized gains/losses on certain securities, pension adjustments — recorded directly to equity, not income

### Book value per share
```
BV/share = Stockholders' equity / Diluted shares outstanding
```

For a financial (bank, insurer), book value is meaningful — the assets ARE financial assets with real market values, and ROE on book value drives valuation.

For most non-financials, book value is *not* meaningful — most economic assets (brand, code, customer relationships) aren't on the balance sheet. Don't use P/B for tech or consumer brands.

### Negative equity
A company can have negative stockholders' equity if accumulated buybacks (treasury stock) plus accumulated dividends exceed cumulative earnings + paid-in capital. This is **not necessarily bad** — McDonald's has had negative equity for years because they buy back a lot of stock. The economic value is fine; book value is a meaningless metric here.

---

## 6. Off-balance-sheet items and disclosures

What's NOT directly on the balance sheet but you must know about:

- **Lease commitments** (pre-ASC 842 only — already brought on-BS now)
- **Variable interest entities (VIEs):** consolidated if the company has controlling financial interest, otherwise disclosed in footnotes. (Enron's collapse was about hiding obligations in VIEs.)
- **Guarantees and indemnifications:** the company has guaranteed someone else's debt or obligations. Disclosed in footnotes.
- **Purchase commitments:** "We have committed to buy $5B of chips over the next 5 years." These are obligations.
- **Litigation contingencies:** lawsuits where loss is probable but not yet recognized.
- **Pension obligations:** the underfunded portion of defined benefit pensions; reported on the balance sheet but the gross obligation and asset are in the footnote.

These all live in **Notes to Financial Statements**. Read them. Especially read "Commitments and Contingencies".

---

## 7. The four balance-sheet red flags to scan first

When you open a balance sheet, fast-check these in this order:

1. **Receivables growth vs revenue growth** — receivables should grow in line with revenue. If receivables grow much faster, customers aren't paying (channel weakness, aggressive recognition, or fraud).

2. **Inventory growth vs revenue growth** — inventory growing faster than revenue means demand is weakening or the company is building speculative inventory.

3. **Goodwill as % of total assets** — over 50% means most of "the company" is M&A goodwill, which is just historical purchase prices for acquisitions. What happens if M&A stops?

4. **Net debt / EBITDA** — over 4x is meaningful leverage; over 6x is a stress level. Compare to industry norms — utilities and REITs run high; software companies should be low.

These four take 60 seconds. Do them on every new name before you spend any more time.

---

## 8. Linking back to ROIC

```
ROIC = NOPAT / Invested Capital
```

Where:
- NOPAT = EBIT × (1 − effective tax rate) — from the income statement
- Invested Capital = Equity + Total Debt − Cash − Non-operating assets — from the balance sheet (a few definitions exist; pick one and stick)

Or equivalently: Operating assets − Operating liabilities.

The balance sheet provides the *denominator*. A great business has either a small denominator (asset-light, e.g. Visa) or a large numerator relative to the denominator (great margins on heavy assets, e.g. Costco's velocity).

Two businesses with identical income statements can have wildly different ROIC if their balance sheets differ. This is why you can't skip the balance sheet.

---

## Exercises

1. Pull Costco's most recent balance sheet. Compute: (a) working capital, (b) cash conversion cycle (you'll need income statement data too), (c) net debt, (d) goodwill as % of total assets. Compare to a software company of your choice (e.g. ADBE).

2. Find a company with negative working capital and explain *mechanically* why it's negative (which line items?) and what it tells you about the business model.

3. Open a recent 10-K's "Commitments and Contingencies" footnote. List every type of off-balance-sheet obligation disclosed. For one company you might invest in, are any large enough to be material to valuation?

## Student notes

_(Notes.)_

---

## Self-check

- [ ] I can read every line of a typical balance sheet
- [ ] I can compute working capital, cash conversion cycle, net debt
- [ ] I know the difference between goodwill and other intangibles, and what it implies
- [ ] I understand the post-ASC 842 lease treatment
- [ ] I can name 4 fast red-flag checks I do on every balance sheet
- [ ] I understand when book value is meaningful (financials) and when it isn't (brand-driven, tech)

# Chapter 1.4 — Three-Statement Linkages

> *"A business is a system. Reading one statement without the other two is like trying to diagnose a patient using only their temperature."*

## Why this chapter matters

The three statements are not independent. Every line on one connects to the others through a tight system of accounting identities. Manipulation in one usually shows up as a tell in another — which is why forensic accounting works.

Project A of this phase is for you to *hand-build* a 3-statement model. By the end of this chapter you'll understand exactly why every linkage exists.

By the end you can:
- Trace $1 of revenue through all three statements over time
- Explain the 10–15 core linkages
- Identify when a line item should appear in two statements and verify they tie
- Build a simple 3-statement projection forward by 1 year

---

## 1. The core linkages

```
INCOME STATEMENT                                   BALANCE SHEET                CASH FLOW
─────────────────                                  ──────────────               ──────────
Revenue          ────────────┬─────────────► Receivables ↑ (if not collected)  ◄── CFO change in WC
                             │                                                  
                             └─────► Deferred revenue ↓ (if pre-collected)     ◄── CFO change in WC

COGS             ─────────────────────► Inventory ↓ (sold)                     ◄── CFO change in WC
                                        Payables ↑ (if not paid)               ◄── CFO change in WC

D&A              ─────────────────────► Accumulated depreciation ↑             ◄── CFO non-cash add-back
                                        PP&E (net) ↓ (gross D&A reduces NBV)

SBC              ─────────────────────► APIC ↑                                 ◄── CFO non-cash add-back
                                        Common shares outstanding ↑

Interest expense ─────────────────────► (Indirect via cash payments)           ◄── CFO (or CFF for some IFRS)

Net income       ─────────────────────► Retained earnings ↑                    Start of CFO indirect method

Capex (in CFI)   ◄── CFO ─────────────► PP&E (gross) ↑

Acquisitions     ─────────────────────► Goodwill + intangibles + acquired assets ↑   CFI

Debt issuance    ◄── CFF ─────────────► Debt ↑

Debt repayment   ◄── CFF ─────────────► Debt ↓

Buybacks         ◄── CFF ─────────────► Treasury stock ↑

Dividends paid   ◄── CFF ─────────────► Retained earnings ↓

Stock issuance   ◄── CFF ─────────────► Common stock + APIC ↑

End-of-period cash    ◄── Net change in cash    ──────────► Cash on balance sheet
```

---

## 2. The "everything balances" loop

Retained earnings is the central accumulator:

```
RE (end)  =  RE (beginning)  +  Net income  −  Dividends paid
```

If you start with net income on the cash flow statement (indirect method), trace it back to retained earnings, dividend payments to CFF, equity to balance sheet, and ending cash to the balance sheet's cash line — every dollar should reconcile.

This is what makes a 3-statement model "balance". If your model doesn't balance, you've made an error somewhere — usually in working capital changes or a forgotten non-cash item.

---

## 3. Walking $1 of revenue through one year — a worked example

Imagine a simple business. Beginning balance sheet:
- Cash: $50
- Receivables: $0
- Inventory: $20
- PP&E (net): $100
- Total assets: $170
- Debt: $50
- Equity (common + RE): $120
- Total L+E: $170

During the year:
- Sells $1,000 of product on credit (revenue $1,000)
- COGS is $400 (inventory drawn down, then replenished via purchases on credit)
- Collects $900 of cash from customers; $100 stays as receivable
- Buys $400 of inventory from suppliers on credit ($300 paid in cash, $100 stays as payable)
- D&A is $20
- SG&A is $200 (paid in cash)
- Interest paid: $5 (cash)
- Taxes paid: $80 (cash)
- Capex: $30
- Pays $40 dividends

### Income statement
```
Revenue                 1,000
COGS                     (400)
Gross profit              600
SG&A                     (200)
D&A                       (20)
EBIT                      380
Interest                   (5)
Pretax                    375
Tax (@22% approx)         (83)   *(let's say $80 cash + $3 deferred for round numbers)*
Net income                292
```

### Cash flow statement (CFO)
```
Net income                                          292
+ D&A                                                20
+ Deferred taxes                                      3
+ Increase in payables                              100
- Increase in receivables                          (100)
- Increase in inventory*                              0    (drew down $400 of beginning inv, bought $400 — net 0)
CFO                                                 315

CFI
Capex                                               (30)
CFI                                                 (30)

CFF
Dividends                                           (40)
CFF                                                 (40)

Net change in cash                                  245
Beginning cash                                       50
Ending cash                                         295
```

### Ending balance sheet
```
Cash                            295   (= 50 + 245 net change in cash)
Receivables                     100   (= 0 + 100 increase)
Inventory                        20   (= 20 unchanged — bought $400, used $400)
PP&E (net)                      110   (= 100 + 30 capex - 20 depreciation)
Total assets                    525

Payables                        100   (= 0 + 100 increase)
Debt                             50   (unchanged)
Total liabilities               150

Common + APIC                    50   (unchanged — no stock issuance)
Retained earnings               325   (= 70 beginning + 292 NI - 40 dividends, assume beginning RE = 70 to make initial equity = 120)
Stockholders' equity            375

Total L+E                       525    ✓ matches total assets
```

The balance sheet balances. The cash on the balance sheet ties to the cash flow statement. Every dollar is accounted for.

**This is the discipline you need.** When you hand-build Costco's 3-statement model in Project A, this is the level of mechanical rigor required.

---

## 4. Common linkage mistakes that don't balance

1. **Forgetting to update PP&E:** Capex ↑ PP&E gross. Depreciation ↑ accumulated depreciation. Net PP&E = Gross − Accumulated.

2. **Forgetting that SBC creates new shares:** SBC is expensed on the IS, added back on the CFS, but it also increases shares outstanding. If you're modeling EPS, the share count change matters.

3. **Treating change in WC as a balance instead of a delta:** CFS shows the CHANGE in receivables, not the balance. If receivables went from $50 to $100, the CFS shows −$50.

4. **Double-counting capex and D&A:** Capex is in CFI. D&A is an income statement expense (non-cash). They are NOT both subtracted from CFO. D&A is added back to CFO; capex is in CFI.

5. **Forgetting tax effects of items:** Many adjustments (deferred taxes, NOL utilization, etc.) flow through complex tax accounting. For your simple models, use effective tax rate; for serious models, model deferred taxes carefully.

---

## 5. Linkage as a fraud-detection tool

Some patterns that "balance" in an aggregate sense but signal manipulation:

- **Earnings up, CFO flat or down for multiple years**: accrual quality is deteriorating. NI is being boosted by non-cash items (receivables, inventory, deferred items).

- **Receivables ↑ much faster than revenue**: the revenue you're booking isn't being collected. Either customers can't pay or the revenue is questionable.

- **CFO inflated by working capital "improvements"**: payables stretched aggressively, customer prepayments pushed. CFO this period was borrowed from future periods.

- **CFI looks small but acquisitions are large**: maybe acquisitions paid in stock — but that's still an economic outflow (dilution), just one not visible in CFI.

- **CFF positive year after year with falling cash**: company is funding losses via debt/equity issuance. Not sustainable.

---

## 6. Building a simple forward 3-statement model

The skill you'll need for valuation: project the three statements 5–10 years forward.

The basic algorithm:
1. **Revenue:** assume a growth rate per year
2. **Operating margin:** assume a path (often: current → terminal in N years)
3. **Operating income** flows from those
4. **Interest expense:** function of average debt balance
5. **Tax:** apply effective rate
6. **Net income** flows from those
7. **Working capital:** assume WC/Revenue stays in a band; compute change
8. **Capex:** assume Capex/Revenue (often around D&A/Revenue for mature, higher for growth)
9. **D&A:** function of beginning PP&E + growth capex
10. **CFO = NI + D&A + ΔWC adjustments**
11. **CFI = -Capex**
12. **CFF = -Dividends - Buybacks + Net borrowing** (your assumed capital allocation)
13. **End cash:** Beginning + CFO + CFI + CFF
14. **Balance sheet:** roll forward each asset / liability / equity account
15. **Verify the BS balances and ending cash matches**

This is what Project A builds for Costco for one year. Phase 4 will extend this to 10 years for DCF.

---

## Exercises

1. Hand-roll the worked example above with $50 more revenue (so $1,050 instead of $1,000), holding all other operating ratios constant. Verify the balance sheet still balances.

2. Look at a real 10-K's CFS and trace 3 of the non-cash add-backs back to the income statement and to a balance sheet account. Confirm the linkages.

3. Find a company that disclosed a restatement. Read the explanation of what changed. Which linkages did the restatement touch? (Hint: most restatements touch revenue → receivables and impairment → goodwill.)

## Student notes

_(Notes.)_

---

## Self-check

- [ ] I can name the 10+ core linkages between the three statements
- [ ] I can hand-build a balancing 3-statement model for one period
- [ ] I understand why a balanced model is a *check*, not a *confirmation*
- [ ] I can recognize 3 specific manipulation patterns by looking at all 3 statements together

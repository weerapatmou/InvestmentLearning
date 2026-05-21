# Chapter 0.1 — How US Equity Markets Actually Work

> *"There is no such thing as an efficient market in the absolute. There are only markets that are more or less efficient at incorporating different kinds of information."* — Andrew Lo

## Why this chapter matters

Most retail investors place a market order without understanding what happens in the 200 milliseconds between "click Buy" and "Filled". That gap is where slippage, payment for order flow, market-maker spreads, and (rarely) clear mispricing live. You don't need to become a market microstructure expert — but you should know enough that nothing in the trade lifecycle is mysterious.

---

## 1. The basic objects

### Securities
A US equity is a **share** representing fractional ownership in a public corporation. The corporation's **shares outstanding** times the share price equals **market capitalization** (the equity portion of enterprise value). When you buy a share, you become a part-owner with voting rights and a residual claim on cash flows (after debt holders are paid).

### Exchanges
A US-listed stock trades on a primary exchange (NYSE, NASDAQ) but can be matched on dozens of venues: other listed exchanges (Cboe, IEX), Alternative Trading Systems (ATSs) including dark pools, and over-the-counter (OTC) markets. **Reg NMS** (2005) mandates that orders must execute at the best displayed price across all protected venues — the **National Best Bid and Offer (NBBO)**.

### Indices
Indices are statistical baskets. The **S&P 500** is market-cap weighted (Apple weighs ~7%, a small-cap weighs <0.1%). The **Dow Jones Industrial Average** is price-weighted (a quirky legacy). The **Russell 2000** covers small caps. The **NASDAQ-100** is tech-heavy. ETFs (SPY, QQQ, IWM) provide cheap exposure to these indices — they're how most "passive investors" buy the market.

You already invest in ETFs. The key thing to internalize for the rest of this program: **picking individual stocks is making an active bet against the market's collective opinion**. That's a high bar.

### ADRs
American Depositary Receipts let foreign companies' shares trade in the US. Taiwan Semiconductor (TSM), Toyota (TM), AstraZeneca (AZN) — these are ADRs. They behave like regular US securities for the most part, with some quirks around dividend timing and FX.

---

## 2. The limit order book (LOB)

This is the heart of price discovery. Every exchange maintains a **limit order book** for each stock:

```
                      AAPL Order Book — example snapshot
   Bid Side (buyers)                       Ask Side (sellers)
   Price       Size                        Price       Size
   $190.50     1,200                       $190.51     800
   $190.49     5,400                       $190.52     2,100
   $190.48     8,000                       $190.53     4,500
   $190.47     12,000                      $190.54     7,200
   ...                                     ...
```

- **Bid** is the highest price a buyer is willing to pay; **ask** (or "offer") is the lowest a seller will accept.
- The **spread** is ask − bid. For liquid large caps it's ~$0.01; for small caps it can be much wider.
- A **market order** says "execute immediately at any price". It crosses the spread — you buy at the ask, sell at the bid.
- A **limit order** says "execute only at my price or better". It sits in the book until matched or canceled.

When a market BUY arrives, it's matched against the lowest ask(s) until filled, walking up the book if size exceeds the top level. This is **price-time priority**: at each price level, the order that arrived first gets filled first.

### Pause and answer:
If the bid is $190.50 / ask is $190.51 and you place a market BUY of 5,000 shares, what's your expected fill?

(Answer in your own words below, then check with the Professor.)

**Student answer:**

---

## 3. Market makers, payment for order flow, dark pools

### Market makers
Designated and non-designated firms that quote both bid and ask continuously, earning the spread in exchange for providing liquidity. They hedge inventory rapidly (often delta-neutral against options or futures) and run on razor-thin margins compounded by volume. Citadel Securities, Virtu, Jane Street are the dominant non-bank market makers.

### Payment for Order Flow (PFOF)
Retail brokers (Robinhood, Webull, partially Schwab) route retail market orders to market makers like Citadel, who pay the broker a small fee per share. The market maker fills the order at or inside the NBBO. This is why retail trading at these brokers is "commission-free" — the broker is monetizing the order flow itself.

Implications:
- Your market order fills are usually **inside** the displayed NBBO by a fraction of a cent — that's "price improvement" the market maker offers to win the flow.
- But your fill is *not* visible on the public tape pre-trade, which makes the displayed market less informative.
- PFOF is banned in the UK and has been politically controversial in the US.

**IBKR (Interactive Brokers)** is the broker most serious investors use partly because it doesn't rely on PFOF in the same way — IBKR Pro charges commission but you keep all the price improvement and route to specific venues.

### Dark pools
ATSs that don't display quotes pre-trade. Used by institutions to move large blocks without moving the displayed market. Roughly 35–45% of US equity volume happens off-exchange (dark pools + internalizers + ATSs combined).

---

## 4. Settlement: T+1

Trades settle on the next business day after execution (since May 2024 — previously T+2). "Settlement" means:
- The buyer's cash is transferred from the buyer's account to the seller's account
- The shares move from seller to buyer (electronically, via DTCC)

In between trade date (T) and settlement date (T+1), the buyer doesn't legally own the shares yet. Practically, your broker shows them as "settled" or "unsettled cash" — relevant for tax-lot tracking and for cash management.

**Why this matters:** if you're a Thai resident who funded your US account by wire from a Thai bank, your wire might take 1–3 business days to arrive. Plan ahead — don't try to time a trade against an inbound wire.

---

## 5. Order types you'll actually use

| Type | What it does | When to use |
|---|---|---|
| **Market** | Execute immediately at best price | Liquid large caps, urgent execution. Avoid for thin/volatile names |
| **Limit** | Execute only at your price or better | Default for thoughtful investors — protects against slippage |
| **Stop-loss** | Becomes a market order when price hits the stop | Rarely useful for long-term investors; can fire on transient flash crashes |
| **Stop-limit** | Becomes a limit order when stop hits | Safer than stop-loss but may not fill in a fast move |
| **GTC** | Good-til-canceled, persists across sessions | When you have a target buy price below current and you're patient |
| **IOC / FOK** | Immediate-or-cancel / Fill-or-kill | Rare for retail; institutional use mainly |

You will almost always use **limit orders, GTC** as a long-term investor. Market orders are fine for very liquid names ($1B+ daily volume) when execution speed matters more than the last cent.

---

## 6. Liquidity, slippage, and why size matters

Two stocks with the same market cap can have wildly different liquidity. Apple trades ~$10B/day; a smaller large cap might trade $100M/day. If you try to buy 1% of daily volume in a single order, you'll move the price — that's **market impact**. Institutional investors use **VWAP** (volume-weighted average price) or **TWAP** algorithms to slice orders over hours or days.

You as an individual with $100k portfolio will rarely move any liquid stock. But: if you ever screen into illiquid micro caps, slippage on a market order can easily be 1–3%, which kills returns.

---

## 7. After hours and pre-market

Regular session: 9:30 AM – 4:00 PM Eastern. Pre-market 4:00 AM – 9:30 AM, after-hours 4:00 PM – 8:00 PM (with declining liquidity). Earnings are usually announced AMC (after market close) or BMO (before market open). Trading in extended hours is thin and wide-spread — generally avoid unless you have a strong specific reason.

**For a Thai resident**, regular session is 8:30 PM – 3:00 AM Bangkok time (or 9:30 PM – 4:00 AM during US daylight savings). You generally do NOT need to trade during these hours — set GTC limit orders that work overnight, or trade on the weekend (Sunday US futures open).

---

## 8. The "why does any of this matter for fundamental investing?" answer

You're not going to trade based on microstructure. But:
1. **Order type discipline** saves money over a lifetime of trading.
2. **Liquidity awareness** prevents you from buying things you can't easily exit.
3. **Understanding the tape** lets you read the *behavior* of other market participants when you research a name (e.g. heavy block prints on a down day — institutional selling vs MM hedging?).
4. **It demystifies the system** so you stop overweighting magical narratives about "the market knows something".

The market knows roughly what its participants know on average. Sometimes that's a lot; sometimes it's nothing. Your job for the next 6 months is to learn how to know when "nothing" is the right answer.

---

## Exercises

1. Open your existing brokerage app (any one) and screenshot a Level 1 quote for AAPL or a stock you already own. Identify: bid, ask, spread (in $ and bps), last trade.
2. Look up "payment for order flow" disclosures for your current broker (every US broker files a quarterly Rule 606 report). Find your broker's report and note: which market maker(s) they route to, and the average payment per share.
3. Place a paper limit-order BUY for 5 shares of any S&P 500 stock at 5% below the current price, GTC. Don't actually fill it — just walk through the process and note: would this order ever fill in the next 30 days? What event would have to happen?

## Student notes

_(Use this section to take notes in your own words as you go through the chapter with the Professor.)_

---

## Self-check before the exam

- [ ] I can draw an order book from memory and explain price-time priority
- [ ] I can explain what PFOF is and why it's controversial
- [ ] I know which broker I'd use as a Thai resident and why
- [ ] I can name 4 order types and when to use each
- [ ] I know what T+1 settlement means and why it matters

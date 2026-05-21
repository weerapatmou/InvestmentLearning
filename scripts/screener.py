"""Simple value/quality screener over a list of tickers using yfinance fundamentals.

Provide a list of tickers (a watchlist file with one ticker per line) and pass thresholds.
Outputs a CSV of survivors.

CLI:
    python scripts/screener.py watchlist.txt --min-roic 0.15 --max-pe 25 --min-fcf-yield 0.04
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import yfinance as yf


def _metrics(ticker: str) -> dict:
    t = yf.Ticker(ticker.upper())
    info = t.info or {}
    fast = t.fast_info
    return {
        "ticker": ticker.upper(),
        "name": info.get("shortName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "market_cap": fast.get("market_cap") if hasattr(fast, "get") else info.get("marketCap"),
        "pe": info.get("trailingPE"),
        "pe_forward": info.get("forwardPE"),
        "ev_ebitda": info.get("enterpriseToEbitda"),
        "p_b": info.get("priceToBook"),
        "roe": info.get("returnOnEquity"),
        "roa": info.get("returnOnAssets"),
        "gross_margin": info.get("grossMargins"),
        "operating_margin": info.get("operatingMargins"),
        "fcf": info.get("freeCashflow"),
        "debt_to_equity": info.get("debtToEquity"),
        "dividend_yield": info.get("dividendYield"),
        "current_price": info.get("currentPrice") or info.get("regularMarketPrice"),
    }


def _passes(m: dict, args) -> bool:
    if args.max_pe is not None and (m.get("pe") is None or m["pe"] > args.max_pe or m["pe"] <= 0):
        return False
    if args.min_roe is not None and (m.get("roe") is None or m["roe"] < args.min_roe):
        return False
    if args.min_gross_margin is not None and (m.get("gross_margin") is None or m["gross_margin"] < args.min_gross_margin):
        return False
    if args.min_fcf_yield is not None:
        fcf, mc = m.get("fcf"), m.get("market_cap")
        if not fcf or not mc or fcf / mc < args.min_fcf_yield:
            return False
    if args.max_debt_to_equity is not None and (m.get("debt_to_equity") is None or m["debt_to_equity"] > args.max_debt_to_equity):
        return False
    return True


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("watchlist", help="Path to text file with one ticker per line")
    p.add_argument("--max-pe", type=float)
    p.add_argument("--min-roe", type=float)
    p.add_argument("--min-gross-margin", type=float)
    p.add_argument("--min-fcf-yield", type=float)
    p.add_argument("--max-debt-to-equity", type=float)
    p.add_argument("-o", "--out", default="screen_results.csv")
    args = p.parse_args(argv)

    tickers = [t.strip() for t in Path(args.watchlist).read_text().splitlines() if t.strip() and not t.startswith("#")]
    survivors = []
    for tk in tickers:
        try:
            m = _metrics(tk)
            if _passes(m, args):
                survivors.append(m)
                print(f"  ✓ {tk}")
            else:
                print(f"  · {tk} (filtered)")
        except Exception as e:
            print(f"  ! {tk} ERROR: {e}", file=sys.stderr)

    if not survivors:
        print("No survivors."); return 0
    out = Path(args.out)
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(survivors[0].keys()))
        w.writeheader()
        w.writerows(survivors)
    print(f"\nWrote {len(survivors)} survivors to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

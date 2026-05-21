"""SEC EDGAR fetcher. Pulls the latest 10-K / 10-Q / 8-K for a ticker.

The SEC requires a User-Agent header identifying you — set EDGAR_UA env var or edit USER_AGENT below.

CLI:
    python scripts/edgar.py 10-K AAPL
    python scripts/edgar.py 10-Q MSFT --count 4
    python scripts/edgar.py search COST
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import requests

USER_AGENT = os.environ.get("EDGAR_UA", "Investment Learning Project weerapat.moungsouy@accenture.com")
HEADERS = {"User-Agent": USER_AGENT, "Accept-Encoding": "gzip, deflate"}
TICKER_MAP_URL = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
CACHE = Path(__file__).parent / ".cache"
CACHE.mkdir(exist_ok=True)


def _ticker_to_cik(ticker: str) -> int:
    ticker = ticker.upper()
    cache = CACHE / "ticker_map.json"
    if not cache.exists():
        r = requests.get(TICKER_MAP_URL, headers=HEADERS, timeout=30)
        r.raise_for_status()
        cache.write_text(r.text)
    data = json.loads(cache.read_text())
    for row in data.values():
        if row["ticker"] == ticker:
            return int(row["cik_str"])
    raise SystemExit(f"Ticker not found in EDGAR ticker map: {ticker}")


def _submissions(cik: int) -> dict:
    r = requests.get(SUBMISSIONS_URL.format(cik=cik), headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def find_filings(ticker: str, form: str, count: int = 1):
    cik = _ticker_to_cik(ticker)
    subs = _submissions(cik)
    recent = subs["filings"]["recent"]
    results = []
    for i, f in enumerate(recent["form"]):
        if f.upper() == form.upper():
            acc = recent["accessionNumber"][i]
            acc_nodash = acc.replace("-", "")
            primary = recent["primaryDocument"][i]
            results.append({
                "form": f,
                "accession": acc,
                "filing_date": recent["filingDate"][i],
                "report_date": recent["reportDate"][i],
                "primary_doc": primary,
                "url": f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc_nodash}/{primary}",
                "index_url": f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik:010d}&type={form}",
            })
            if len(results) >= count:
                break
    return results


def search(ticker: str):
    cik = _ticker_to_cik(ticker)
    subs = _submissions(cik)
    print(f"CIK: {cik}  Name: {subs.get('name')}  SIC: {subs.get('sic')} {subs.get('sicDescription')}")
    print(f"Tickers: {subs.get('tickers')}  Exchange: {subs.get('exchanges')}")
    print(f"Fiscal year end: {subs.get('fiscalYearEnd')}")
    recent = subs["filings"]["recent"]
    print(f"\nLast 15 filings:")
    for i in range(min(15, len(recent["form"]))):
        print(f"  {recent['filingDate'][i]}  {recent['form'][i]:<8}  {recent['accessionNumber'][i]}  {recent['primaryDocument'][i]}")


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("command", help="10-K | 10-Q | 8-K | DEF14A | S-1 | search")
    p.add_argument("ticker")
    p.add_argument("--count", type=int, default=1)
    args = p.parse_args(argv)
    if args.command == "search":
        search(args.ticker); return 0
    rows = find_filings(args.ticker, args.command, args.count)
    if not rows:
        print(f"No {args.command} filings found for {args.ticker}", file=sys.stderr); return 1
    for r in rows:
        print(json.dumps(r, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

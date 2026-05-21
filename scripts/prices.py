"""Real-time + historical price wrapper around yfinance, with on-disk caching.

CLI:
    python scripts/prices.py quote AAPL MSFT GOOG
    python scripts/prices.py history AAPL 1y
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import yfinance as yf

CACHE_DIR = Path(__file__).parent / ".cache"
CACHE_DIR.mkdir(exist_ok=True)
QUOTE_TTL_SEC = 60 * 15  # 15-minute quote cache (free yfinance is delayed anyway)


def _cache_path(key: str) -> Path:
    return CACHE_DIR / f"{key}.json"


def get_price(ticker: str) -> float:
    """Latest available regular-market price for a ticker."""
    ticker = ticker.upper()
    cp = _cache_path(f"price-{ticker}")
    if cp.exists() and time.time() - cp.stat().st_mtime < QUOTE_TTL_SEC:
        return json.loads(cp.read_text())["price"]

    info = yf.Ticker(ticker).fast_info
    price = float(info["last_price"])
    cp.write_text(json.dumps({"price": price, "ts": time.time()}))
    return price


def get_history(ticker: str, period: str = "1y", interval: str = "1d"):
    """Pandas DataFrame of OHLCV history. period: 1d/5d/1mo/3mo/6mo/1y/2y/5y/10y/ytd/max."""
    return yf.Ticker(ticker.upper()).history(period=period, interval=interval, auto_adjust=True)


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, *args = argv
    if cmd == "quote":
        for t in args:
            try:
                print(f"{t.upper():<8} ${get_price(t):>10,.2f}")
            except Exception as e:
                print(f"{t.upper():<8} ERROR: {e}")
        return 0
    if cmd == "history":
        ticker = args[0]
        period = args[1] if len(args) > 1 else "1y"
        df = get_history(ticker, period=period)
        print(df.tail(20).to_string())
        return 0
    print(f"Unknown command: {cmd}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

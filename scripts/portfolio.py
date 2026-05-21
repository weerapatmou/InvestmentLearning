"""Paper-trading portfolio bookkeeper.

State files (in portfolio/):
  cash.json          — {"cash_usd": <float>}
  positions.json     — {"<TICKER>": {"shares": <float>, "avg_cost": <float>, "first_buy": "YYYY-MM-DD"}}
  transactions.csv   — append-only log: date,ticker,action,shares,price,fees,cash_after

CLI:
  python scripts/portfolio.py init
  python scripts/portfolio.py buy AAPL 10
  python scripts/portfolio.py sell AAPL 5
  python scripts/portfolio.py status
  python scripts/portfolio.py review        # writes monthly review .md
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import datetime
from pathlib import Path

from prices import get_price

ROOT = Path(__file__).parent.parent
PORT = ROOT / "portfolio"
CASH_FILE = PORT / "cash.json"
POS_FILE = PORT / "positions.json"
TX_FILE = PORT / "transactions.csv"
REVIEWS = PORT / "reviews"

STARTING_CASH = 100_000.0
COMMISSION = 0.0  # IBKR Lite simulation; change if you want friction


def _load(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text())


def _save(path: Path, data):
    path.write_text(json.dumps(data, indent=2))


def init():
    PORT.mkdir(parents=True, exist_ok=True)
    REVIEWS.mkdir(parents=True, exist_ok=True)
    _save(CASH_FILE, {"cash_usd": STARTING_CASH})
    _save(POS_FILE, {})
    if not TX_FILE.exists():
        with TX_FILE.open("w", newline="") as f:
            csv.writer(f).writerow(
                ["date", "ticker", "action", "shares", "price", "fees", "cash_after"]
            )
    print(f"Initialized paper portfolio with ${STARTING_CASH:,.2f} cash.")


def _append_tx(ticker: str, action: str, shares: float, price: float, fees: float, cash_after: float):
    with TX_FILE.open("a", newline="") as f:
        csv.writer(f).writerow([
            datetime.utcnow().strftime("%Y-%m-%d"),
            ticker.upper(), action, f"{shares}", f"{price:.4f}", f"{fees:.2f}", f"{cash_after:.2f}",
        ])


def buy(ticker: str, shares: float):
    ticker = ticker.upper()
    price = get_price(ticker)
    cost = shares * price + COMMISSION
    cash = _load(CASH_FILE, {"cash_usd": 0.0})["cash_usd"]
    if cost > cash:
        raise SystemExit(f"Insufficient cash: need ${cost:,.2f}, have ${cash:,.2f}")
    cash -= cost
    _save(CASH_FILE, {"cash_usd": cash})

    positions = _load(POS_FILE, {})
    pos = positions.get(ticker, {"shares": 0.0, "avg_cost": 0.0, "first_buy": None})
    new_shares = pos["shares"] + shares
    new_avg = ((pos["shares"] * pos["avg_cost"]) + (shares * price)) / new_shares
    pos.update(
        shares=new_shares,
        avg_cost=new_avg,
        first_buy=pos["first_buy"] or datetime.utcnow().strftime("%Y-%m-%d"),
    )
    positions[ticker] = pos
    _save(POS_FILE, positions)
    _append_tx(ticker, "BUY", shares, price, COMMISSION, cash)
    print(f"BUY {shares} {ticker} @ ${price:,.2f}. Cash left: ${cash:,.2f}")


def sell(ticker: str, shares: float):
    ticker = ticker.upper()
    positions = _load(POS_FILE, {})
    pos = positions.get(ticker)
    if not pos or pos["shares"] < shares:
        raise SystemExit(f"Cannot sell {shares} {ticker}: only own {pos['shares'] if pos else 0}.")
    price = get_price(ticker)
    proceeds = shares * price - COMMISSION
    cash = _load(CASH_FILE, {"cash_usd": 0.0})["cash_usd"] + proceeds
    _save(CASH_FILE, {"cash_usd": cash})

    pos["shares"] -= shares
    if pos["shares"] <= 1e-9:
        positions.pop(ticker)
    else:
        positions[ticker] = pos
    _save(POS_FILE, positions)
    _append_tx(ticker, "SELL", shares, price, COMMISSION, cash)
    print(f"SELL {shares} {ticker} @ ${price:,.2f}. Cash now: ${cash:,.2f}")


def status() -> dict:
    cash = _load(CASH_FILE, {"cash_usd": 0.0})["cash_usd"]
    positions = _load(POS_FILE, {})
    nav = cash
    rows = []
    for ticker, pos in positions.items():
        try:
            px = get_price(ticker)
        except Exception:
            px = pos["avg_cost"]
        mv = pos["shares"] * px
        unreal = (px - pos["avg_cost"]) * pos["shares"]
        nav += mv
        rows.append({
            "ticker": ticker,
            "shares": pos["shares"],
            "avg_cost": pos["avg_cost"],
            "price": px,
            "mv": mv,
            "unreal_pl": unreal,
            "first_buy": pos["first_buy"],
        })
    for r in rows:
        r["weight"] = r["mv"] / nav if nav else 0.0
    return {"cash": cash, "cash_weight": cash / nav if nav else 1.0, "nav": nav, "positions": rows}


def _print_status(s: dict):
    print(f"\nNAV: ${s['nav']:,.2f}   Cash: ${s['cash']:,.2f} ({s['cash_weight']:.1%})\n")
    print(f"{'TICKER':<8}{'SHARES':>8}{'AVG':>10}{'PX':>10}{'MV':>12}{'WEIGHT':>9}{'P&L':>12}  FIRST BUY")
    for r in s["positions"]:
        print(
            f"{r['ticker']:<8}{r['shares']:>8.2f}{r['avg_cost']:>10.2f}{r['price']:>10.2f}"
            f"{r['mv']:>12,.2f}{r['weight']:>9.1%}{r['unreal_pl']:>12,.2f}  {r['first_buy']}"
        )


def review():
    REVIEWS.mkdir(parents=True, exist_ok=True)
    s = status()
    ym = datetime.utcnow().strftime("%Y-%m")
    out = REVIEWS / f"{ym}.md"
    lines = [
        f"# Portfolio Review — {ym}\n",
        f"**NAV:** ${s['nav']:,.2f}  |  **Cash:** ${s['cash']:,.2f} ({s['cash_weight']:.1%})\n",
        "\n## Positions\n",
        "| Ticker | Shares | Avg Cost | Price | Mkt Value | Weight | Unrealized P&L | First Buy |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in s["positions"]:
        lines.append(
            f"| {r['ticker']} | {r['shares']:.2f} | ${r['avg_cost']:.2f} | ${r['price']:.2f} | "
            f"${r['mv']:,.2f} | {r['weight']:.1%} | ${r['unreal_pl']:,.2f} | {r['first_buy']} |"
        )
    lines.append("\n## Thesis-status check\n")
    for r in s["positions"]:
        lines.append(f"- [ ] {r['ticker']}: thesis intact? (review `journal/` for original buy entry and break triggers)")
    lines.append("\n## Attribution\n_Top contributors / detractors — fill in._\n")
    lines.append("\n## IPS compliance\n_To be filled by portfolio-manager agent._\n")
    lines.append("\n## What I learned this month\n_To be filled by student._\n")
    out.write_text("\n".join(lines))
    print(f"Wrote {out}")
    _print_status(s)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, *args = argv
    if cmd == "init":
        init(); return 0
    if cmd == "buy":
        buy(args[0], float(args[1])); return 0
    if cmd == "sell":
        sell(args[0], float(args[1])); return 0
    if cmd == "status":
        _print_status(status()); return 0
    if cmd == "review":
        review(); return 0
    print(f"Unknown command: {cmd}", file=sys.stderr); return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

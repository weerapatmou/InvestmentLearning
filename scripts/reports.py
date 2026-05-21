"""Generate portfolio + thesis reports as markdown.

CLI:
    python scripts/reports.py portfolio              # one-pager of current portfolio
    python scripts/reports.py thesis-index           # index of all theses in research/
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

from portfolio import status

ROOT = Path(__file__).parent.parent
RESEARCH = ROOT / "research"


def portfolio_onepager() -> str:
    s = status()
    lines = [
        f"# Portfolio One-Pager — {datetime.utcnow().strftime('%Y-%m-%d')}",
        "",
        f"**NAV:** ${s['nav']:,.2f}   **Cash:** ${s['cash']:,.2f} ({s['cash_weight']:.1%})",
        "",
        "| Ticker | Shares | Avg | Px | MV | Wt | P&L |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in s["positions"]:
        lines.append(
            f"| {r['ticker']} | {r['shares']:.2f} | ${r['avg_cost']:.2f} | ${r['price']:.2f} "
            f"| ${r['mv']:,.0f} | {r['weight']:.1%} | ${r['unreal_pl']:,.0f} |"
        )
    return "\n".join(lines)


def thesis_index() -> str:
    rows = ["# Research Index", ""]
    if not RESEARCH.exists():
        return rows[0] + "\n\n(no research yet)\n"
    for d in sorted(p for p in RESEARCH.iterdir() if p.is_dir() and not p.name.startswith("_")):
        files = sorted(f.name for f in d.glob("*.md"))
        rows.append(f"- **{d.name}** — {', '.join(files)}")
    return "\n".join(rows) + "\n"


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = argv[0]
    if cmd == "portfolio":
        print(portfolio_onepager()); return 0
    if cmd == "thesis-index":
        print(thesis_index()); return 0
    print(f"Unknown: {cmd}", file=sys.stderr); return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

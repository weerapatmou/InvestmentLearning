"""Reusable DCF model. Reads a YAML config; outputs an intrinsic value range with sensitivity.

YAML schema (see research/<ticker>/dcf.yaml):

    ticker: AAPL
    as_of_date: 2026-05-21
    currency: USD

    # Last reported FCF in $M (justify the choice — TTM, FY, owner-earnings adjusted, etc.)
    fcf_starting_m: 100000

    # Diluted share count in M (post-SBC dilution)
    shares_diluted_m: 15500

    # Net debt in $M (debt - cash - marketable securities)
    net_debt_m: -50000

    # Explicit forecast period (years)
    forecast_years: 10

    # Per-year growth assumptions — either a single number or a list
    fcf_growth_pct:
      - 8
      - 8
      - 7
      - 6
      - 5
      - 5
      - 4
      - 4
      - 3
      - 3

    # Terminal growth (perpetual)
    terminal_growth_pct: 2.5

    # Discount rate (WACC). Justify in writing.
    wacc_pct: 9.0

    # Sensitivity sweep
    sensitivity:
      wacc_pct: [7, 8, 9, 10, 11]
      terminal_growth_pct: [1.5, 2, 2.5, 3, 3.5]

CLI:
    python scripts/dcf.py research/AAPL/dcf.yaml
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml


def _series(spec, n: int) -> list[float]:
    if isinstance(spec, list):
        if len(spec) != n:
            raise ValueError(f"List length {len(spec)} != forecast_years {n}")
        return [float(x) for x in spec]
    return [float(spec)] * n


def value_per_share(cfg: dict, wacc_pct: float | None = None, terminal_growth_pct: float | None = None) -> dict:
    n = int(cfg["forecast_years"])
    g = _series(cfg["fcf_growth_pct"], n)
    wacc = (wacc_pct if wacc_pct is not None else cfg["wacc_pct"]) / 100.0
    tg = (terminal_growth_pct if terminal_growth_pct is not None else cfg["terminal_growth_pct"]) / 100.0
    fcf = float(cfg["fcf_starting_m"])

    if wacc <= tg:
        return {"error": f"WACC ({wacc:.1%}) must exceed terminal growth ({tg:.1%})"}

    pv_explicit = 0.0
    fcf_t = fcf
    fcfs = []
    for t in range(1, n + 1):
        fcf_t = fcf_t * (1 + g[t - 1] / 100.0)
        fcfs.append(fcf_t)
        pv_explicit += fcf_t / ((1 + wacc) ** t)
    tv = fcfs[-1] * (1 + tg) / (wacc - tg)
    pv_tv = tv / ((1 + wacc) ** n)
    ev = pv_explicit + pv_tv
    equity_m = ev - float(cfg["net_debt_m"])
    vps = equity_m / float(cfg["shares_diluted_m"])
    return {
        "pv_explicit_m": pv_explicit,
        "pv_tv_m": pv_tv,
        "tv_share_pct": pv_tv / ev if ev else 0.0,
        "ev_m": ev,
        "equity_m": equity_m,
        "value_per_share": vps,
    }


def sensitivity(cfg: dict):
    sens = cfg.get("sensitivity", {})
    waccs = sens.get("wacc_pct", [cfg["wacc_pct"]])
    tgs = sens.get("terminal_growth_pct", [cfg["terminal_growth_pct"]])
    table = []
    for tg in tgs:
        row = []
        for w in waccs:
            r = value_per_share(cfg, wacc_pct=w, terminal_growth_pct=tg)
            row.append(r.get("value_per_share", float("nan")))
        table.append((tg, row))
    return waccs, table


def main(argv):
    if not argv:
        print(__doc__); return 0
    cfg = yaml.safe_load(Path(argv[0]).read_text())
    base = value_per_share(cfg)
    if "error" in base:
        print("ERROR:", base["error"]); return 1
    print(f"\n=== DCF — {cfg.get('ticker')} ({cfg.get('as_of_date')}) ===")
    print(f"PV explicit period:  ${base['pv_explicit_m']:>14,.0f} M")
    print(f"PV terminal value:   ${base['pv_tv_m']:>14,.0f} M  ({base['tv_share_pct']:.0%} of EV)")
    print(f"Enterprise value:    ${base['ev_m']:>14,.0f} M")
    print(f"Equity value:        ${base['equity_m']:>14,.0f} M")
    print(f"Value per share:     ${base['value_per_share']:>14,.2f}")
    if base['tv_share_pct'] > 0.70:
        print(f"\n  ⚠  Terminal value is {base['tv_share_pct']:.0%} of EV. Be skeptical — DCF is being driven by perpetuity, not your forecast.")

    waccs, table = sensitivity(cfg)
    print(f"\n=== Sensitivity (value per share) ===")
    print(f"               WACC →")
    print(f"  TermG ↓  " + "  ".join(f"{w:>8.1f}%" for w in waccs))
    for tg, row in table:
        print(f"  {tg:>5.2f}%   " + "  ".join(f"${v:>8,.2f}" for v in row))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

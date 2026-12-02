"""THE SMH SALIENCE STRATEGY, RUN AS A PORTFOLIO over the repo's
real daily universes (paper/research/data crypto 199 series,
paper/data ETF 5 series), producing the artifacts the thesis cites:

  results.json      per-series stats, per-group portfolios, the
                    WHEN-clock forward rows scored against the
                    pre-declared kill lines (section 14.6)
  equity_curve.csv  date, combined / crypto / etf equity, drawdown
  equity_curve.svg  self-contained chart (equity + drawdown), no deps

The portfolio is the calendar-grid referee of section 16.3: each
series contributes its marked-to-market strategy return stream
(risk_fraction per open crash-zone trade), equal-weighted across
series, compounded. The WHEN sleeve takes no directional position on
price-only data; its edge is scored, not traded, here.

Every number is design-sample/in-sample on the repo's own data; the
forward calibration record remains the test that matters.

Usage:
    python3 smh_salience_portfolio.py --out ../paper/research/smh_strategy
"""
import argparse
import csv
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from smh_salience_strategy import (HORIZON_BARS, RISK_FRACTION, WARMUP,
                                   first_significant_week, run_backtest,
                                   score_forward, sigma_series, state_series,
                                   weekly_sigma, measured_when_inputs,
                                   decide_when)

REPO = Path(__file__).resolve().parent.parent
CRYPTO_DIR = REPO / "paper" / "research" / "data"
ETF_DIR = REPO / "paper" / "data"
MIN_BARS = 100   # include every collected series, however short; full history

COMMODITIES = {"CLF", "GCF", "HGF", "SIF"}
INDEXES = {"BVSP", "DJI", "FTSE", "GDAXI", "GSPC", "HSI", "IXIC", "KS11",
           "N225", "NSEI", "RUT", "STOXX50E", "TWII", "ZCF"}
ETFS = {"SPY", "QQQ", "IWM", "XLE", "XLF"}
MAJORS = {"BTCUSD", "ETHUSD", "BNBUSD", "SOLUSD", "XRPUSD", "ADAUSD",
          "DOGEUSD", "AVAXUSD", "DOTUSD", "LTCUSD", "LINKUSD", "MATICUSD"}
COST_GRID = (0.0, 0.0005, 0.001, 0.002, 0.005)  # per-trade cost drag, return units


def classify(name):
    """Asset class from the symbol."""
    if name in ETFS:
        return "etf"
    if name in COMMODITIES:
        return "commodity"
    if name in INDEXES:
        return "index"
    if name.lower().endswith(("usd", "usdt")):
        return "crypto"
    return "other"


def load_series(data_dir: Path):
    """(name, dates, closes) for every CSV with enough history."""
    out = []
    for f in sorted(data_dir.glob("*.csv")):
        with open(f, newline="") as fh:
            rows = list(csv.DictReader(fh))
        if len(rows) < MIN_BARS:
            continue
        dates = [r["date"] for r in rows]
        closes = [float(r["close"]) for r in rows]
        if any(c <= 0 for c in closes):
            continue
        out.append((f.stem.upper(), dates, closes))
    return out


def daily_return_stream(closes, trades, risk_fraction, cost=0.0):
    """The marked-to-market strategy return at every bar: while a
    crash-zone trade is open (entry_bar, exit_bar_actual], the sleeve
    earns risk_fraction times the daily close-to-close return; the
    per-trade cost drag lands on the exit bar."""
    ret = [0.0] * len(closes)
    for tr in trades:
        e, x = tr["entry_bar"], min(tr["exit_bar_actual"], len(closes) - 1)
        for t in range(e + 1, x + 1):
            ret[t] += risk_fraction * (closes[t] / closes[t - 1] - 1.0)
        ret[x] -= risk_fraction * cost
    return ret


def compound(streams):
    """Equal-weight calendar-grid compounding across series, aligned
    by date (a series contributes from its first bar; the daily sleeve
    return is the mean over the series present that day). Each stream
    is (name, dates, returns)."""
    by_date = {}
    for name, sdates, rets in streams:
        for i, d in enumerate(sdates[:len(rets)]):
            by_date.setdefault(d, []).append(rets[i])
    all_dates = sorted(by_date)
    equity = [1.0]
    dd = [0.0]
    peak = 1.0
    for d in all_dates[1:]:
        daily = sum(by_date[d]) / len(by_date[d])
        equity.append(equity[-1] * (1.0 + daily))
        peak = max(peak, equity[-1])
        dd.append((peak - equity[-1]) / peak)
    return equity, dd, all_dates


def portfolio_stats(equity, n_bars):
    years = n_bars / 252.0
    total = equity[-1] - 1.0
    peak = equity[0]
    max_dd = 0.0
    for e in equity:
        peak = max(peak, e)
        max_dd = max(max_dd, (peak - e) / peak)
    daily = [equity[t] / equity[t - 1] - 1.0 for t in range(1, len(equity))]
    mean = sum(daily) / len(daily) if daily else 0.0
    var = sum((d - mean) ** 2 for d in daily) / (len(daily) - 1) if len(daily) > 1 else 0.0
    sharpe = (mean / math.sqrt(var) * math.sqrt(252.0)) if var > 0 else None
    return {"total_return": round(total, 4),
            "cagr": round((equity[-1] ** (1.0 / years) - 1.0), 4) if years > 0 else None,
            "max_drawdown": round(max_dd, 4),
            "sharpe": round(sharpe, 3) if sharpe is not None else None,
            "n_bars": n_bars}


def when_forward_rows(series_list):
    """One scored row per compression cross across the universe,
    ordered CHRONOLOGICALLY by the arm's date (the kill-line
    checkpoints are defined over forward rows in time order):
    1 = a significant week (|r1| >= 2.5 sigma_w at entry) arrived
    within the 12-week armed window, 0 = quiet window. IN-SAMPLE on
    the design universe - flagged, not forward validation."""
    armed = []
    for name, dates, closes in series_list:
        logc = [math.log(c) for c in closes]
        sig = sigma_series(logc)
        states = state_series(sig)
        for t in range(WARMUP + 1, len(closes) - HORIZON_BARS):
            if states[t] == 0 and states[t - 1] > 0:
                armed.append((dates[t],
                              1 if first_significant_week(logc, sig[t], t)
                              is not None else 0))
    armed.sort(key=lambda r: r[0])
    rows = [r[1] for r in armed]
    return rows, len(rows), armed[0][0] if armed else None, armed[-1][0] if armed else None


def svg_chart(equity, dd, dates, path, title):
    """Self-contained SVG: equity (top) and drawdown (bottom)."""
    w, h, pad = 960, 300, 40
    n = len(equity)

    def pts(vals, top, height, vmin, vmax):
        return " ".join(
            f"{pad + (w - 2 * pad) * i / (n - 1):.1f},"
            f"{top + height - (height * (v - vmin) / (vmax - vmin)):.1f}"
            for i, v in enumerate(vals))

    emin, emax = min(equity), max(equity)
    dmin = min(min(dd), -0.0001)
    body = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h * 2 + 60}" font-family="monospace" font-size="11">',
        f'<text x="{pad}" y="20" font-size="14">{title}</text>',
        f'<rect x="{pad}" y="{pad}" width="{w - 2 * pad}" height="{h}" fill="#0b0e14" stroke="#333"/>',
        f'<polyline points="{pts(equity, pad, h, emin, emax)}" fill="none" stroke="#4da3ff" stroke-width="1.5"/>',
        f'<text x="{pad + 4}" y="{pad + 14}" fill="#9ab">equity {emin:.2f} .. {emax:.2f}</text>',
        f'<text x="{pad}" y="{pad + h + 16}" fill="#9ab">{dates[0]} .. {dates[-1]}</text>',
        f'<rect x="{pad}" y="{h + 70}" width="{w - 2 * pad}" height="{h}" fill="#0b0e14" stroke="#333"/>',
        f'<polyline points="{pts([(-d) for d in dd], h + 70, h, 0.0, -dmin)}" fill="none" stroke="#ff6b6b" stroke-width="1.5"/>',
        f'<text x="{pad + 4}" y="{h + 84}" fill="#9ab">drawdown (max {min(dd) * 100:.1f}%)</text>',
        '</svg>',
    ]
    Path(path).write_text("\n".join(body))


def _f(x):
    return "" if x is None else f"{x:.6f}"


def class_summary(rows):
    """Per asset-class rollup of the per-asset solo books."""
    out = {}
    for r in rows:
        c = out.setdefault(r["class"], {"assets": 0, "trades": 0,
                                        "pos_total": 0, "pos_median": 0,
                                        "med_of_medians": []})
        c["assets"] += 1
        c["trades"] += r["n_trades"]
        if r["total_return"] is not None and r["total_return"] > 0:
            c["pos_total"] += 1
        if r["median_trade_return"] is not None:
            c["med_of_medians"].append(r["median_trade_return"])
            if r["median_trade_return"] > 0:
                c["pos_median"] += 1
    for c in out.values():
        meds = sorted(c.pop("med_of_medians"))
        c["pct_positive_total"] = round(c["pos_total"] / c["assets"], 4)
        c["pct_positive_median"] = round(c["pos_median"] / c["assets"], 4)
        c["median_of_medians"] = round(meds[len(meds) // 2], 6) if meds else None
    return out


def run(out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    crypto = load_series(CRYPTO_DIR)
    etf = load_series(ETF_DIR)

    seen = {}
    for name, dates, closes in crypto + etf:
        seen.setdefault(name, (dates, closes))

    per_asset_rows = []
    by_name = {}
    for name, (dates, closes) in seen.items():
        res = run_backtest(closes, when_inputs=measured_when_inputs())
        by_name[name] = (dates, closes, res)
        per_asset_rows.append({
            "asset": name, "class": classify(name),
            "bars": len(closes),
            "n_trades": res["stats"]["n_trades"],
            "median_trade_return": res["stats"]["median_trade_return"],
            "pct_positive": res["stats"]["pct_positive"],
            "total_return": res["stats"]["total_return"],
            "cagr": res["stats"]["cagr"],
            "max_drawdown": res["stats"]["max_drawdown"],
            "n_when_arms": len(res["when_decisions"])})

    def stream_of(name):
        dates, closes, res = by_name[name]
        return (name, dates, daily_return_stream(closes, res["trades"],
                                                  RISK_FRACTION))

    classes = {}
    for r in per_asset_rows:
        classes.setdefault(r["class"], []).append(r["asset"])
    groups = {c: [stream_of(n) for n in names]
              for c, names in classes.items()}
    groups["crypto_dir"] = [stream_of(n) for n, _, _ in crypto]
    groups["etf"] = [stream_of(n) for n, _, _ in etf]
    groups["anchored"] = [stream_of(r["asset"]) for r in per_asset_rows
                          if r["class"] != "crypto"]
    groups["majors"] = [stream_of(n) for n in seen if n in MAJORS]
    groups["combined"] = [stream_of(n) for n in seen]

    portfolios = {}
    curves = {}
    for gname, st in groups.items():
        equity, dd, dates = compound(st)
        portfolios[gname] = portfolio_stats(equity, len(dates))
        curves[gname] = (equity, dd, dates)

    cost_sensitivity = {}
    for gname in ("anchored", "combined", "majors"):
        cost_sensitivity[gname] = {}
        for cost in COST_GRID:
            st = [(n, d, daily_return_stream(by_name[n][1], by_name[n][2]["trades"],
                                             RISK_FRACTION, cost))
                  for n, d, _ in groups[gname]]
            eq, _, dates = compound(st)
            s = portfolio_stats(eq, len(dates))
            cost_sensitivity[gname][f"cost_{cost}"] = {
                "total_return": s["total_return"], "sharpe": s["sharpe"],
                "max_drawdown": s["max_drawdown"]}

    rows, arms, first_arm, last_arm = when_forward_rows(crypto + etf)
    kill = score_forward(rows)
    w1 = decide_when(measured_when_inputs())

    results = {
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "caveat": "in-sample on the repo's design universe (2021-11-12 onward); "
                  "design-sample findings - the forward calibration record "
                  "remains the test that matters",
        "universe": {"crypto_series": len(crypto), "etf_series": len(etf)},
        "risk_fraction_per_trade": RISK_FRACTION,
        "portfolios": portfolios,
        "when_clock": {"arms": arms, "forward_rows": len(rows),
                       "events": sum(rows),
                       "in_sample_event_rate": round(sum(rows) / len(rows), 4) if rows else None,
                       "arm_window": [first_arm, last_arm],
                       "kill_line_verdict_chronological": kill,
                       "note": "rows ordered by arm date; in-sample scoring "
                               "is not the pre-registered forward test"},
        "w1_decision_on_measured_inputs": w1,
        "per_asset_classes": class_summary(per_asset_rows),
        "cost_sensitivity": cost_sensitivity,
        "majors": sorted(n for n in seen if n in MAJORS),
    }
    (out_dir / "results.json").write_text(json.dumps(results, indent=2, default=str))

    per_asset_rows.sort(key=lambda r: (r["class"], r["asset"]))
    with open(out_dir / "per_asset_results.csv", "w", newline="") as fh:
        wcsv = csv.writer(fh)
        wcsv.writerow(["asset", "class", "bars", "n_trades",
                       "median_trade_return", "pct_positive",
                       "total_return", "cagr", "max_drawdown", "n_when_arms"])
        for r in per_asset_rows:
            wcsv.writerow([r["asset"], r["class"], r["bars"], r["n_trades"],
                           _f(r["median_trade_return"]), _f(r["pct_positive"]),
                           _f(r["total_return"]), _f(r["cagr"]),
                           _f(r["max_drawdown"]), r["n_when_arms"]])

    ranked = sorted(per_asset_rows,
                    key=lambda r: (r["total_return"] is not None,
                                   r["total_return"] or 0.0), reverse=True)
    with open(out_dir / "top500_results.csv", "w", newline="") as fh:
        wcsv = csv.writer(fh)
        wcsv.writerow(["rank", "asset", "class", "bars", "n_trades",
                       "median_trade_return", "pct_positive",
                       "total_return", "cagr", "max_drawdown"])
        for i, r in enumerate(ranked[:500], 1):
            wcsv.writerow([i, r["asset"], r["class"], r["bars"], r["n_trades"],
                           _f(r["median_trade_return"]), _f(r["pct_positive"]),
                           _f(r["total_return"]), _f(r["cagr"]),
                           _f(r["max_drawdown"])])

    with open(out_dir / "monthly_returns.csv", "w", newline="") as fh:
        wcsv = csv.writer(fh)
        wcsv.writerow(["month", "combined_return", "anchored_return",
                       "combined_equity", "anchored_equity"])
        eq_c2, _, dates_c2 = curves["combined"]
        eq_a2, _, dates_a2 = curves["anchored"]
        by_month_c, by_month_a = {}, {}
        for i, d in enumerate(dates_c2):
            by_month_c.setdefault(d[:7], []).append(eq_c2[i])
        for i, d in enumerate(dates_a2):
            by_month_a.setdefault(d[:7], []).append(eq_a2[i])
        for m in sorted(set(by_month_c) | set(by_month_a)):
            rc = (by_month_c[m][-1] / by_month_c[m][0] - 1.0) if m in by_month_c else None
            ra = (by_month_a[m][-1] / by_month_a[m][0] - 1.0) if m in by_month_a else None
            ec = by_month_c[m][-1] if m in by_month_c else None
            ea = by_month_a[m][-1] if m in by_month_a else None
            wcsv.writerow([m, _f(rc), _f(ra), _f(ec), _f(ea)])

    eq_c, dd_c, dates_c = curves["combined"]
    eq_k, dd_k, dates_k = curves["crypto"]
    eq_e, dd_e, dates_e = curves["etf"]
    k_map = dict(zip(dates_k, eq_k))
    e_map = dict(zip(dates_e, eq_e))
    with open(out_dir / "equity_curve.csv", "w", newline="") as fh:
        wcsv = csv.writer(fh)
        wcsv.writerow(["date", "combined_equity", "crypto_equity", "etf_equity",
                       "combined_drawdown"])
        for i, d in enumerate(dates_c):
            wcsv.writerow([d, f"{eq_c[i]:.6f}",
                           f"{k_map.get(d, '')}", f"{e_map.get(d, '')}",
                           f"{dd_c[i]:.6f}"])
    svg_chart(eq_c, dd_c, dates_c, out_dir / "equity_curve.svg",
              "SMH salience strategy - combined equal-weight equity (crash-zone sleeve)")
    svg_chart(eq_k, dd_k, dates_c, out_dir / "equity_curve_crypto.svg",
              "SMH salience strategy - crypto class sleeve")
    svg_chart(eq_e, dd_e, dates_c, out_dir / "equity_curve_etf.svg",
              "SMH salience strategy - ETF sleeve (SPY QQQ IWM XLE XLF)")
    eq_a, dd_a, _ = curves["anchored"]
    svg_chart(eq_a, dd_a, dates_c, out_dir / "equity_curve_anchored.svg",
              "SMH salience strategy - anchored-only book (index+etf+commodity+other, no crypto)")
    eq_i, dd_i, _ = curves.get("index", ([1.0], [0.0], dates_c))
    svg_chart(eq_i, dd_i, dates_c, out_dir / "equity_curve_index.svg",
              "SMH salience strategy - index class sleeve")
    eq_m, dd_m, _ = curves.get("majors", ([1.0], [0.0], dates_c))
    svg_chart(eq_m, dd_m, dates_c, out_dir / "equity_curve_majors.svg",
              "SMH salience strategy - majors-only crypto sleeve")
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path,
                    default=REPO / "paper" / "research" / "smh_strategy")
    args = ap.parse_args(argv)
    res = run(args.out)
    print(json.dumps({"portfolios": res["portfolios"],
                      "when_clock": res["when_clock"]}, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())

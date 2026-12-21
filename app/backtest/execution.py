from __future__ import annotations


def simulate_long_trade(entry_price: float, stop_price: float, target_price: float,
                        bars: list[dict], slippage_bps: float = 20.0,
                        commission_per_share: float = 0.0,
                        max_hold_bars: int = 240) -> dict:
    """Conservative OHLC simulator. If stop and target touch in one bar, assume stop first.

    Each bar requires high, low, close, timestamp. Entry occurs at entry_price before bars.
    This is a first-pass model, not a substitute for quote/trade-level execution replay.
    """
    if entry_price <= 0 or not (0 < stop_price < entry_price < target_price):
        raise ValueError("Expected 0 < stop < entry < target")
    slip = slippage_bps / 10_000.0
    entry_fill = entry_price * (1 + slip)
    exit_fill = None
    exit_reason = "max_hold"
    exit_time = None
    for bar in bars[:max_hold_bars]:
        high, low = float(bar["high"]), float(bar["low"])
        if low <= stop_price:
            exit_fill = stop_price * (1 - slip)
            exit_reason = "stop"
        elif high >= target_price:
            exit_fill = target_price * (1 - slip)
            exit_reason = "target"
        if exit_fill is not None:
            exit_time = bar.get("timestamp")
            break
    if exit_fill is None:
        if not bars:
            return {"status": "no_exit_data", "entry_fill": entry_fill}
        last = bars[min(len(bars), max_hold_bars) - 1]
        exit_fill = float(last["close"]) * (1 - slip)
        exit_time = last.get("timestamp")
    gross_per_share = exit_fill - entry_fill
    net_per_share = gross_per_share - 2 * commission_per_share
    return {
        "status": "closed", "entry_fill": entry_fill, "exit_fill": exit_fill,
        "exit_reason": exit_reason, "exit_time": exit_time,
        "gross_return_pct": (exit_fill / entry_fill - 1) * 100,
        "net_pnl_per_share": net_per_share,
        "slippage_bps_each_side": slippage_bps,
    }

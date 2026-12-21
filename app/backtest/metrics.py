from __future__ import annotations

import math
from typing import Iterable


def summarize_trades(trades: Iterable[dict], starting_capital: float = 25_000.0) -> dict:
    rows = list(trades)
    pnl = [float(t.get("net_pnl", 0.0)) for t in rows]
    wins = [x for x in pnl if x > 0]
    losses = [x for x in pnl if x < 0]
    gross_profit = sum(wins)
    gross_loss = abs(sum(losses))
    equity = starting_capital
    peak = equity
    max_drawdown = 0.0
    for value in pnl:
        equity += value
        peak = max(peak, equity)
        if peak > 0:
            max_drawdown = max(max_drawdown, (peak - equity) / peak)
    count = len(pnl)
    return {
        "trade_count": count,
        "win_rate": len(wins) / count if count else 0.0,
        "gross_profit": gross_profit,
        "gross_loss": gross_loss,
        "net_pnl": sum(pnl),
        "average_trade": sum(pnl) / count if count else 0.0,
        "profit_factor": gross_profit / gross_loss if gross_loss else (math.inf if gross_profit else 0.0),
        "max_drawdown_pct": max_drawdown * 100,
        "ending_equity": starting_capital + sum(pnl),
    }

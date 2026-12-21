import pytest

from app.backtest.execution import simulate_long_trade
from app.backtest.metrics import summarize_trades
from app.backtest.config import BacktestConfig


def test_stop_wins_when_stop_and_target_touch_same_bar():
    result = simulate_long_trade(
        10.0, 9.5, 11.0,
        [{"timestamp": "2025-01-02T14:35:00Z", "high": 11.2, "low": 9.4, "close": 10.1}],
        slippage_bps=0,
    )
    assert result["exit_reason"] == "stop"
    assert result["exit_fill"] == 9.5


def test_target_exit():
    result = simulate_long_trade(
        10.0, 9.5, 11.0,
        [{"timestamp": "2025-01-02T14:35:00Z", "high": 11.2, "low": 9.8, "close": 11.1}],
        slippage_bps=0,
    )
    assert result["exit_reason"] == "target"
    assert result["exit_fill"] == 11.0


def test_trade_metrics():
    summary = summarize_trades(
        [{"net_pnl": 100}, {"net_pnl": -50}, {"net_pnl": 25}],
        starting_capital=1000,
    )
    assert summary["trade_count"] == 3
    assert summary["net_pnl"] == 75
    assert summary["win_rate"] == pytest.approx(2 / 3)


def test_default_config_validates():
    BacktestConfig().validate()

from dataclasses import dataclass


@dataclass(frozen=True)
class BacktestConfig:
    """Initial PTR-style research defaults; these are hypotheses, not validated rules."""
    min_price: float = 1.0
    max_price: float = 15.0
    preferred_max_float: int = 20_000_000
    min_relative_volume: float = 5.0
    entry_start: str = "04:00"
    entry_end: str = "11:00"
    timezone: str = "America/New_York"
    stop_loss_pct: float = 0.05
    take_profit_pct: float = 0.10
    max_hold_minutes: int = 240
    slippage_bps: float = 20.0
    commission_per_share: float = 0.0
    starting_capital: float = 25_000.0
    risk_per_trade_pct: float = 0.01

    def validate(self) -> None:
        if not (0 < self.min_price < self.max_price):
            raise ValueError("Require 0 < min_price < max_price")
        if self.preferred_max_float <= 0 or self.min_relative_volume <= 0:
            raise ValueError("Float and relative-volume thresholds must be positive")
        if not (0 < self.stop_loss_pct < 1 and 0 < self.take_profit_pct < 5):
            raise ValueError("Invalid stop-loss or take-profit percentage")
        if self.max_hold_minutes <= 0 or self.starting_capital <= 0:
            raise ValueError("Holding period and starting capital must be positive")
        if self.slippage_bps < 0 or self.commission_per_share < 0:
            raise ValueError("Execution costs cannot be negative")

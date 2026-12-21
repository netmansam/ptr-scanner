# PTR historical backtesting (isolated)

This package is deliberately separate from `app/services` and does not change the live scanner.

## Research rules

Initial hypotheses only: $1-$15 share price; float preferably below 20M; relative volume at least 5x; news catalyst; premarket/early-session momentum; VWAP and breakout confirmation. These must be reconciled with the user's original PTR/Jan trade evidence before treating them as the definitive strategy.

## Data integrity requirements

- Use only data available at the simulated decision timestamp (point-in-time).
- Preserve delisted symbols and historical ticker mappings where the provider supports them.
- Record the data feed, retrieval time, adjustment mode, and source for every dataset.
- Keep raw bars for execution reconstruction; do not use dividend/split-adjusted prices as historical fill prices without explicit corporate-action handling.
- Do not treat IEX-only data as consolidated US market data. Alpaca documents IEX as a single exchange representing roughly 2.5% of US volume; SIP covers all US exchanges and requires an appropriate subscription. See https://docs.alpaca.markets/us/docs/historical-stock-data-1.
- Alpaca's multi-symbol bars endpoint paginates across the total result count, not per symbol. Always follow `next_page_token`: https://docs.alpaca.markets/us/reference/stockbars.

## First milestone

1. Verify provider entitlement using a small test request (one liquid symbol and one thinly traded symbol, 5-minute bars, regular + extended hours).
2. Validate timestamp timezone, missing intervals, feed, and page-token handling.
3. Store immutable raw data in partitioned Parquet; store metadata and trade records in MySQL.
4. Build point-in-time feature generation and signal generation only after the data audit.
5. Run out-of-sample tests and sensitivity analysis for spreads, slippage, stops, and targets.

## Current limitations

The initial execution simulator is OHLC-based. It assumes the stop executes before the target when both are touched in the same bar, a conservative ambiguity rule. It is not a full order-book or quote-level simulator. No performance claim should be made from it until validated against higher-resolution quotes/trades and actual strategy rules.

# Module: market-generator
## Purpose
Generate realistic cryptocurrency market data (prices, volumes) for a set of crypto pairs (BTC/USDT, ETH/USDT, SOL/USDT, XRP/USDT, DOGE/USDT). Provide API endpoints to retrieve this data.

## Responsibilities
- Generate price and volume history with realistic daily variations.
- Provide order book data (bids/asks) with dynamic levels.
- Integrate with the main API to serve market data.

## Dependencies
- None (pure data generation).

## Interface Contracts
- Input: `pair` (string) and optional `days` (int, default 7).
- Output: JSON with `pair`, `price_history` (list of `{price, timestamp, volume}`), `volume_history` (list of volumes).

## Acceptance Criteria
- [ ] API `/api/market/<pair>` returns valid JSON for any listed pair.
- [ ] Data is realistic (price changes within ±5% daily, volume variations ±10%).
- [ ] Order book generated with consistent bid/ask spreads.
- [ ] Unit tests cover edge cases (new pair, zero days, etc.).
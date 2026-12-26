# Module: trading-ui
## Purpose
Provide the responsive front-end for the crypto trading platform. Renders market data, order books, transactions, and wallet connect form.

## Responsibilities
- Display market prices, order book, transaction history.
- Handle wallet connect form and user interactions.
- Ensure smooth UI/UX with dark/light theme and responsive design.

## Dependencies
- market-generator (for data display)

## Interface Contracts
- Input: API responses from `/api/market/<pair>`, `/api/orderbook/<pair>`, `/api/transactions`.
- Output: Rendered HTML/CSS/JS.

## Acceptance Criteria
- [ ] UI loads without errors.
- [ ] Tables render correctly.
- [ ] Theme adapts to user's system preference.
- [ ] Wallet connect form accepts input without external API calls.
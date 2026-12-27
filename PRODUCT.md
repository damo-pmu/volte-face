# Product Vision & Functional Specification — Volte-Face

## 1. Overview & Positioning

Volte-Face is a high-fidelity cryptocurrency trading and market-data aggregation prototype designed for research, UX benchmarking, and security telemetry evaluation. It delivers an institutional-grade Web3 trading experience backed by a deterministic, high-throughput market simulation engine.

## 2. Core Functional Pillars

### 2.1 Trading Interface & Web3 UX
- High-End Trading Terminal: Low-latency responsive interface featuring interactive depth charts, live order books, trade history feeds, and portfolio analytics.
- Non-Custodial Wallet Connectors (Simulation Mode): Full front-end integration for standard Web3 providers (MetaMask, WalletConnect, Phantom) supporting session handshake, address display, and signature request flows.
- Engagement & Product Modules:
    - VIP Staking & Yield Vaults: Simulated tiered yield programs and lock-up calculators.
    - Programmatic Trading API: Self-service mock API key generation portal and sandbox endpoints for automated strategies.
    - Referral & Account Tiers: Interactive onboarding, tier progression, and support ticket workflows.

### 2.2 Synthetic Market-Data & Liquidity Engine
- Realistic Order Book Generation: Continuous generation of coherent bid/ask spreads, market depth, and order matching dynamics across major crypto pairs.
- Historical & Whale Activity Simulation: Seeded transaction histories, realistic wallet balances, and market alert feeds to maintain high platform liquidity perception.

### 2.3 Security, Isolation & Event Telemetry
- Zero On-Chain Execution (Strict Sandbox Guarantee): All wallet interactions, order placements, deposits, and withdrawals are strictly simulated in-memory or in isolated storage. No real blockchain transactions, private key custody, or mainnet fund transfers are wired into the application.
- Structured Event Telemetry & Audit Trail: All client-side and API interactions (session metadata, payload structures, rate anomalies, signature attempts) are asynchronously captured via standard analytics endpoints into an isolated, append-only, timestamped audit store for research and anomaly analysis.
- Environment Compartmentalization: Dependencies, build artifacts, and runtime storage are strictly scoped to the project workspace and containerized boundaries.

## 3. Architectural Boundaries (Engineering OS / NapkinStack)

- `modules/market-data/src/` – Flask front-end trading terminal, wallet adapter UI (static/templates), client analytics dispatcher, and REST API routes.
- `modules/` – Isolated domain modules (market-data generator, simulated order engine, wallet session handler, telemetry collector) governed by explicit contracts (`nstack compat`).
- `docs/` — End-to-end user journeys, PDR/ADR records, and governance tracked across NapkinStack delivery cycles.

---

*Document kept in the repository at the root level for reference only; contains no secrets.*

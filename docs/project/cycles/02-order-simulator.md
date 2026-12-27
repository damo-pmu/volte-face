---
goal: "order-simulator module simulates trades, whale activity and price impact; wallet-session module simulates wallet connect/disconnect as UI placeholder; telemetry collector captures visitor interactions append-only"
status: proposed
appetite_weeks: 1
start: 2027-01-03
end: 2027-01-10
deliverables:
  - id: D2
    title: "Order simulator module boots and emits simulated trade activity"
    module: "order-simulator"
    state: ready
    acceptance:
      - "Given the order-simulator module is bootstrapped, when the agent runs `nstack run order-simulator`, then simulated trade activity appears for BTC-USDT and ETH-USDT within the cycle"
  - id: D3
    title: "Wallet-session module boots and emits simulated connect/disconnect events"
    module: "wallet-session"
    state: ready
    acceptance:
      - "Given the wallet-session module is bootstrapped, when the agent runs `nstack run wallet-session`, then simulated connect/disconnect events appear within the cycle"
lots:
  - id: L1
    deliverables: [D2]
    alone: "order-simulator is its own module, its own review and verifier; independent failure blocks nothing else"
  - id: L2
    deliverables: [D3]
    alone: "wallet-session is its own module, its own review and verifier; independent failure blocks nothing else"
accepted_on: 2026-12-27
# What needs a person:
# | Deliverable | Who | The literal gesture |
# |---|---|---|
# | D2 | @damo-pmu | Approve the charter PR so this cycle can become accepted |
# | D3 | @damo-pmu | Approve the charter PR so this cycle can become accepted |
---
# Cycle 02 — order-simulator & wallet-session

## Goal

Launch cycle 02: order-simulator simulates trades, whale activity and price impact for major crypto pairs locally; wallet-session simulates wallet connect/disconnect as a UI placeholder, both labeled as simulation only.

## Deliverables

### D2 — Order simulator module

A `order-simulator` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that outputs simulated trade activity for BTC-USDT and ETH-USDT. No on-chain or real-fund code.

### D3 — Wallet-session module

A `wallet-session` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that emits simulated connect/disconnect events labeled as simulation. No real wallet connection.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D2 | @damo-pmu | Approve the charter PR so this cycle can become accepted |
| D3 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real wallet connectors (MetaMask / Phantom are UI placeholders only).
- On-chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- Telemetry collector
- VIP staking UI

## Open questions

**Blocking:** none once the charter is accepted.

**Not blocking:** none.

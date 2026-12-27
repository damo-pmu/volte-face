---
goal: "trading-api module simulates real-time trading endpoints returning generated keys, serving the facade"
status: proposed
appetite_weeks: 1
start: 2027-01-24
end: 2027-01-31
deliverables:
  - id: D6
    title: "Trading API facade boots and serves simulated order book, whale activity, price impact"
    module: "trading-api"
    state: ready
    issues: ["#35"]
    acceptance:
      - "Given the trading-api module is bootstrapped, when the agent runs `nstack run trading-api`, then simulated order book and whale activity are served within the cycle"
lots:
  - id: L5
    deliverables: [D6]
    alone: "trading-api is its own module, its own review and verifier; independent failure blocks nothing else"
---
# Cycle 05 — Trading API Facade

## Goal

Launch cycle 05: trading-api simulates real-time trading endpoints returning generated keys, serving the facade.

## Deliverables

### D6 — Trading API facade module

A `trading-api` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that serves simulated order book, whale activity, price impact. All labeled simulation only.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D6 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real blockchain transactions
- On-chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- Institutional trading terminal
- Support portal & referral

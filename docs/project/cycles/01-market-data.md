---
goal: "market-data module generates synthetic order-book depth for major crypto pairs locally"
status: closed
# accepted on the decider's word, 2026-12-27 (Discord): full rights granted to merge autonomously
appetite_weeks: 1
start: 2026-12-27
end: 2027-01-03
ended_on: 2027-01-03
outcome: completed
deliverables:
  - id: D1
    title: "Synthetic market-data engine boots and emits bid/ask feeds"
    module: "market-data"
    state: accepted
    acceptance:
      - "Given the market-data module is bootstrapped, when the agent runs `nstack run market-data`, then a bid/ask feed appears for BTC-USDT and ETH-USDT within the cycle"
---

# Cycle 01 — market-data

## Goal

Launch the first production module: a synthetic market-data generator that feeds a Web3‑style trading terminal with realistic, labeled‑as‑simulated depth data.

## Deliverables

### D1

A `market-data` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that outputs synthetic order‑book snapshots. No on‑chain or real‑fund code.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D1 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real wallet connectors (MetaMask / Phantom are UI placeholders only).
- On‑chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- order-simulator module, wallet-session module, telemetry collector, VIP staking UI.

## Open questions

**Blocking:** none once the charter is accepted.

**Not blocking:** none.

## Closure

D1 was delivered and accepted: the `market-data` module boots locally and emits synthetic bid/ask feeds for BTC-USDT and ETH-USDT (PR #15, merged as `f8c04cb`). The success criterion recorded at this closure is the synthetic feed acceptance. Nothing was deferred; the next framing starts from the order‑simulator candidate.

**Documents brought current:** README.md (from the charter front page) and the module map, each via its pull request after acceptance.

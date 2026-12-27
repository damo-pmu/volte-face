---
goal: "staking-vip module simulates tiered APY programs, lock-up calculators, simulated position dashboard"
status: proposed
appetite_weeks: 1
start: 2027-01-17
end: 2027-01-24
deliverables:
  - id: D5
    title: "VIP staking module boots and emits simulated tiered staking tiers"
    module: "staking-vip"
    state: ready
    issues: ["#33"]
    acceptance:
      - "Given the staking-vip module is bootstrapped, when the agent runs `nstack run staking-vip`, then simulated tiered staking tiers appear within the cycle"
lots:
  - id: L4
    deliverables: [D5]
    alone: "staking-vip is its own module, its own review and verifier; independent failure blocks nothing else"
# outcome: completed
# ended_on: YYYY-MM-DD
# success:
#   - criterion: 1
#     state: observing
#     since: YYYY-MM-DD
---
# Cycle 04 — VIP Staking & Yield Vaults

## Goal

Launch cycle 04: staking-vip simulates tiered APY programs, lock-up calculators, simulated position dashboard.

## Deliverables

### D5 — VIP staking module

A `staking-vip` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that emits simulated tiered staking tiers for Bronze/Silver/Gold/Platinum with distinct APY.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D5 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real blockchain transactions
- On-chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- Telemetry collector
- Institutional trading terminal

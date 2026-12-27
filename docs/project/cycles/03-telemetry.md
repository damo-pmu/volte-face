---
goal: "telemetry-collector captures visitor interactions append-only with SHA-256 hash chain, isolated SQLite store, session metadata (IP, User-Agent, browser fingerprint), injection-attempt detection hook"
status: proposed
appetite_weeks: 1
start: 2027-01-10
end: 2027-01-17
deliverables:
  - id: D4
    title: "Telemetry collector boots and emits structured events append-only"
    module: "telemetry-collector"
    state: ready
    issues: ["#32"]
    acceptance:
      - "Given the telemetry-collector module is bootstrapped, when the agent runs `nstack run telemetry-collector`, then structured events captured append-only with SHA-256 hash chain appear within the cycle"
      - "Given an attacker interacts with the platform, when payloads/IP/user-agent are captured, then they are logged silently in isolated SQLite store"
lots:
  - id: L3
    deliverables: [D4]
    alone: "telemetry-collector is its own module, its own review and verifier; independent failure blocks nothing else"
# outcome: completed
# ended_on: YYYY-MM-DD
# success:
#   - criterion: 1
#     state: observing
#     since: YYYY-MM-DD
---
# Cycle 03 — Telemetry & Forensics

## Goal

Launch cycle 03: telemetry-collector captures visitor interactions append-only with SHA-256 hash chain, isolated SQLite store, session metadata (IP, User-Agent, browser fingerprint), injection-attempt detection hook. All labeled simulation only.

## Deliverables

### D4 — Telemetry collector module

A `telemetry-collector` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that emits structured events append-only labeled as simulation. No real wallet connection.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D4 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real wallet connectors (MetaMask / Phantom are UI placeholders only).
- On-chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- VIP staking UI
- Institutional trading terminal

## Open questions

**Blocking:** none once the cycle is accepted.

**Not blocking:** none.

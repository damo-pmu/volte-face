---
goal: "facade-frontend obfuscates the front-end with dark/light theme and country flags; support-portal provides referral/support bait"
status: proposed
appetite_weeks: 1
start: 2027-01-31
end: 2027-02-07
deliverables:
  - id: D7
    title: "Obfuscated front-end boots with dark/light theme and country flags"
    module: "facade-frontend"
    state: ready
    issues: ["#34"]
    acceptance:
      - "Given the facade-frontend is bootstrapped, when dark/light theme auto-detect applies, then theme switches via prefers-color-scheme and country flags render"
  - id: D8
    title: "Fake support portal & referral program boots"
    module: "support-portal"
    state: ready
    issues: ["#36"]
    acceptance:
      - "Given the support-portal is bootstrapped, when a user submits a ticket or referral flow, then interaction is captured via telemetry dispatcher"
lots:
  - id: L6
    deliverables: [D7]
    alone: "facade-frontend is its own module, its own review and verifier; independent failure blocks nothing else"
  - id: L7
    deliverables: [D8]
    alone: "support-portal is its own module, its own review and verifier; independent failure blocks nothing else"
---
# Cycle 06 — OPSEC Front-end & Support

## Goal

Launch cycle 06: facade-frontend obfuscates the front-end with dark/light theme and country flags; support-portal provides referral/support bait.

## Deliverables

### D7 — Obfuscated front-end module

A `facade-frontend` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that provides dark/light theme auto-detect, country flags, and obfuscated telemetry endpoints.

### D8 — Support portal & referral module

A `support-portal` module with its `MANIFEST.yaml`, bootstrap command, and a local runnable server that provides fake support portal and referral program, all labeled simulation only.

## What needs a person

| Deliverable | Who | The literal gesture |
|---|---|---|
| D7 | @damo-pmu | Approve the charter PR so this cycle can become accepted |
| D8 | @damo-pmu | Approve the charter PR so this cycle can become accepted |

## Out of scope

- Real blockchain transactions
- On-chain order execution or deposit/withdrawal.
- Production deployment; local dev environment only.

## Later

- Institutional trading terminal

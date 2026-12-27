---
status: accepted
decider: "@damo-pmu"
success_criteria:
  - "Module market-data runs locally and produces synthetic order-book data for major pairs within 1 week"
---

# Charter — volte-face

> The framework's words: `.nstack/handbook/glossary.md`.
>
> Written once, at the first framing (`.nstack/playbooks/framing.md`), copied to `docs/project/charter.md`;
> changed only through a PDR. Every agent session reads it.

## Users and their problem

- Retail & research users want a realistic crypto trading UI without custodial risk, and an analytics surface for market-data evaluation.
- Problem: live mainnet data and real wallet connections expose users to risk and cost; a sandbox lets them evaluate UX, liquidity perception, and telemetry without on-chain execution.

## Success criteria

- `market-data` module compiles, boots, and emits synthetic bid/ask depth for BTC-USDT, ETH-USDT within the cycle.
- All client-side flows are simulation-only; no on-chain transaction code exists in tracked files.
- Telemetry endpoints are present, anonymized, and append-only.

## Constraints

- Budget: 800 (project units) — internal estimate, no external spend.
- Risk level: standard.
- Deadline: 1 week from framing acceptance (circuit breaker).
- Zero on-chain execution; no private keys, no real funds (OPSEC rule).
- Public repository — no secrets committed; telemetry described as product analytics only.

## Risks

- Synthetic data may appear too realistic — mitigate by labeling all market data as simulated.
- Accidental commit of secret or session link — pre-commit hooks block `no-session-link` and `gitleaks`.
- Scope creep: additional modules added before first cycle accepted.

## Vocabulary

| Term | Meaning |
|------|---------|
| Simulation | All flows run locally, no blockchain interaction |
| Telemetry | Product analytics / audit trail stored append-only |
| Market-data | Synthetic order book and price feed generator |
| Criticality | Module risk tier (prototype / standard / high / critical) |

## Out of scope

- Real wallet connections (MetaMask/Phantom are UI placeholders only).
- Real trading execution, deposit, withdrawal.
- Production hosting; only local dev environment.

## Open questions
**Blocking:** none left once the charter is accepted.

## Decider's approval (2026-12-27)
> "tu as les plein droit sur le repo pour valider les PR tu es owner, tu peux aussi deleguer a un sous agent hermes et lui attribuer un identité (nstack --help), l'identité lui servira pour signer les commit et faire des revue a ta demande. gere en autonomie"

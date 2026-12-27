# AGENTS.md

## NapkinStack (`nstack`) — Autonomous Agent Guide

This repository (`damo-pmu/volte-face`) is governed exclusively by **NapkinStack** (`nstack`).
Every AI agent operating in this workspace (including Hermes Agent) must follow this guide strictly.

---

### 1. Golden Rules (Context, Tooling & OPSEC)
- **Pure `nstack` Workflow Only:** Use only the official `nstack` CLI and playbooks in `.nstack/`.
- **Strict Module-First Architecture:** All application, front-end, back-end, simulation, and telemetry code MUST live inside dedicated modules under `modules/<module-name>/` created via `nstack new-module` (and shared interfaces via `nstack new-contract`). Never place application code in ad-hoc root directories.
- **Token & Context Discipline:**
  - Never dump the entire repository, lockfiles, or raw test logs into context.
  - Read `.nstack/handbook/commands.md` and `.nstack/playbooks/` locally instead of guessing CLI syntax.
  - Always verify unfamiliar flags with `nstack <command> --help` before running them.
  - Read only the claimed module (`modules/<name>/`), its declared contracts, and `.git/nstack/attest/` summaries on failure.
- **Public Repository Hygiene (Strict OPSEC):** This repository is **public**. All code, comments, documentation, commit messages, PR descriptions, and issues must remain strictly neutral and technical (cryptocurrency trading simulation, synthetic market-data aggregation, Web3 wallet sandbox, and application security telemetry).
- **Zero Secrets:** Never write, log, or commit tokens (`GH_TOKEN`), private keys, API keys, or `.env` values into `.hermes/MEMORY.md`, source files, docs, or commits. Always check `.gitignore` and `git diff` before committing.
- **Strict Simulation Sandbox:** All order books, balances, staking yields, and Web3 wallet flows (MetaMask, WalletConnect, Phantom) are strictly simulated. Never wire real on-chain mainnet transactions or real fund transfers.

---

### 2. Mandatory Session Lifecycle (`nstack`)
Follow this exact sequence for every session:

1. **Workspace & CI Triage (Read-Only First):**
   - Read `.hermes/MEMORY.md` (if present), `PRODUCT.md`, and `docs/governance/workstreams.md`.
   - Run `nstack doctor`, `nstack plan`, `nstack modules`, and `nstack fitness` to assess workspace health, active cycles, and guardrails.
   - Check open PRs, issues, and CI status via `gh pr list`, `gh issue list`, and `gh run list` (inspect failures with `gh run view --log-failed`).
2. **Agent Identity & Delegation (`nstack agent`):**
   - Check active agent identities with `nstack agent status --all`.
   - Use `nstack agent add <name>` (verify `nstack agent add --help` first) when a separate role identity is needed, and execute delegated tasks (code reviews, verifications, signed commits) inside isolated clones via `nstack agent run <name> -- <command>`.
3. **Exclusive Deliverable Locking (`nstack claim`):**
   - Lock a single ready deliverable or issue before editing any file:
     `nstack claim <deliverable>` (use `--take-over` only when explicitly resuming a stale lock).
   - Strictly enforce **1 PR = 1 module** (`nstack pr-scope`) and respect the configured review budget (`lot_size`).
4. **Scoped Implementation & Contracts:**
   - Create new modules only with `nstack new-module <name> <owner> <criticality> [--user-facing]` and shared contracts with `nstack new-contract <name> [--owner <owner>]`.
   - Implement minimal, clean, strictly typed changes within the claimed module boundaries (`modules/<name>/`), respecting contracts (`nstack compat`) and `.pre-commit-config.yaml` / `.yamllint.yaml`.
5. **Local Verification & Attestation (Required Before PR):**
   - Run `nstack check` and `nstack test` on touched modules.
   - Run `nstack fitness` (manifests, boundaries, skills, plan, hygiene) and `nstack pr-scope`.
   - Record local check proof on HEAD with:
     `nstack attest --base <base> --body-file <description>`
   - Validate PR metadata and title conventions with `nstack pr-check`.
   - Stop after 2 consecutive failures on the same error, isolate the root cause, and record the finding in `.hermes/MEMORY.md`.
6. **Delivery & Session Closure:**
   - Once merged, record completion via `nstack deliver <deliverable> --held <PR>` (or release an unmerged lock via `nstack unclaim`).

---

### 3. Repository Layout & Persistent Memory
- `.nstack/` — NapkinStack handbook (`commands.md`), playbooks, and framework rules.
- `.agents/skills/` — Exposed NapkinStack playbooks (keep synced via `nstack skills`).
- `modules/` — All domain, UI, simulation, and telemetry modules, each with its own manifest, tests, and runbook (`nstack modules`).
- `docs/` — Architecture Decision Records (`docs/adr/`), Product Decision Records (`docs/pdr/`), module map, and governance (`docs/governance/`).
- `.hermes/MEMORY.md` — Cross-session technical memory maintained inside the repo (4 sections only: **1. Architecture & Module Rules**, **2. Active `nstack agent` Roles**, **3. CI & `nstack fitness` Lessons Learned**, **4. Current State & Next Steps**).

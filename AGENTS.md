# AGENTS.md

## Engineering OS — Agent Guide

This project follows the **Engineering OS** (nstack) framework for disciplined, AI‑native software development.

### Core Workflow (DAG Phases)
1. **Refine** – Turn raw requirements into structured specifications with acceptance criteria.
2. **Plan** – Build task groups, dependencies, risks, and verification steps.
3. **Execute** – Implement the plan while respecting context, conventions and dependencies.
4. **Review** – Architecture‑aware code review focusing on P0/P1 issues, security regressions, broken contracts and decision/convention violations.

### Key Commands
- `eos_refine` – Convert a rough requirement into a ready‑to‑implement spec.
- `eos_plan` – Produce an implementation plan with task breakdown.
- `eos_execute` – Run the approved plan, following conventions and running focused tests.
- `eos_review` – Conduct an architecture‑aware review and surface severity‑ordered findings.
- `eos_decide` – Record a design decision with risk assessment.

### File‑Structure Conventions
- `.eos/` – Core configuration (config.yaml, workflows, knowledge, graph, index, traces).
- `workflows/` – YAML phase definitions (`active/`, `completed/`).
- `knowledge/` – Architecture, decisions (ADRs), conventions, services, patterns.
- `docs/pdr/` – Product Decision Records.
- `docs/adr/` – Architecture Decision Records.
- `docs/governance/` – Workstreams, milestones, cycle definitions.
- `features/` – Task‑specific implementation files.

### Best Practices
- **Approval Gates** – Each phase requires explicit approval before proceeding.
- **Context Preservation** – `eos_context` maintains architecture awareness across sessions.
- **Dependency Management** – Tasks execute in dependency order; parallelisation only when safe.
- **Verification** – Every phase includes validation steps before moving forward.
- **Documentation** – All decisions captured as ADRs in `.eos/knowledge/decisions/`.

### Adding a New Feature
1. Create a PDR in `docs/pdr/` describing the product/UX intent.
2. Create corresponding ADRs in `docs/adr/` capturing architectural decisions.
3. Add GitHub issues with appropriate labels (`[PDR]`, `[ADR]`, `[FEAT-…]`, `[SEC‑…]`, `[TEST]`).
4. Group issues into milestones and cycles as described in `docs/governance/workstreams.md`.
5. Implement only after explicit go‑ahead from the team.

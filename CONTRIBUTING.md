# CONTRIBUTING.md

## Guidelines for Engineering OS Projects

Follow the **Engineering OS** workflow strictly.

### 1. Repository Setup (Phase 1)
- Create an isolated project directory (e.g., `projects/<nom>/`, relative to your home).
- Initialize a Python virtual environment (`venv`).
- Install `nstack` via pip inside the venv only.
- Run `eos init` to index the repository and generate `.eos/`, `.mcp.json`, workflows, etc.
- Commit initial files; push to GitHub with neutral description (no SEO keywords).

### 2. Documentation & Decisions
- Write **AGENTS.md**, **CONTRIBUTING.md**.
- Record every design decision as an ADR in `docs/adr/`.
- Keep decisions linked from PDRs in `docs/pdr/`.

### 3. Code Structure
- Use YAML workflow files under `workflows/active/` and `completed/`.
- Each phase must have exit criteria defined.
- Do not modify code until all required artifacts are approved.

### 4. Issue Types & Labels
- `[PDR]` – Product Decision Records.
- `[ADR]` – Architecture Decision Records.
- `[FEAT-UI]`, `[FEAT-DATA]`, `[SEC-TELEMETRY]`, `[TEST]`.
- Ensure issues are atomic and include acceptance criteria.

### 5. Review Process
- Run `eos_review <featureSlug>` before merging.
- Focus on security regressions, broken contracts, and convention violations.

### 6. CI / Validation
- Every PR must pass the framework's check scripts (`.nstack/check-modules.sh`).
- Verify that no global packages are installed outside the venv.

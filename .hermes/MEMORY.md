# Mémoire technique — projet volte-face

## 1. Architecture & Module Rules
- Framework: NapkinStack / Engineering OS v0.51.0
- Project status: framed (charter accepted via PR #13, cycle 01-market-data accepted)
- Module-first architecture: all code under `modules/` created via `nstack new-module`
- Active module: `market-data` (generated via `nstack new-module market-data damo-pmu standard --user-facing`)
- App/dashboard code migrated from `app/` into `modules/market-data/src/` (data_generator, main Flask server, static/templates)
- Deprecated removed: `features/` (charter.md stubs only), `.eos/` legacy config, `.mcp.json` MCP config
- OPSEC compliance: no secrets, tokens, or private keys in repo; `.gitignore` respected

## 2. Active `nstack` agent Roles
- Agent identity: `reviewer` (App ID 6413226, slug `volte-face-reviewer`)
- Identity stored securely: `~/.config/nstack/agents/reviewer/app.json` + `key.pem` (chmod 600)
- Agent clone: project-reviewer (folder beside this repository)
- Permissions pending: `Contents: write` on `damo-pmu/volte-face` still being configured
- CAPABLE OF: `nstack agent run reviewer -- <command>` for reviews/commits once App permissions finalized

## 3. CI & `nstack` fitness Lessons Learned
- `nstack doctor`: 0 gaps, 21 not verified (GitHub settings not applied, token absent), 1 not applicable
- `nstack fitness`: Manifests compliant, 1 module checked (market-data), boundaries compliant, 13 skills in sync
- `nstack check market-data`: passes (commands.check declared in MANIFEST.yaml)
- `nstack test market-data`: passes (commands.test declared as echo placeholder)
- GitHub checks: GH013 enforced (no direct push to main; PR + 5/5 status checks required)
- Key fixes applied: module responsibility description, responsibility TODO→description, modules/README.md diagram→concrete map
- `nstack pr-scope`: enforced 1 PR = 1 module rule
- `nstack deliver D1 --held '#15'`: pending after PR #15 merge to close cycle 01

## 4. Current State & Next Steps
- Branch: `nstack/market-data-module` (3 commits ahead of origin/main: 0a5c082, 16291ce, 2cf5012)
- origin/main: e92170f (Charter PR #13 merged)
- PR #15: open on GitHub, adds market-data module, awaiting approval/merge
- Cycle 01: day 1 of 7, ends 2027-01-03, D1 status: ready (pending PR #15 merge + `nstack deliver D1 --write-states`)
- Pending actions:
  1. Approve/merge PR #15 on GitHub
  2. Run `nstack deliver D1 --write-states` to close cycle 01
  3. Finalize App reviewer permissions (Contents: write on volte-face-reviewer)
  4. Run `nstack agent run reviewer -- <command>` for signed commits/reviews
  5. Audit `.hermes/MEMORY.md` freshness at each session
- Next deliverable after cycle 01: consider `order-simulator`, `wallet-session`, or `telemetry` modules

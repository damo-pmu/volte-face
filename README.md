# Crypto Trading Platform Prototype (Volte-Face)

A technical prototype of a crypto trading interface with market‑data aggregation, built with **Engineering OS** (NapkinStack / nstack) v0.51.0.

## Quick start

```bash
# Clone the repository
git clone https://github.com/damo-pmu/volte-face.git
cd volte-face

# Activate the virtual environment
source venv/bin/activate

# Install required Python packages
pip install flask werkzeug click blinker itsdangerous

# Start the Flask dashboard (port 5000)
python app/main.py   # or nstack serve market-data
```

## What runs where?

- **Flask front‑end terminal**: `localhost:5000` (existing process pid 253737 + background proc 282865)
- **Market‑data module**: `nstack run market-data` boots synthetic order‑book feeds for BTC‑USDT, ETH‑USDT, etc.
- **Reviewer agent**: `nstack agent run reviewer -- <command>` uses identity `volte-face-reviewer` (App ID 6413226) to sign commits and reviews.

## Agents & roles

| Role | Command |
|------|---------|
| Reviewer (agent) | `nstack agent run reviewer -- <command>` (uses identity `volte-face-reviewer`, App ID 6413226) |

The reviewer agent was created manually because the interactive `nstack agent add` timed out. It already holds the App installation and tokens.

## OPSEC & security

- No real blockchain transactions are executed — everything is simulated in‑memory; no real wallet keys or fund transfers are wired.
- All client‑side and API interactions are captured via an append‑only audit log (`/var/log/...`).
- Never commit tokens, keys, or `.env` values. Check `.gitignore` and `git diff` before each commit.

## Documentation

- Playbook for documentation changes: `.nstack/playbooks/documentation.md`
- Module playbook: `.nstack/handbook/09-platform.md §2`
- See `docs/project/charter.md`, `docs/project/cycles/01-market-data.md` for detailed architecture and cycle definitions.

For details read the framework's own files: `AGENTS.md`, `CONTRIBUTING.md`, `.nstack/handbook/*`, `modules/market-data/README.md`, `MANIFEST.yaml`.

*Document kept in the repository at the root level for reference only; contains no secrets.*
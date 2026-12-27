# Crypto Honeypot Modules Map

This project contains four independent modules, each following the Engineering-OS nstack framework:

## modules/
- **market-generator**: Generates realistic market data (prices, volumes) for crypto pairs.
- **trading-ui**: Responsive frontend displaying market data, order books, winners/losers.
- **wallet-gateway**: Simulates wallet connection endpoints for forensic capture.
- **forensic-collector**: Collects forensic telemetry silently (IP, User-Agent, wallet connections, payloads) in isolated SQLite DB.
- **app**: Central Flask server providing market, orderbook, winners/losers, transactions and wallet-connect endpoints.

Each module has:
- `MANIFEST.yaml` defining identity, lifecycle, commands, and guardrails.
- `charter.md` defining scope, responsibilities, and acceptance criteria.
- `check-modules.sh`, `run.sh`, `test.sh` for nstack compliance.
- `tests/` directory with first smoke test.
- `README.md` and `AGENTS.md` (where permitted) describing module purpose.

Modules are defined in `.eos/config.yaml` and must be registered via `nstack` commands.

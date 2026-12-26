# Module: forensic-collector
## Purpose
Collect forensic telemetry silently: IP, User-Agent, browser fingerprint, connected wallet addresses, payloads, injection attempts. Store in isolated SQLite DB with SHA-256 hash per record.

## Responsibilities
- Create tables: interactions, wallet_connections, injection_attempts.
- Provide logging API for other modules (e.g., wallet-gateway) to record events.
- Ensure integrity (hash chain, export capability).
- No exposure of forensic data via public API.

## Dependencies
- None (standalone data store).

## Interface Contracts
- Internal: `log_interaction(endpoint, payload, ip, ua, fp)`, `log_wallet_connection(address, signature)`, `log_injection(target, payload)`.
- Storage: SQLite database located outside project root.

## Acceptance Criteria
- [ ] SQLite tables exist and are writable by authorized modules.
- [ ] Each record includes timestamp and SHA-256 hash.
- [ ] No forensic data leaks via public endpoints.
- [ ] Unit tests verify hash integrity.
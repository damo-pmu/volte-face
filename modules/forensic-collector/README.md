# Forensic Collector

Collects forensic telemetry silently: IP, User-Agent, browser fingerprint, connected wallet addresses, payloads, injection attempts. Stores in isolated SQLite DB with SHA-256 hash per record.

- **API**: `log_interaction()`, `log_wallet_connection()`, `log_injection()`
- **Storage**: SQLite database, hash chain integrity
- **No public exposure** of forensic data
# Forensic Collector Agent

Collects forensic telemetry silently: IP, User-Agent, browser fingerprint, connected wallet addresses, payloads, injection attempts.

- Stores data in isolated SQLite DB with SHA-256 hash per record.
- Provides logging API: `log_interaction()`, `log_wallet_connection()`, `log_injection()`.
- No exposure of forensic data via public endpoints.
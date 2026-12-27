# Wallet Gateway

Simulates wallet connections (MetaMask, WalletConnect, Phantom) and captures payloads for forensic analysis.

- **Endpoint**: `/api/wallet/connect` — accepts `{address, signature}`.
- **Behavior**: records metadata silently; no blockchain calls.
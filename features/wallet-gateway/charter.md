# Module: wallet-gateway
## Purpose
Simulate wallet connections (MetaMask, WalletConnect, Phantom) and capture payloads for forensic analysis.

## Responsibilities
- Expose `/api/wallet/connect` endpoint that accepts wallet address and signature.
- Record connection attempts securely (IP, UA, timestamp, address, signature).
- Never initiate any real blockchain transaction.

## Dependencies
- forensic-collector (for logging)

## Interface Contracts
- Input: JSON `{address, signature}`.
- Output: JSON `{status, wallet_address, signature}` (simulated).

## Acceptance Criteria
- [ ] API `/api/wallet/connect` returns success response for any input.
- [ ] Payload is silently captured in forensic database.
- [ ] No on-chain transaction is attempted.
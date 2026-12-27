# Wallet Gateway — Charter

## Périmètre
- Simulation de connexion de wallets (MetaMask, WalletConnect, Phantom) et capture des payloads pour analyse forensique.
- Endpoint `/api/wallet/connect` qui accepte une adresse de wallet et une signature.
- Enregistrement silencieux des tentatives de connexion (IP, User-Agent, timestamp, adresse, signature).

## Responsabilités
- Classe `WalletGateway` dans `app/main.py` (endpoint `/api/wallet/connect`).
- Capture silencieuse des métadonnées de connexion vers la base forensique.
- Aucune transaction blockchain réelle n'est initiée.

## Critères d'acceptation
- [ ] `nstack doctor` validé sur le module (pas de gap Gx).
- [ ] API `/api/wallet/connect` renvoie une réponse de succès pour toute entrée.
- [ ] Le payload est capturé silencieusement dans la base forensique.
- [ ] Aucune transaction on-chain n'est tentée.
- [ ] Pas de dépendance globale (tout dans venv).
# Front Service

## Rôle
Interface utilisateur de la plateforme de trading crypto (façade).

## Stack
- HTML/CSS/JS vanilla (pas de dépendances globales côté client)
- Thème sombre/clair auto via prefers-color-scheme
- Wallet Connect simulé (MetaMask, WalletConnect, Phantom)

## Endpoints (déguisés)
- GET /api/market — données marché simulées
- GET /api/orderbook — carnet d'ordres généré
- POST /api/wallet/connect — capture adresse + signature (simulée)
- GET /api/analytics — télémétrie déguisée (capture forensique)

## Sécurité
- Aucune transaction on-chain
- Obfuscation légère des endpoints de capture
- Code front-end ne révèle pas la nature du piège

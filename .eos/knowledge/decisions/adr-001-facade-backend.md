# ADR-001 — Architecture "Façade réaliste / Backend leurre"

## Contexte
La plateforme doit paraître crédible aux attaquants tout en capturant silencieusement leurs interactions.

## Décision
Séparation stricte entre :
- Façade : UI moderne, wallet connect simulé, données de marché générées.
- Backend leurre : capture forensique, simulation on-chain, aucun transfert réel de fonds.

## Conséquences
- Code front-end ne doit pas révéler la nature du piège.
- Tous les endpoints API sont déguisés (analytics, web3-proxy, etc.).
- Base de données forensique isolée avec intégrité légale.
- Aucun mot-clé SEO évident ("honeypot", "trap") dans le README ou les descriptions.

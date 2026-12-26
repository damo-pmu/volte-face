# Backend Service

## Rôle
Génération de fausses données, capture silencieuse, simulation des interactions.

## Stack
- Python (venv isolé, ~/projects/crypto_honeypot/venv)
- Flask ou équivalent léger
- SQLite chiffré pour la base forensique

## Fonctions
- Génération des données de marché et carnets d'ordres
- Capture des payloads, IP, User-Agent, empreintes
- Simulation de wallet connect, clés API fictives, staking VIP
- Aucun on-chain réel

## Base de données forensique
- Isolée du reste du système
- Horodatage, hash d'intégrité des logs
- Prête pour transmission aux autorités

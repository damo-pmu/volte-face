# Forensic Collector — Charter

## Périmètre
- Collecte de télémétrie forensique silencieuse : IP, User-Agent, empreinte navigateur, adresses de wallets connectés, payloads, tentatives d'injection.
- Stockage dans une base SQLite isolée avec hash SHA-256 par enregistrement.

## Responsabilités
- Créer les tables : interactions, wallet_connections, injection_attempts.
- Fournir une API de logging pour que les autres modules (ex: wallet-gateway) enregistrent des événements.
- Garantir l'intégrité (hash chaîne, export).
- Aucune fuite des données forensiques via des endpoints publics.

## Critères d'acceptation
- [ ] Les tables SQLite existent et sont écrivables par les modules autorisés.
- [ ] Chaque enregistrement comprend un timestamp et un hash SHA-256.
- [ ] Aucune donnée forensique ne fuit via les endpoints publics.
- [ ] Tests unitaires vérifient l'intégrité des hashes.
# ADR-0002 — Architecture de Collecte Forensique & Intégrité des Logs

## Status
Proposed

## Contexte
La plateforme doit capturer silencieusement toutes les interactions suspectes ou standards (IP, User-Agent, empreinte navigateur, adresses connectées, payloads envoyés sur les formulaires/API, tentatives d'exploitation). Ces données doivent être structurées, horodatées et intègres pour une collaboration avec les forces de l'ordre.

## Décision
### Schéma de capture forensique
| Table | Colonnes | Contenu |
|-------|----------|---------|
| `interactions` | id, timestamp, ip, user_agent, browser_fingerprint, connected_address, endpoint, payload_hash | Toute interaction (requête, clic, formulaire) |
| `wallet_connections` | id, address, signature, timestamp, token_type | Connexions wallet simulées |
| `injection_attempts` | id, timestamp, target_endpoint, payload, response_code, exploit_type | Tentatives d'injection détectées |

### Intégrité des logs
- Chaque ligne du log est accompagnée d'un **hash SHA‑256** de la ligne brute.
- Les logs sont stockés dans un fichier SQLite isolé (`telemetry.db`) hors de la base métier.
- Accès restreint : seules les autorités légales peuvent lire via un script d'export chiffré.
- Pas de transmission vers le cloud ; export local uniquement.

### Horodatage
- Timestamp ISO 8601 (`YYYY-MM-DDTHH:MM:SSZ`).
- Synchronisé avec NTP sur le serveur.

### OPSEC
- Le frontend ne révèle pas la nature du piège : endpoints de télémétrie déguisés en analytics classiques.
- Capture silencieuse : aucun `console.log`, `request.body` écrit directement dans la DB sans hash intermédiaire.

## Acceptance Criteria
- [ ] Tables exist in `telemetry.db` et sont consultables par les outils forensiques.
- [ ] Hash SHA‑256 présent sur chaque ligne de log.
- [ ] Aucune donnée n'est exposée via le code source public.
- [ ] Export possible uniquement avec clé de cryptographie partagée entre l'équipe et les autorités.

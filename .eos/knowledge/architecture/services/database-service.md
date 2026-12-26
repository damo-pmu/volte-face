# Database Service

## Rôle
Stockage sécurisé et isolé des logs forensiques et données de simulation.

## Structure
- Table interactions : IP, UA, timestamp, endpoint, payload
- Table wallet_connections : adresse, signature, timestamp
- Table injection_attempts : type, payload, réponse

## Intégrité
- Hash chaîné ou signatures pour preuve légale
- Accès restreint, aucun export vers le cloud
- Base `.eos/` masquée par .gitignore

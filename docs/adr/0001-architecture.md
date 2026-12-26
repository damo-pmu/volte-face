# ADR-0001 — Architecture Modulaire & Stack Technique

## Status
Proposed

## Contexte
Les exigences produit (PDR-0001, PDR-0002) nécessitent une façade publique crédible et un moteur de télémétrie silencieux. Le code de la façade ne doit pas révéler la nature de la collecte. Les décisions techniques doivent permettre une évaluation contrôlée et une exploitation légale des données capturées.

## Décision
### Séparation stricte
- **Façade publique** : application Flask exposant des endpoints de marché, order book, historique et wallet connect.
- **Moteur de télémétrie** : bibliothèque/logging isolée, branchée sur les mêmes handlers mais sans exposition directe dans l'UI.
- **Base forensique** : stockage dans un fichier SQLite distinct (`telemetry.db`) en dehors de la base de données métier.

### Stack Retenue
| Couche | Technologie | Justification |
|--------|-------------|---------------|
| API | Flask (Python 3) | Léger, facile à déployer dans un venv isolé |
| Front‑end | HTML/CSS/JS vanilla | Aucune dépendance globale, contrôle total du rendu |
| Générateur de données | Python (modules internes) | Flexibilité pour données réalistes |
| Télémétrie | Python logging + SQLite | Intégrité, horodatage, aucune fuite vers le cloud |
| Déploiement | Uvicorn / Gunicorn derrière Caddy | Isolation réseau et TLS |

### Isolation
- Tout le code vit sous un répertoire projet isolé (`~/projects/crypto_honeypot/`).
- Dépendances Python installées **uniquement** dans le `venv` du projet.
- Aucune installation globale (`pip install --global` interdit).
- Aucun appel à une blockchain réelle ; toutes les transactions sont simulées côté serveur.

## Conséquences
- La façade reste crédible tout en étant totalement détachée du moteur de collecte.
- Les tests de sécurité peuvent cibler la façade sans exposer la logique forensique.
- La base de données forensique peut être chiffrée/hachée pour garantir l'intégrité des preuves.
- Toute évolution de l'UI reste indépendante du schéma de télémétrie.

## Alternatives écartées
- Framework full‑stack (React/Next.js) : trop lourd, expose plus de surface d'attaque.
- Solutions SaaS de télémétrie : interdit par la contrainte d'isolation.

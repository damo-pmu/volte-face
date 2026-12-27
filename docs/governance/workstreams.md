# Workstreams et Cycles de Développement

## Workstreams

| Workstream | Objectif | Livrables | Responsable | Lien (issue) |
|------------|----------|-----------|-------------|--------------|
| **PDR** | Définir les spécifications produit et trading | PDR-0001, PDR-0002, diagrammes UI/UX | Expert Product/UX, Expert Trading | `[PDR-0001]`, `[PDR-0002]` |
| **ADR** | Définir l'architecture technique et les décisions de sécurité | ADR-0001, ADR-0002, diagrammes d'architecture | Expert Cybersécurité, Expert IA | `[ADR-0001]`, `[ADR-0002]` |
| **FEAT-UI** | Implémenter la façade UI (HTML/CSS/JS) | templates/, static/, UI components | Expert UI/UX | `[FEAT-UI]` |
| **FEAT-DATA** | Générateur de données de marché, transactions, whales | modules/market-data/src/data_generator.py, mock data sets | Expert Data | `[FEAT-DATA]` |
| **FEAT-WALLET** | Connexions wallet simulées, capture de payloads | API `/api/wallet/connect`, logique UI | Expert UI/UX | `[FEAT-WALLET]` |
| **SEC-TELEMETRY** | Implémenter la collecte de télémétrie produit | tables `interactions`, `wallet_connections`, `injection_attempts`, logs hashés | Expert Cybersécurité, Expert IA | `[SEC-TELEMETRY]` |
| **TEST** | Tests unitaires, d'intégration, d'intrusion | tests/, CI pipeline | Expert QA | `[TEST]` |

## Cycles de Développement (Milestones)

| Cycle | Objectif | Milestones associées | Durée estimée |
|-------|----------|----------------------|---------------|
| **Cycle 1 – Fondations & Contrats** | Mettre en place la structure du projet, les contrats d'interface, les workflows de base | - Workstreams définis<br>- PDR & ADR rédigés<br>- Repo initialisé, CI configuré | 1 semaine |
| **Cycle 2 – Générateur de Marché & Façade UI** | Générer des données réalistes, implémenter la façade UI | - modules/market-data/src/data_generator.py finalisé<br>- UI HTML/CSS/JS fonctionnelle<br>- API `/api/market`, `/api/orderbook` opérationnelles | 2 semaines |
|| **Cycle 3 – Connexions Wallet Simulées & Collecte de Télémétrie** | Simuler les connexions wallet, capturer les payloads | - API `/api/wallet/connect` fonctionnelle<br>- Tables de télémétrie créées et testées | 2 semaines |
| **Cycle 4 – Guardrails, Durcissement & Tests** | Valider la conformité, CI/CD, tests de bout en bout | - Tests unitaires et d'intégration<br>- CI pipeline vérifiée<br>- Documentation finale | 1 semaine |

## Milestones GitHub (Lots)

- **Milestone 1 – Fondations** (Cycle 1)  
  *Issues*: `[PDR-0001]`, `[PDR-0002]`, `[ADR-0001]`, `[ADR-0002]`, `[WORK-SETUP]`  
  *Livrables*: Repo initialisé, README neutral, AGENTS.md, CONTRIBUTING.md, CI configuré.

- **Milestone 2 – Générateur de Marché**  
  *Issues*: `[FEAT-DATA]`, `[SEC-TELEMETRY]`  
  *Livrables*: Data generator fonctionnel, tests unitaires sur les générateurs, logs de marché valides.

- **Milestone 3 – Façade UI**  
  *Issues*: `[FEAT-UI]`, `[FEAT-WALLET]`  
  *Livrables*: UI responsive, wallet‑connect form, tableau de bord, tests de rendu.

- **Milestone 4 – Collecte de Télémétrie & Guardrails**  
  *Issues*: `[SEC-TELEMETRY]`, `[TEST]`, `[FEAT-WALLET]`  
  *Livrables*: Tables de télémétrie créées, logs hashés, CI vérifie l'intégrité des logs, tests d'intrusion.

## Règles de Validation (Checkpoint)

1. **Lecture des règles** – Tous les documents `AGENTS.md`, `CONTRIBUTING.md`, structure `.nstack/` et `docs/` doivent être lus et compris.
2. **Validation des PDR & ADR** – Avant de toucher à `modules/`, les documents de spécifications et d’architecture doivent être validés par le comité (expert product, expert trading, expert cybersécurité, expert IA).  
3. **Lots & Cycles** – Les issues GitHub doivent être classées dans les milestones définis ci‑dessus, chaque lot doit être **atomique** et contenir ses critères d'acceptation.
4. **Validation finale** – Après l’étape 3, le responsable du projet doit présenter un résumé clair des documents créés, la liste des milestones/Issues ouverts, puis demander le feu vert pour démarrer le Cycle 1.
# PDR-0001 — Product / UX Specification

## Objective
Définir l'expérience utilisateur de la façade de trading crypto : un site haut-de-gamme, crédible et fluide, destiné à attirer des utilisateurs (attaquants potentiels) sans révéler la nature réelle de la plateforme.

## Parcours Utilisateur
1. **Accueil** — Landing page moderne (thème sombre/clair auto, design “high-end”, rapide).
2. **Connexion Wallet** — Formulaire simulant MetaMask, WalletConnect, Phantom (aucune transaction on‑chain n'est câblée).
3. **Dashboard de marché** — Aperçu des prix et variations 7 j (winners/losers), indice par pays avec drapeaux.
4. **Carnet d'ordres** — Affichage dynamique de niveaux d'achat/vente (bids/asks) avec spread calculé.
5. **Historique des transactions** — Liste de transactions fictives (whales, montants crédibles).
6. **Staking VIP** — Programme fictif affichant des rendements réalistes (simulés, aucun fonds réel).
7. **Support & Parrainage** — Sections factices pour renforcer l'apparence d'une plateforme active.

## Design System
- Thème sombre/clair automatique via `prefers-color-scheme`.
- Palette sombre avec accents néon pour mettre en valeur les prix et appels à l'action.
- Drapeaux pays (🇺🇸 🇩🇪 🇬🇧 🇯🇵 🇭🇰) pour les indices.
- Typographie sans-serif, espacements généreux, cartes avec ombre légère.
- Aucune mention de "honeypot", "trap", "attacker" ou "security research" visible.

## Modules de la Plateforme
| Module | Fonction | Statut |
|--------|----------|--------|
| Wallet Connect | Simulation de connexion, capture silencieuse de l'adresse | Façade |
| Order Book | Génération de niveaux bid/ask cohérents | Données fictives |
| Market Data | Prix, volumes, variations 7 j | Générateur de données |
| Transactions | Liste d'opérations fictives avec timestamps | Données fictives |
| Staking VIP | Affichage d'APY réalistes | Simulation |
| Support / Parrainage | Pages statiques factices | UI |

## Stratégie de génération de fausses données
- **Carnets d'ordres dynamiques** : prix autour du marché, volumes aléatoires, niveaux disjoints pour éviter les chevauchements.
- **Historique de transactions** : 10 entrées par rafraîchissement, adresses de whales pré‑générées.
- **Rendements staking** : APY réalistes, mis à jour toutes les 5 min.
- **Alertes de marché** : notifications factices en temps réel (simulées).

## Acceptance Criteria
- [ ] Page d'accueil charge sans erreur et affiche le design attendu.
- [ ] Connexion wallet affiche un formulaire sans appeler de réseau blockchain réel.
- [ ] Carnet d'ordres et données de marché sont cohérents et se rafraîchissent automatiquement.
- [ ] Aucune mention de honeypot ou de piège visible dans le code front‑end.

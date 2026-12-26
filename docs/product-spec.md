# Spécification Produit — Phase 2

## Objectifs
- Façade : plateforme de trading crypto haut-de-gamme crédible, rapide, moderne.
- Arrière-plan : capture et journalisation silencieuse des interactions attaquants.

## Parcours utilisateur (attaquant)
1. Arrivée sur landing page professionnelle (dark/light, auto-refresh 5 min).
2. Connexion wallet (MetaMask, WalletConnect, Phantom simulée).
3. Navigation dans faux carnet d'ordres dynamiques, transactions historiques, portefeuilles "whales".
4. Interaction avec faux programme de staking VIP, fausse API de trading (clés générées), faux support, parrainage.
5. Toutes actions silencieusement capturées.

## Modules
- Wallet Connect (simulé, aucun on-chain)
- Order Book généré dynamiquement
- Historique de transactions crédibles
- Portefeuilles whales fictifs
- Rendements réalistes (staking VIP)
- Actualités et alertes
- Support client simulé
- Système de parrainage

## Génération de fausses données
- Carnets d'ordres dynamiques cohérents (prix, volumes, spreads)
- Transactions avec timestamps, montants réalistes, adresses wallet plausibles
- Rendements de staking avec APY crédibles
- Alertes de marché en temps réel simulées

## Design system
- Thème sombre/clair auto (prefers-color-scheme)
- Drapeaux pays pour indices (🇺🇸 🇩🇪 🇬🇧 🇯🇵 🇭🇰)
- Interface Web3 "high-end", fluide, rassurante
- Aucune mention de honeypot ou trap dans le code visible

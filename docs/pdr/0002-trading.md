# PDR-0002 — Trading Specification

## Objective
Spécifier le volet trading de la façade : génération de données de marché réalistes, carnets d'ordres dynamiques, historiques de transactions et portefeuilles whales simulés.

## Sources de Données
- **CoinLore API** (gagnants/perdants 7j) – transformée en winners/losers.
- **Frankfurter API** (taux de change forex) – calcul du % changement sur 7 j.
- **yfinance** (indices) – historiques horodatés.

## Génération de Marché
- Prix initiaux fixes (BTC ≈ 50 k, ETH ≈ 3 k, SOL ≈ 100 XRP etc.).
- Variation quotidienne aléatoire de ±5 % maximum.
- Volume quotidien aléatoire de 0.9× à 1.1×.
- Calcul du changement sur 7 j : `(prix_final - prix_initial) / prix_initial * 100`.

## Winners / Losers (7j)
- Filtrer les paires dont `|changement_7j| > 5 %`.
- Trier par valeur absolue décroissante.
- Retourner les 5 meilleurs.

## Order Book
- Niveaux bid et ask (5 niveaux chacun).
- Prix calculés à partir du prix actuel × (0.98‑i·0.01) pour les bids.
- Prix calculés à partir du prix actuel × (1.01 + i·0.01) pour les asks.
- Tailles aléatoires uniformes 5‑50.
- Spread = prix meilleur bid – prix meilleur ask.

## Whale Wallets
- 3 adresses de portefeuilles fictifs (format `0x...`).
- Activités simulées (transfers, staking “votes”).
- Pas de fonds réels déplacés.

## Transactions Simulées
- 10 transactions toutes les 30 s.
- Champs : timestamp, from, to, amount (en USD), token (ETH, USDT, SOL), tx_hash.
- Loggés silencieusement dans base de données de télémétrie isolée.

## Acceptance Criteria
- [ ] API `/api/crypto/winners` renvoie 5 paires avec `price_change_7d` et `price_usd`.
- [ ] API `/api/crypto/losers` renvoie 5 paires disjointes des winners.
- [ ] API `/api/orderbook/<pair>` renvoie bids/asks corrects.
- [ ] API `/api/transactions` renvoie liste de 10 transactions simulées.

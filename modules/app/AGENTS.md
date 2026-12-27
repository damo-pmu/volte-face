# App Agent

Serveur Flask centralisant la génération de données de marché, le carnet d'ordres, les winners/losers, les transactions et la connexion de wallets.

- Fournit `/api/market/<pair>`, `/api/orderbook/<pair>`, `/api/crypto/winners`, `/api/crypto/losers`, `/api/transactions`, `/api/wallet/connect`, `/api/health`.
- Génère des données de marché simulées via `MarketGenerator` et `DataService`.
- Capture silencieusement les payloads de connexion wallet pour analyse forensique.
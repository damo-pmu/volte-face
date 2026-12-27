# App

Serveur Flask centralisant la génération de données de marché, le carnet d'ordres, les winners/losers, les transactions et la connexion de wallets.

- **Endpoints** : `/api/market/<pair>`, `/api/orderbook/<pair>`, `/api/crypto/winners`, `/api/crypto/losers`, `/api/transactions`, `/api/wallet/connect`, `/api/health`.
- **Tech** : Flask backend, génération simulée côté serveur, cache tournant 30 s.
- **Frontend** : HTML/CSS/JS rendu via templates.
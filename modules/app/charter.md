# App — Charter

## Périmètre
- Serveur Flask centralisant la génération de données de marché, le carnet d'ordres, les winners/losers, les transactions et la connexion de wallets.
- Endpoints publics : `/api/market/<pair>`, `/api/orderbook/<pair>`, `/api/crypto/winners`, `/api/crypto/losers`, `/api/transactions`, `/api/wallet/connect`, `/api/health`.

## Responsabilités
- Classe `MarketGenerator` et `DataService` dans `data_generator.py`.
- Endpoints Flask : `app/main.py` (`/api/market/<path:pair>`, `/api/orderbook/<path:pair>`, `/api/crypto/winners`, `/api/crypto/losers`, `/api/transactions`, `/api/wallet/connect`, `/api/health`).
- Mise en cache tournante des données toutes les 30 s via thread arrière-plan.
- Capture silencieuse des payloads de connexion wallet pour analyse forensique.

## Critères d'acceptation
- [ ] `nstack doctor` validé sur le module (pas de gap Gx).
- [ ] Endpoint `/api/market/BTC/USDT` renvoie un JSON valide avec prix + volume.
- [ ] Endpoint `/api/crypto/winners` renvoie les 5 top winners 7 j.
- [ ] Endpoint `/api/crypto/losers` renvoie les 5 top losers 7 j.
- [ ] UI responsive, accessible, et conforme aux critères de design (UX high‑end).
- [ ] Pas de dépendance globale (tout dans venv).
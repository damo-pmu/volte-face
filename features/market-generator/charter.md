# Market Generator — Charter

## Périmètre
- Génération de données de marché réalistes (prix, volume, carnets d'ordres)
- Fourniture d'endpoints API publics : `/api/market/<pair>`, `/api/orderbook/<pair>`
- Simulation de whales et de mouvements de prix ±5%/jour

## Responsabilités
- Classe `MarketGenerator` dans `data_generator.py`
- Endpoints Flask : `app/main.py` (`/api/market/<path:pair>`, `/api/orderbook/<path:pair>`)
- Données JSON servies au frontend via fetch API

## Critères d'acceptation
- [ ] `nstack doctor` validé sur le module (pas de gap Gx)
- [ ] Endpoint `/api/market/BTC/USDT` renvoie un JSON valide avec prix + volume
- [ ] Données tournent sur port 5000 avec rafraîchissement toutes les 30 s
- [ ] Pas de dépendance globale (tout dans venv)
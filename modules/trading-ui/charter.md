# Trading UI — Charter

## Périmètre
- Affichage du carnet d'ordres (bids/asks) avec dynamique des prix.
- Affichage des winners/losers crypto sur 7 jours.
- Interface responsive, dark/light theme support.
- Intégration avec les endpoints API du backend (`/api/trading-ui`, `/api/crypto/winners`, `/api/crypto/losers`).

## Responsabilités
- Classe `TradingUI` dans `frontend/main.js` (ou équivalent).
- Endpoints API : `/api/trading-ui/market`, `/api/trading-ui/winners`, `/api/trading-ui/losers`.
- Gestion de l'état local du carnet d'ordres et des données de marché.
- Interface utilisateur interactive (connect, disconnect, place order simulation).

## Critères d'acceptation
- [ ] `nstack doctor` validé sur le module (pas de gap Gx).
- [ ] Endpoint `/api/trading-ui/market` renvoie un JSON valide avec bid/ask levels.
- [ ] Endpoint `/api/trading-ui/winners` renvoie les 5 top winners 7d.
- [ ] Endpoint `/api/trading-ui/losers` renvoie les 5 top losers 7d.
- [ ] UI responsive, accessible, et conforme aux critères de design (UX high-end).
- [ ] Pas de dépendance globale (tout dans venv).
# Threat Model — Phase 2

## Vecteurs d'attaque ciblés
- Scammers Web3 (phishing wallet, signatures malveillantes)
- Bots automatisés (scraping, injection API, brute force)
- Acteurs malveillants assistés par IA (reconnaissance automatisée, exploitation de failles connues)

## Mécanismes de détection (canaries)
- Endpoints API déguisés (analytics, web3-proxy)
- Formulaires de connexion wallet capturant adresses et signatures
- Faux endpoints de retrait / transfert (déclenchent alertes)
- Canary tokens dans les réponses API

## Architecture de télémétrie
- Journalisation silencieuse : IP, User-Agent, empreinte navigateur, adresses connectées, payloads
- Base de données isolée et sécurisée
- Horodatage et intégrité (signatures/hash des logs pour transmission aux autorités)
- Obfuscation légère des endpoints de télémétrie dans le frontend

## OPSEC
- Aucune transaction on-chain réelle
- Simulations côté serveur/client uniquement
- Code source front-end ne révèle pas la nature du système de télémétrie
- Respect des standards légaux pour l'intégrité des preuves

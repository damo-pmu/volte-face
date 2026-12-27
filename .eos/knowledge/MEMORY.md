# Mémoire technique — projet volte-face (crypto_honey)

## Référentiel produit & architecture
- Nom du dépôt : volte-face (damo-pmu/volte-face, GitHub)
- Framework : NapkinStack / Engineering OS v0.51.0
- Statut du projet : unframed (pas de charte acceptée)
- Modules : aucun (aucun MANIFEST.yaml détecté)
- Artefacts côtés :
  - AGENTS.md, README.md, CONTRIBUTING.md, SECURITY.md, .copier-answers.yml, .mcp.json, .pre-commit-config.yaml
  - Dossiers : app/, docs/, features/, modules/

## Identités nstack agent actives
- Aucune identité configurée (agents: none dans .copier-answers.yml)

## Erreurs CI / fitness / pre-commit rencontrées & correctifs
- nstack doctor : pre-commit hooks non installés → corrigé (`pre-commit install`)
- nstack plan / fitness : projet unframed, pas de charte, pas de module — pas d'erreur, état attendu pour un nouveau clone

## État courant & prochaines étapes
- Environnement local prêt : venv activé, napkinstack 0.51.0 installé, nstack disponible
- Pas de token GH configuré : GitHub non vérifié (settings non appliqués)
- Étape suivante : charte du projet (framing) via .nstack/playbooks/framing.md, puis création des modules et MANIFEST.yaml

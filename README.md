# commandes-restaurant

Projet de Génie Logiciel — **Sujet 22 : Restaurant — prise des commandes en salle**.

## Contexte
Un restaurant de cuisine tunisienne en centre-ville : 18 tables, 4 serveurs, 2 cuisiniers dont un chef, une caissière et le propriétaire.

## Structure du dépôt
- `tp/` : livrables des séances de TP (`tp/TP1-cadrage.md`, `tp/TP2-reponses.md`)
- `docs/` : documentation du projet (`docs/exigences.md`, `docs/backlog.md`)
- `docs/adr/` : décisions d’architecture (`docs/adr/ADR-001-architecture-en-couches.md`)
- `docs/modeles/` : diagrammes UML éditables dans draw.io (`cas-utilisation.drawio.png`, `domaine.drawio.png`, `sequence-voir-disponibilites.drawio.png`, `sequence-ouvrir-table.drawio.png`, `sequence-saisir-commande.drawio.png`)
- `docs/api/` : contrat OpenAPI (`docs/api/openapi.yaml`)
- `docs/stories/` : User Stories du projet (`US-01` à `US-14`, avec `US-03` comme story principale)
- `app/` : code de l’application en couches (`modeles.py`, `depot.py`, `service.py`, `api.py`)
- `tests/` : tests automatisés `pytest` (exemples, critères d’acceptation et limites)
- `.github/workflows/ci.yml` : workflow d’intégration continue GitHub Actions

## Lancer les tests
```bash
pip install -r requirements.txt
pytest -v
```

# ADR-001 — Architecture en couches (monolithe modulaire)

**Statut :** Acceptée  
**Projet :** `commandes-restaurant/` (Sujet 22 — Prise des commandes en salle)

## Contexte
L’application doit permettre aux serveurs, cuisiniers, chef, caissière et propriétaire de gérer la prise de commandes en salle et à emporter, avec de nombreuses règles métier combinées (horaires et coupure cuisine, disponibilité des plats, réserve des 3 dernières portions pour la salle, formule du midi, fidélité client) et une exigence de rapidité aux heures de pointe.

## Décision
Adopter une architecture en 4 couches strictes au sein d’un monolithe en couches :
1. **API (`api`)** : reçoit les requêtes HTTP, valide le format des données et traduit le résultat du Service en code HTTP (`200`, `201`, `400`, `409`). Ne contient aucune règle métier.
2. **Service (`service`)** : applique toutes les règles métier (`RM-01` à `RM-13`, `REQ-F-*`) et orchestre les vérifications dans l’ordre (contrôles sans lecture avant les lectures en dépôt).
3. **Dépôt (`depot`)** : lit et enregistre les données métier (tables, plats, commandes, additions).
4. **Base de données / stockage** : persiste les entités du domaine.

Chaque couche n’appelle que la couche immédiatement inférieure : l’utilisateur ne parle qu’à l’API, et seul le Service accède au Dépôt.

## Solutions écartées
- Placer la logique métier dans les contrôleurs API ou dans des scripts SQL/base de données : cela mélange les responsabilités et empêche de tester les règles métier isolément sans serveur HTTP.
- Architecture microservices : surdimensionnée pour un restaurant unique (18 tables, 4 serveurs) et nuisible à la simplicité et à la latence.

## Conséquences
- Les règles métier sont centralisées dans le Service et directement testables unitairement au TP4 (un test par exemple et par critère d’acceptation de `US-03`).
- Tous les diagrammes de séquence doivent respecter strictement la hiérarchie `Acteur → API → Service → Dépôt`.

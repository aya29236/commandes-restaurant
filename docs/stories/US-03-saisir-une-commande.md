# US-03 — Saisir et envoyer une commande

En tant que serveur, je veux saisir une commande sur place (pour une table que j’ai ouverte) ou à emporter (au comptoir) et l’envoyer en cuisine
afin que les plats disponibles soient préparés aussitôt avec un total exact intégrant les remises applicables.

**Exigences liées :** REQ-F-01b, REQ-F-02, REQ-F-04, REQ-F-05, RM-01, RM-02, RM-04, RM-05, RM-06, RM-07, RM-08, RM-09, RM-10

## Exemples

Situation de départ (date du jour : **mardi 2 mars 2027**) :
- **Tables :** `T4` (4 places) ouverte par **Ali** (3 couverts) · `T7` (4 places) ouverte par **Salma** (2 couverts) · `T9` (6 places) **non ouverte**
- **Carte permanente :**
  - `Brik à l'œuf` (Entrée, `6,000 DT`) : disponible
  - `Salade tunisienne` (Entrée, `7,000 DT`) : **épuisé** (RM-06)
  - `Citronnade` (Boisson, `4,000 DT`) : disponible
  - `Eau minérale 1L` (Boisson, `2,500 DT`) : disponible
  - `Ojja fruits de mer` (Plat de la carte, `24,000 DT`) : disponible
- **Plats du jour :**
  - `Couscous agneau` (`18,000 DT`) : 20 portions préparées, 14 commandées en cours, 1 annulée **avant** démarrage, 1 annulée **après** démarrage → **5 portions restantes** (RM-05)
  - `Kamounia` (`16,000 DT`) : 10 portions préparées, 7 commandées → **3 portions restantes**
- **Fidélité (fenêtre des 60 jours précédents : 1er janvier au 1er mars 2027) :**
  - `22111000` : 10 commandes payées dans la fenêtre → **éligible** (10 % après formule)
  - `29888777` : 9 commandes payées dans la fenêtre (et 2 payées le 27 décembre 2026, soit > 60 jours) → **non éligible**

| # | Demande | Décision | Code HTTP | Règle |
|----|----------------------------------------------------------------------------------------------------|----------|-----------|--------------------------------------------|
| 1 | Ali, Table `T4`, mardi 12h30 : 1 Couscous agneau | Acceptée (`18,000 DT`) | 201 | REQ-F-01b, REQ-F-02, RM-05 : cas nominal (reste 5 portions) |
| 2 | Ali, Table `T4`, **lundi** 12h30 : 1 Couscous agneau | Refusée | 400 | RM-01 : restaurant fermé le lundi |
| 3 | Ali, Table `T4`, mardi **14h29** : 1 Ojja fruits de mer | Acceptée (`24,000 DT`) | 201 | RM-02 : dernière minute acceptée le midi |
| 4 | Ali, Table `T4`, mardi **14h30** : 1 Ojja fruits de mer | Refusée | 400 | RM-02 : coupure cuisine midi à 14h30 |
| 5 | Ali, Table `T4`, mardi **22h30** : 1 Ojja fruits de mer | Refusée | 400 | RM-02 : coupure cuisine soir à 22h30 |
| 6 | **Ali**, Table `T7` (ouverte par Salma), mardi 13h00 : 1 Eau minérale 1L | Refusée | 400 | RM-04 : table ouverte par un autre serveur |
| 7 | Ali, Table `T9` (**non ouverte**), mardi 13h00 : 1 Eau minérale 1L | Refusée | 400 | RM-04 : table non ouverte |
| 8 | Ali, Table `T4`, mardi 13h00 : 1 Salade tunisienne (épuisée) + 1 Citronnade | Refusée | 409 | REQ-F-04, RM-06, RM-07 : plat épuisé, toute la commande refusée |
| 9 | Salma, **À emporter**, mardi 13h00 : 2 Couscous agneau | Acceptée (`36,000 DT`) | 201 | REQ-F-05, RM-04, RM-08 : tout serveur peut saisir à emporter ; 5 − 2 = 3 restantes |
| 10 | Salma, **À emporter**, mardi 13h00 : 3 Couscous agneau | Refusée | 409 | REQ-F-05, RM-08 : à emporter ne prend pas les 3 dernières portions |
| 11 | Ali, Table `T4`, mardi 13h00 : 5 Couscous agneau | Acceptée (`90,000 DT`) | 201 | REQ-F-05, RM-08 : une table peut prendre les 5 dernières portions |
| 12 | Ali, Table `T4`, mardi 13h00 : 6 Couscous agneau | Refusée | 409 | REQ-F-04, RM-05 : stock restant = 5 (l'annulée après début reste déduite) |
| 13 | Ali, Table `T4`, mardi **12h45** : 2 Brik + 3 Couscous agneau + 2 Citronnade | Acceptée (`66,000 DT`) | 201 | RM-09 : 2 formules du midi (74,000 − 8,000 DT) |
| 14 | Ali, Table `T4`, mardi **20h00** : 1 Brik + 1 Couscous agneau + 1 Citronnade | Acceptée (`28,000 DT`) | 201 | RM-09 : pas de formule le soir |
| 15 | Ali, Table `T4`, **samedi 12h45** : 1 Brik + 1 Couscous agneau + 1 Citronnade | Acceptée (`28,000 DT`) | 201 | RM-09 : pas de formule le week-end (mardi–vendredi uniquement) |
| 16 | Ali, Table `T4`, mardi **12h45**, tél. `22111000` : 1 Brik + 1 Couscous agneau + 1 Citronnade | Acceptée (`21,600 DT`) | 201 | RM-09 + RM-10 : 28,000 − 4,000 = 24,000, puis −10 % fidélité = 21,600 DT |
| 17 | Salma, **À emporter**, mardi **12h45**, tél. `29888777` : 1 Brik + 1 Ojja + 1 Eau minérale | Acceptée (`32,500 DT`) | 201 | RM-09 (Ojja hors plat du jour) + RM-10 (< 10 commandes dans les 60j précédents) |

## Critères d'acceptation
- [x] Étant donné qu’il est mardi 12h30, qu’Ali a ouvert la table T4 (3 couverts) et qu’il reste 5 portions de Couscous agneau, quand Ali valide une commande pour T4 contenant 1 Couscous agneau (18,000 DT), alors la commande est acceptée avec un total de 18,000 DT, transmise aussitôt en cuisine, et il reste 4 portions de Couscous agneau.
- [x] Étant donné qu’il est mardi 14h30 et qu’Ali a ouvert la table T4, quand Ali tente de valider une commande pour T4 contenant 1 Ojja fruits de mer, alors la commande est refusée et un message indique que la cuisine ne prend plus de commandes à cette heure.
- [x] Étant donné que la table T7 a été ouverte par Salma, quand Ali tente de valider une commande pour T7 le mardi à 13h00, alors la commande est refusée et un message indique que la table est gérée par un autre serveur.
- [x] Étant donné que la Salade tunisienne est marquée épuisée et que la Citronnade est disponible, quand Ali tente de valider pour T4 le mardi à 13h00 une commande contenant 1 Salade tunisienne et 1 Citronnade, alors toute la commande est refusée (y compris la Citronnade) et aucun plat n’est envoyé en cuisine.
- [x] Étant donné qu’il reste 5 portions de Couscous agneau le mardi à 13h00, quand Salma saisit une commande à emporter de 3 Couscous agneau, alors la commande est refusée pour préserver les 3 dernières portions aux clients sur place ; quand elle en saisit 2, la commande est acceptée avec un total de 36,000 DT.
- [x] Étant donné qu’il est mardi 12h45 et qu’Ali a ouvert T4, quand il valide pour T4 une commande de 2 Brik à l’œuf (6,000 DT pièce), 3 Couscous agneau (18,000 DT pièce) et 2 Citronnades (4,000 DT pièce), alors 2 formules du midi (8,000 DT de remise) sont appliquées et le total calculé vaut 66,000 DT.
- [x] Étant donné que le client `22111000` possède 10 commandes payées entre le 1er janvier et le 1er mars 2027, quand Ali valide pour T4 le mardi 2 mars 2027 à 12h45 une commande de 1 Brik à l’œuf, 1 Couscous agneau et 1 Citronnade sous ce numéro, alors la remise formule de 4,000 DT est appliquée en premier (24,000 DT), puis la remise fidélité de 10 % (2,400 DT), pour un total final de 21,600 DT.

## Questions ouvertes
- **Fenêtre de fidélité le jour même :** pour une commande passée le jour `J`, les commandes payées plus tôt le même jour `J` s’ajoutent-elles à la fenêtre `[J-60, J-1]` illustrée par le client (R9 : 31 décembre au 28 février pour le 1er mars) ? Hypothèse retenue en attendant confirmation : on compte uniquement les 60 jours précédents `[J-60, J-1]` inclus.
- **Portée des remises sur une table à plusieurs commandes :** si une table passe plusieurs commandes successives durant le même repas, les formules du midi et la remise fidélité s’appliquent-elles commande par commande ? Hypothèse retenue d’après R2, R5 et R9 (« dans une même commande », « sur sa commande ») : calcul par commande.
- **Horodatage limite (14h29 / 22h29) :** si un serveur commence la saisie à 14h28 et la valide à 14h30, c’est l’heure de validation qui fait foi (refus à 14h30).

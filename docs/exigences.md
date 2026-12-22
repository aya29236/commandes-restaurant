# Exigences — Restaurant : prise des commandes en salle (v2)

**Sujet :** Sujet 22 — Restaurant : prise des commandes en salle (`commandes-restaurant/`)  
**Sources :** Demande initiale (P1–P14) et Réponses du client (R1–R14)

> **Règle :** Une réponse du client est une source valable au même titre que la demande initiale. Tout ce qui n’apparaît ni dans la demande ni dans R1 à R14 reste une hypothèse ou une question ouverte.

---

## Exigences fonctionnelles

- **REQ-F-01a** — Le système doit permettre à un serveur d’ouvrir une table en indiquant le nombre de couverts (dans la limite des places de la table). *(modifiée — R2 ; issue de REQ-F-01)*
- **REQ-F-01b** — Le système doit permettre à un serveur de saisir une commande pour une table qu’il a ouverte ou une commande à emporter (sans table, prise au comptoir), et en calculer le total (somme des prix des plats moins les remises). *(modifiée — R1, R2, R10 ; remplace REQ-F-01)*
- **REQ-F-02** — Le système doit transmettre immédiatement toute commande validée à la cuisine. *(inchangée, précisée — R2, R13)*
- **REQ-F-03a** — Le système doit permettre au chef de saisir chaque matin les plats du jour (nom, prix et nombre de portions préparées). *(modifiée — R4, R6, R10 ; remplace REQ-F-03)*
- **REQ-F-03b** — Le système doit permettre au chef de marquer un plat de la carte comme épuisé ou de nouveau disponible. *(modifiée — R4, R6, R10 ; remplace REQ-F-03)*
- **REQ-F-04** — Le système doit refuser toute commande complète dès qu’au moins une ligne concerne un plat de la carte marqué épuisé ou un plat du jour dont la quantité demandée dépasse les portions restantes. *(modifiée — R4)*
- **REQ-F-05** — Le système doit garantir la priorité des clients sur place en empêchant une commande à emporter de prendre les 3 dernières portions restantes d’un plat du jour. *(modifiée — R8)*
- **REQ-F-06a** — Le système doit permettre à la caissière d’afficher l’addition d’une table ou d’une commande à emporter, sans pouvoir modifier les commandes. *(modifiée — R6, R10 ; remplace REQ-F-06)*
- **REQ-F-06b** — Le système doit permettre à la caissière d’encaisser une commande à emporter au comptoir ou l’addition d’une table, puis de fermer cette table. *(modifiée — R6 ; remplace REQ-F-06)*
- **REQ-F-07** — Le système doit permettre uniquement au propriétaire de consulter, par jour et par service, le chiffre d’affaires encaissé après remises, le nombre de couverts, le ticket moyen en salle et le montant des pertes. *(modifiée — R11)*
- **REQ-F-08** — Le système doit permettre à un serveur de consulter la disponibilité des tables et des plats (plats de la carte disponibles/épuisés et portions restantes des plats du jour). *(nouvelle — R2, R4)*
- **REQ-F-09** — Le système doit permettre aux cuisiniers de consulter les commandes reçues en cuisine et d’indiquer qu’un plat est commencé. *(nouvelle — R3, R13)*
- **REQ-F-10** — Le système doit permettre d’annuler une ligne de plat tant que la cuisine ne l’a pas commencée, en remettant sa portion en disponibilité. *(nouvelle — R3)*
- **REQ-F-11** — Le système doit permettre uniquement au propriétaire d’annuler un plat déjà commencé en cuisine, en le comptabilisant comme perte à son prix. *(nouvelle — R3, R10, R11)*
- **REQ-F-12** — Le système doit permettre uniquement au propriétaire d’accorder une remise exceptionnelle d’au plus 15 % sur une addition. *(nouvelle — R10)*
- **REQ-F-13** — Le système doit permettre d’importer la carte avec ses prix ainsi que la liste des tables avec leurs places depuis le tableur du propriétaire. *(nouvelle — R13)*

---

## Règles métier

- **RM-01** — Le restaurant sert du mardi au dimanche et est fermé le lundi ; aucune commande ne peut être prise le lundi. *(nouvelle — R5)*
- **RM-02** — La cuisine prend les commandes uniquement de 12h00 à 14h29 pour le service du midi (fermeture à 15h00) et de 19h00 à 22h29 pour le service du soir (fermeture à 23h00) ; à 14h30 et 22h30 précises, la commande est refusée. *(nouvelle — R5, R12)*
- **RM-03** — À l’ouverture d’une table, le nombre de couverts saisi doit être au moins 1 et au plus égal au nombre de places de la table. *(nouvelle — R2)*
- **RM-04** — Un serveur ne peut saisir des commandes que pour les tables qu’il a lui-même ouvertes ; tout serveur peut saisir une commande à emporter (sans table). *(nouvelle — R2, R10)*
- **RM-05** — Les plats du jour ne figurent pas sur la carte ; le stock restant d’un plat du jour vaut : portions préparées le matin moins portions déjà commandées ce jour-là, sauf les lignes annulées avant d’être commencées. *(nouvelle — R4)*
- **RM-06** — Un plat de la carte est toujours disponible sauf s’il est marqué épuisé par le chef. *(nouvelle — R4)*
- **RM-07** — Une commande est atomique : si une seule ligne n’est pas disponible, toute la commande est refusée. *(nouvelle — R4)*
- **RM-08** — Priorité sur place : une commande à emporter ne prend jamais les 3 dernières portions d’un plat du jour (`quantité <= max(0, portions_restantes - 3)`), alors qu’une table peut prendre toutes les portions restantes. *(nouvelle — R8)*
- **RM-09** — Formule du midi (du mardi au vendredi uniquement, au service du midi) : dans une même commande, chaque trio composé d’une entrée, d’un plat du jour et d’une boisson donne 4,000 DT de remise. *(nouvelle — R5)*
- **RM-10** — Fidélité client : un client qui donne son numéro de téléphone et possède déjà, sous ce numéro, au moins 10 commandes payées dans les 60 jours précédents (`[J-60 jours, J-1 jour]`, y compris plusieurs le même jour) bénéficie de 10 % de remise sur sa commande, calculée après la remise de formule. *(nouvelle — R9)*
- **RM-11** — Il n’y a pas de modification d’une ligne de commande : on annule la ligne et on en saisit une nouvelle. *(nouvelle — R3)*
- **RM-12** — Une remise exceptionnelle accordée par le propriétaire sur une addition est d’au plus 15 %. *(nouvelle — R10)*
- **RM-13** — Le chiffre d’affaires correspond au total encaissé après toutes les remises, et le ticket moyen en salle est égal au chiffre d’affaires des tables divisé par le nombre de couverts. *(nouvelle — R11)*

---

## Exigences non fonctionnelles

- **REQ-NF-01** — Le système doit être rapide, particulièrement aux heures de pointe. *(inchangée — P14)*

---

## Hors périmètre v1 (avec source)

- Livraisons à domicile — R1
- Réservations de tables — R1
- Modification d’une ligne de commande existante — R3
- Commande par le client lui-même depuis son téléphone à table — R14 *(gardée au backlog en `Won't`)*
- Gestion des stocks d’ingrédients, fiches techniques et commandes fournisseurs — Demande initiale (hors périmètre initial, non demandé dans R1–R14)
- Gestion RH et comptabilité générale — Demande initiale (hors périmètre initial, non demandé dans R1–R14)

---

## Questions ouvertes

- **Partage de l’addition d’une table entre plusieurs clients** — R7 : le client n’a pas encore décidé.
- **Indicateurs quantifiés de rapidité et définition des heures de pointe (`REQ-NF-01`)** — non encore tranchés dans R1–R14.
- **Détails d’exploitation à confirmer si besoin lors du raffinement :**
  - Pour la fidélité (`RM-10`), les commandes payées plus tôt le jour même `J` comptent-elles également, ou strictement la fenêtre des 60 jours précédents `[J-60, J-1]` comme dans l’exemple du client (31 décembre au 28 février pour le 1er mars) ?
  - Si plusieurs commandes sont saisies pour une même table, la formule du midi (`RM-09`) et la remise fidélité (`RM-10`) s’appliquent-elles par commande ou sur le cumul à l’addition ?
  - Un autre serveur (ou le propriétaire) peut-il annuler un plat non commencé sur une table ouverte par un collègue absent ?
  - En cas de remise exceptionnelle (`RM-12`) sur une addition contenant déjà une remise formule/fidélité, se calcule-t-elle sur le montant restant après ces remises ?

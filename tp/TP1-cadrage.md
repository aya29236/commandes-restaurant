# TP1 — Cadrage du projet : Prise des commandes en salle (Sujet 22)

**Sujet :** Sujet 22 — Restaurant : prise des commandes en salle  
**Client :** Un restaurant de cuisine tunisienne en centre-ville (18 tables, 4 serveurs, 2 cuisiniers dont un chef, une caissière et le propriétaire)  
**Dossier du projet :** `commandes-restaurant/`  
**Équipe :** `Aya Fayachi`

---

## Référentiel de la demande client :

- **Contexte :** Un restaurant de cuisine tunisienne en centre-ville : 18 tables, 4 serveurs, 2 cuisiniers dont un chef, une caissière et le propriétaire.
- **P1 :** « Notre restaurant prend encore les commandes sur des carnets. »
- **P2 :** « Les bons se perdent entre la salle et la cuisine, des clients commandent des plats déjà épuisés, et les additions comportent des erreurs. »
- **P3 :** « Nous voulons une application de commande. »
- **P4 :** « Les serveurs doivent prendre les commandes à table et les envoyer en cuisine. »
- **P5 :** « Le chef doit gérer les plats du jour. »
- **P6 :** « La caissière gère les additions. »
- **P7 :** « Le propriétaire veut suivre l’activité du restaurant. »
- **P8 :** « On ne doit jamais accepter un plat qui n’est plus disponible. »
- **P9 :** « Les clients sur place doivent passer avant les commandes à emporter. »
- **P10 :** « Les formules doivent être appliquées correctement, et nos clients fidèles doivent être récompensés. »
- **P11 :** « Des plats sont annulés après avoir été préparés, et cela coûte cher. »
- **P12 :** « Les serveurs souhaitent prendre des commandes jusqu’à la fermeture. »
- **P13 :** « Le chef, lui, voudrait que la cuisine s’arrête une heure avant. »
- **P14 :** « L’application doit être rapide, surtout aux heures de pointe. »


---

## 1. Vision

### Q1 — Problème métier et phrase orientée solution

- **Problème métier :**  
  La gestion manuelle actuelle des commandes sur carnets entraîne la perte de bons entre la salle et la cuisine, l’acceptation de plats déjà épuisés, des annulations coûteuses de plats après préparation et des erreurs dans le calcul des additions.

- **Phrase de la demande qui décrit déjà une solution plutôt que le problème :**  
  **P3 : « Nous voulons une application de commande. »**  
  Cette phrase exprime directement le choix d’une solution technique (« une application ») au lieu de décrire le problème organisationnel et métier à résoudre.

---

### Q2 — Parties prenantes

#### Parties prenantes citées explicitement

| Partie prenante | Statut |  Attente  |

| **Serveurs** (4 personnes) | Explicite (Contexte, P4, P12) | Prendre facilement les commandes à table (18 tables), les transmettre sans perte en cuisine, éviter de proposer des plats épuisés et continuer à prendre des commandes jusqu’à la fermeture (attente en conflit avec le chef). |
| **Chef cuisinier** (1 personne) | Explicite (Contexte, P5, P11, P13) | Recevoir les commandes fiablement, gérer les plats du jour, éviter le gaspillage dû aux plats annulés après préparation et arrêter l’activité de la cuisine une heure avant la fermeture (attente en conflit avec les serveurs). |
| **Second cuisinier** (« 2 cuisiniers dont un chef ») | Explicite (Contexte) | Préparer les commandes reçues en cuisine. *(Son rôle exact dans le système — consultation seule, mise à jour d’état — reste à valider.)* |
| **Caissière** (1 personne) | Explicite (Contexte, P6, P10) | Gérer les additions sans erreurs de calcul, en appliquant correctement les formules et les récompenses de fidélité. |
| **Propriétaire** | Explicite (Contexte, P7, P11) | Suivre l’activité du restaurant, réduire les pertes financières (annulations après préparation, erreurs d’addition) et fidéliser la clientèle. |
| **Clients sur place** (18 tables) | Explicite (P2, P8, P9) | Être servis en priorité par rapport aux commandes à emporter, ne pas commander de plats déjà épuisés et obtenir une addition exacte. |
| **Clients fidèles** | Explicite (P10) | Voir leur fidélité reconnue et récompensée lors de leur passage. |
| **Clients à emporter** | Explicite indirectement (P9) | Passer des commandes à emporter, tout en respectant la priorité donnée aux clients sur place. |


---

### Q3 — Objectifs SMART (avec valeurs à valider)

- **OBJ-01** — Réduire le nombre de bons de commande perdus entre la salle et la cuisine de `[valeur actuelle à mesurer]` à `[valeur cible à valider]` d’ici `[délai à valider]`.
- **OBJ-02** — Réduire le taux d’erreurs sur les additions (y compris l’application des formules) de `[valeur actuelle à mesurer]` à `[valeur cible à valider]` d’ici `[délai à valider]`.
- **OBJ-03** — Réduire le nombre (ou le coût) de plats commandés alors qu’ils sont épuisés et de plats annulés après préparation de `[valeur actuelle à mesurer]` à `[valeur cible à valider]` d’ici `[délai à valider]`.

---

### Q4 — Objectif du client le plus difficile à mesurer

L’exigence la plus difficile à mesurer en l’état est **la rapidité aux heures de pointe** (P14 : *« L’application doit être rapide, surtout aux heures de pointe »*), ainsi que la satisfaction de l’attente **« nos clients fidèles doivent être récompensés »** (P10) et **« suivre l’activité »** (P7).

En particulier, concernant **la rapidité** :
- Le terme **« rapide »** est subjectif et ne précise pas ce qu’il faut mesurer : s’agit-il du temps de réponse technique de l’interface, du nombre de manipulations pour saisir une commande, ou du délai de transmission vers la cuisine ?
- La notion d’**« heures de pointe »** n’est pas définie (horaires exacts, nombre simultané de serveurs actifs ou de commandes par minute).

Pour rendre cet objectif mesurable, il faut définir avec le client un ou plusieurs indicateurs précis (ex. temps moyen de saisie et d’envoi d’une commande complète, temps d’affichage en cuisine) et faire valider les valeurs cibles.

---

## 2. Périmètre

### Q5 — Ce que l’on sait et ce que l’on ne sait pas


| Élément | Catégorie | Justification |

| Prise de commandes à table par les serveurs et envoi en cuisine | Dans le périmètre | P4 (« Les serveurs doivent prendre les commandes à table et les envoyer en cuisine. ») |
| Gestion des plats du jour par le chef | Dans le périmètre *(à préciser)* | P5 (« Le chef doit gérer les plats du jour. ») — verbe « gérer » ambigu |
| Gestion des additions par la caissière | Dans le périmètre *(à préciser)* | P6 (« La caissière gère les additions. ») — verbe « gère » ambigu |
| Suivi de l’activité du restaurant par le propriétaire | Dans le périmètre *(à préciser)* | P7 (« Le propriétaire veut suivre l’activité du restaurant. ») — indicateurs non précisés |
| Prise en compte des commandes à emporter | Dans le périmètre *(à préciser)* | P9 (« …avant les commandes à emporter. ») — mode de saisie non précisé |
| Refus de tout plat qui n’est plus disponible | Contrainte / Règle métier | P8 (« On ne doit jamais accepter un plat qui n’est plus disponible. ») |
| Priorité des clients sur place sur les commandes à emporter | Contrainte / Règle métier *(à préciser)* | P9 (« Les clients sur place doivent passer avant les commandes à emporter. ») |
| Application correcte des formules et récompense des clients fidèles | Contrainte / Règle métier *(à préciser)* | P10 (« Les formules doivent être appliquées correctement, et nos clients fidèles doivent être récompensés. ») |
| Limitation des annulations coûteuses de plats déjà préparés | Contrainte / Règle métier *(à préciser)* | P11 (« Des plats sont annulés après avoir été préparés, et cela coûte cher. ») |
| Rapidité de l’application, surtout aux heures de pointe | Contrainte / BNF *(à préciser)* | P14 (« L’application doit être rapide, surtout aux heures de pointe. ») |
| Capacité de la salle : 18 tables, 4 serveurs, 2 cuisiniers dont 1 chef, 1 caissière, 1 propriétaire | Contrainte | Contexte client |
| Chaque membre du personnel dispose d’un identifiant/compte propre selon son rôle | Hypothèse | à valider |
| Le restaurant possède une carte permanente en plus des plats du jour gérés par le chef | Hypothèse | à valider |
| Le restaurant dispose (ou s’équipera) de terminaux connectés en salle, en cuisine et en caisse | Hypothèse | à valider |
| Conflit horaire : les commandes s’arrêtent-elles à la fermeture (serveurs) ou 1 h avant (chef) ? | Point ouvert | à valider (conflit explicite P12 vs P13) |
| Quelles opérations exactes recouvrent « gérer les plats du jour » et « gérer les additions » ? | Point ouvert | à valider (P5, P6) |
| Comment suit-on la disponibilité d’un plat (décompte automatique de portions ou bascule manuelle en « épuisé ») ? | Point ouvert | à valider (P2, P8) |
| À partir de quel état et selon quelle autorisation peut-on annuler ou modifier un plat commandé ? | Point ouvert | à valider (P11) |
| Qui saisit les commandes à emporter et comment s’applique la priorité des clients sur place ? | Point ouvert | à valider (P9) |
| Quelles sont les règles des formules et du programme de fidélité (identification, seuil, récompense, cumul) ? | Point ouvert | à valider (P10) |
| Quel est le rôle exact du second cuisinier et quels indicateurs attend le propriétaire ? | Point ouvert | à valider (Contexte, P7) |
| Une authentification individuelle est-elle requise et sur quels équipements l’application tournera-t-elle ? | Point ouvert | à valider (lié aux hypothèses) |

---

### Q6 — Élément hors périmètre

-Gestion des stocks d’ingrédients, fiches techniques/recettes et commandes fournisseurs : la demande mentionne uniquement la gestion des « plats du jour » et le refus des plats indisponibles, jamais les matières premières ni les fournisseurs.
-Gestion RH et comptabilité générale (plannings des 4 serveurs/2 cuisiniers, congés, paie, déclarations fiscales) : aucune phrase n’évoque la gestion administrative ou comptable du personnel ; seul le suivi de l’activité du restaurant par le propriétaire est demandé.
-Paiement en ligne / intégration directe avec un TPE bancaire externe : la demande parle uniquement de « gérer les additions » sans mentionner de paiement à distance ni de connexion bancaire.
**des points ouverts:**
-Réservation de tables à l’avance (18 tables) : non mentionnée, donc à clarifier avec le client plutôt qu’à exclure sans confirmation.
-Commande à emporter à distance (téléphone ou en ligne) et livraison : comme le texte cite les « commandes à emporter », il faut demander au client comment elles sont prises au lieu de supposer qu’elles sont exclues ou incluses.

---

## 3. Exigences

### Q7 — Premières exigences et traçabilité


| ID | Exigence | Type (F / NF) | Source | Appréciation  |

| **REQ-F-01** | Le système doit permettre à un serveur d’enregistrer la commande d’une table. | F | P4 (« Les serveurs doivent prendre les commandes à table… ») | Acceptable comme exigence initiale. |
| **REQ-F-02** | Le système doit transmettre les commandes enregistrées vers la cuisine. | F | P4 (« …et les envoyer en cuisine. ») | Acceptable ; délai/format d’affichage à préciser. |
| **REQ-F-03** | Le système doit permettre au chef de gérer les plats du jour. | F | P5 (« Le chef doit gérer les plats du jour. ») | Acceptable comme exigence initiale, mais « gérer » est ambigu (à préciser). |
| **REQ-F-04** | Le système doit empêcher l’acceptation d’un plat qui n’est plus disponible lors de la prise de commande. | F | P8 (« On ne doit jamais accepter un plat qui n’est plus disponible. ») | Acceptable ; mécanisme de mise à jour de disponibilité à préciser. |
| **REQ-F-05** | Le système doit prioriser les commandes des clients sur place par rapport aux commandes à emporter. | F | P9 (« Les clients sur place doivent passer avant les commandes à emporter. ») | Acceptable ; règle concrète de priorisation à définir avec le client. |
| **REQ-F-06** | Le système doit permettre à la caissière de gérer les additions. | F | P6 (« La caissière gère les additions. ») | Acceptable comme exigence initiale, mais « gérer » est ambigu (calcul, formules P10, fidélité P10, encaissement…). |
| **REQ-F-07** | Le système doit permettre au propriétaire de consulter le suivi de l’activité du restaurant. | F | P7 (« Le propriétaire veut suivre l’activité du restaurant. ») | Acceptable ; indicateurs et périodicité à préciser. |
| **REQ-NF-01** | Le système doit être rapide, particulièrement aux heures de pointe. | NF | P14 (« L’application doit être rapide, surtout aux heures de pointe. ») | Besoin initial à raffiner ; non vérifiable en l’état. |

---

### Q8 — Critique de deux exigences :


1. **Exigence ambiguë — « Le système doit permettre au chef de gérer les plats du jour » (REQ-F-03) / « …à la caissière de gérer les additions » (REQ-F-06) :**
   - **Problème identifié :** Le verbe **« gérer »** est ambigu et non testable. Pour les plats du jour, s’agit-il d’ajouter, modifier, supprimer, fixer le prix, définir un nombre de portions ou simplement marquer un plat comme « épuisé » ? Pour les additions, s’agit-il uniquement de calculer et encaisser, ou aussi de diviser une note, appliquer des formules/remises, imprimer un ticket, corriger une erreur ?
   - **Version corrigée / Point ouvert à poser au client :** question client : *« Quelles opérations exactes doivent être incluses dans la gestion des plats du jour par le chef, et dans la gestion des additions par la caissière ? »*

---

### Q9 — Analyse de l’exigence « rapide, surtout aux heures de pointe »

- **Pourquoi cette expression n’est-elle pas vérifiable en l’état ?**  
  « Rapide » et « heures de pointe » sont des termes subjectifs et non quantifiés. Sans indicateur mesurable (ex. temps de réponse, temps de saisie, nombre de clics, charge simultanée) et sans seuil chiffré validé par le client, aucune équipe de test ne peut vérifier objectivement si l’exigence est satisfaite.

- **Questions à poser au client  :**
  1. Qu’entendez-vous par « rapide » : le temps de réponse de l’écran après une action, le temps total pour prendre et envoyer une commande, ou le délai d’arrivée en cuisine ?
  2. Quel temps maximum est acceptable pour enregistrer et envoyer la commande d’une table ?
  3. Combien d’étapes ou d’actions maximum souhaitez-vous pour ajouter un plat à une commande ?
  4. Quelles sont les tranches horaires correspondant aux « heures de pointe » et combien d’utilisateurs / commandes simultanés le système doit-il supporter ?

---

## 4. Analyse IA


### Q10 — Classement des propositions issues de l’analyse IA

| N° | Proposition de l’IA | Décision | Justification  |

| 1 | **Arbitrer le conflit horaire serveurs vs chef** : les serveurs veulent commander jusqu’à la fermeture mais le chef veut arrêter la cuisine 1 h avant. | **Acceptée** | Contradiction explicite entre P12 et P13 nécessitant une décision du client. |
| 2 | **Préciser les verbes « gérer »** pour les plats du jour (chef) et les additions (caissière). | **Acceptée** | Ambiguïté directement présente dans P5 et P6. |
| 3 | **Quantifier « rapide aux heures de pointe »** avec un indicateur et un seuil mesurable. | **Acceptée** | Besoin non fonctionnel présent en P14 mais non vérifiable en l’état. |
| 4 | **Encadrer l’annulation des plats** : préciser à quel stade de préparation un plat peut ou non être annulé. | **Acceptée** | Justifiée par P11 (*« Des plats sont annulés après avoir été préparés, et cela coûte cher »*). |
| 5 | **Suivi de disponibilité des plats** : décompte automatique d’un stock de portions vs marquage manuel « épuisé » par le chef. | **À valider** | P8 impose de refuser les plats indisponibles, mais la méthode de mise à jour n’est pas précisée. |
| 6 | **Règles des formules et de la fidélité** : définir la composition des formules, les critères de fidélité et le mode d’identification du client. | **À valider** | P10 demande l’application des formules et la récompense des clients fidèles, sans en donner les règles. |
| 7 | **Authentification et comptes utilisateurs** : créer des comptes individuels (PIN/mot de passe) pour chaque employé. | **À valider** | Les rôles sont cités (Contexte), mais le mode d’accès/authentification n’est pas précisé. |
| 8 | **Notifications SMS/e-mail automatiques** : envoyer un SMS au client quand sa commande à emporter est prête. | **Rejetée** *(comme exigence)* | Fonctionnalité et canal de notification inventés, absents de la demande. Peut au plus devenir une question ouverte. |
| 9 | **Matériel dédié (application iPad + écran KDS mural)** : imposer des tablettes iOS en salle et un écran tactile en cuisine. | **Rejetée** | Choix technique et matériel prématuré non demandé dans le texte. |
| 10 | **Module de réservation de tables en ligne et paiement par carte intégré**. | **Rejetée** | Fonctionnalités inventées sans aucun support dans la demande client. |
| 11 | **Gestion des stocks d’ingrédients et commandes fournisseurs** avec calcul automatique par recette. | **Rejetée** | Aucun support dans la demande ; hors du périmètre de la prise de commande. |

---

### Q11 — Proposition plausible mais inventée 

- **Exemple retenu :** *« Envoyer automatiquement un SMS de confirmation au client avec l’heure estimée de retrait pour les commandes à emporter »* (Proposition 8). *(Autre exemple équivalent : gestion automatique des stocks d’ingrédients par recette et alertes fournisseurs, Proposition 11.)*
- **Qu’est-ce qui la rend convaincante ?**
  - C’est une fonctionnalité très fréquente dans les applications modernes de restauration.
  - Elle paraît professionnelle, utile en apparence et en lien avec les « commandes à emporter » citées dans la demande.
  - Elle ne semble pas absurde a priori.
- **Pourquoi est-elle dangereuse si on l’accepte sans vérification ?**
  - Elle élargit artificiellement le périmètre du projet sans accord du client.
  - Elle impose une infrastructure externe (passerelle SMS payante, collecte et protection de données personnelles des clients).
  - Elle ajoute des règles métier, des écrans, des tests et des coûts de développement non demandés, au détriment des besoins prioritaires du restaurant.

---

### Q12 — Ambiguïté détectée grâce à l’IA

L’analyse systématique a particulièrement mis en évidence deux angles morts faciles à manquer lors d’une première lecture centrée sur la salle :
1. **L’origine et le canal des commandes à emporter** : P9 oppose « les clients sur place » aux « commandes à emporter », mais le texte ne dit jamais **qui** saisit les commandes à emporter (un serveur ? la caissière ? un client ?), **comment** elles arrivent (au comptoir ? par téléphone ?), ni **comment** se traduit concrètement leur priorité moindre en cuisine.
2. **Le rôle exact du second cuisinier et la frontière avec le chef** : le contexte indique « 2 cuisiniers dont un chef », mais seules les actions du chef (P5, P13) sont explicitées. Sans question au client, on risque soit d’oublier les droits du second cuisinier, soit de lui attribuer à tort les droits du chef.

---


**Chaîne minimale :** `BESOIN MÉTIER → OBJECTIF DU PROJET → EXIGENCE INITIALE → SOURCE DANS LA DEMANDE CLIENT`

| Besoin métier | Objectif du projet | Exigence initiale | Source dans la demande client |

| Éviter la perte des bons de commande entre la salle et la cuisine | **OBJ-01** (réduire les bons perdus) | **REQ-F-01** (enregistrer commande à table) & **REQ-F-02** (transmettre en cuisine) | P1, P2 (*« Les bons se perdent entre la salle et la cuisine »*), P4 |
| Empêcher la commande de plats épuisés et réduire le gaspillage | **OBJ-03** (réduire plats épuisés commandés & annulations coûteuses) | **REQ-F-03** (gérer plats du jour) & **REQ-F-04** (refuser plat indisponible) | P2 (*« des clients commandent des plats déjà épuisés »*), P5, P8, P11 |
| Supprimer les erreurs de facturation et appliquer formules/fidélité | **OBJ-02** (réduire le taux d’erreurs sur les additions) | **REQ-F-06** (gérer les additions, incluant formules et fidélité à préciser) | P2 (*« les additions comportent des erreurs »*), P6, P10 |
| Respecter l’ordre de priorité en service | *(Objectif de qualité de service à valider)* | **REQ-F-05** (prioriser clients sur place vs à emporter) | P9 (*« Les clients sur place doivent passer avant les commandes à emporter. »*) |
| Disposer d’une vision claire de l’activité du restaurant | *(Objectif de pilotage à valider)* | **REQ-F-07** (consulter suivi d’activité) | P7 (*« Le propriétaire veut suivre l’activité du restaurant. »*) |
| Assurer un service fluide aux heures d’affluence | *(Objectif de performance à valider)* | **REQ-NF-01** (rapidité aux heures de pointe) | P14 (*« L’application doit être rapide, surtout aux heures de pointe. »*) |

---

## 6. Liste des questions pour le client :

Les questions suivantes regroupent l’ensemble des points ouverts, conflits, valeurs `[à valider]` et hypothèses à confirmer par le client :

### A. Horaires et conflit salle / cuisine
1. Quels sont les horaires d’ouverture et de fermeture du restaurant ?
2. Comment souhaitez-vous arbitrer le désaccord entre les serveurs (commandes jusqu’à la fermeture) et le chef (arrêt de la cuisine 1 heure avant) ? Après l’arrêt de la cuisine, certains produits (ex. boissons, desserts déjà prêts) restent-ils commandables ?

### B. Plats du jour et disponibilité des plats
3. Quelles opérations exactes recouvrent « gérer les plats du jour » pour le chef (ajouter, modifier, supprimer, fixer le prix, définir une quantité de portions, marquer comme épuisé) ?
4. Comment la disponibilité d’un plat est-elle suivie : le chef saisit-il un nombre de portions en début de service (décrémenté automatiquement) ou bascule-t-il manuellement le plat en « épuisé » ? Cette règle s’applique-t-elle uniquement aux plats du jour ou à toute la carte ?
5. Que doit-il se passer si deux serveurs valident au même instant la dernière portion disponible d’un plat ?

### C. Prise de commande, modifications et annulations
6. Chaque serveur est-il affecté à des tables précises ou tout serveur peut-il accéder aux commandes des 18 tables ?
7. Peut-on modifier une commande déjà envoyée en cuisine (ajout de plats/boissons supplémentaires pour la même table) ?
8. Quelles sont les règles d’annulation d’un plat pour éviter les pertes coûteuses : jusqu’à quel stade (en attente, en préparation, prêt) l’annulation est-elle autorisée, qui peut l’effectuer/valider, et faut-il enregistrer un motif ou le coût de la perte ?

### D. Commandes à emporter et priorité
9. Qui saisit les commandes à emporter (un serveur, la caissière, ou les deux) et sont-elles prises uniquement au comptoir ou aussi par téléphone ?
10. Comment la priorité des « clients sur place » par rapport aux « commandes à emporter » doit-elle fonctionner concrètement (ordre d’affichage/traitement en cuisine, blocage temporaire aux heures de pointe, délai dédié) ?

### E. Additions, formules et clients fidèles
11. Quelles opérations exactes recouvrent « gérer les additions » pour la caissière (calcul automatique, division d’addition, gestion des remises, encaissement par différents moyens de paiement, impression de ticket, correction/annulation) ?
12. Quelles sont les formules proposées par le restaurant et comment leurs règles tarifaires s’appliquent-elles automatiquement ?
13. Comment reconnaît-on un « client fidèle » (carte, numéro de téléphone, nom) et quelle récompense reçoit-il (seuil de visites/montant, remise, produit offert) ? Est-ce cumulable avec les formules ?

### F. Rôles des utilisateurs, suivi d’activité et accès
14. Quel est le rôle exact du second cuisinier dans l’application (consultation uniquement, mise à jour de l’état des plats, droits identiques au chef hors gestion des plats du jour) ?
15. Chaque employé doit-il s’authentifier individuellement (identifiant ou code PIN) ou partage-t-on un accès par poste ?
16. Quels indicateurs précis le propriétaire souhaite-t-il consulter pour suivre l’activité (chiffre d’affaires, nombre de couverts, plats les plus vendus, valeur des annulations, suivi journalier/mensuel) ?

### G. Objectifs chiffrés, performance, matériel et hors périmètre
17. Avez-vous des données actuelles, des valeurs cibles et un délai souhaité pour : le nombre de bons perdus, le taux d’erreurs d’addition et les annulations de plats déjà préparés ?
18. Qu’attendez-vous concrètement pour la « rapidité aux heures de pointe » (temps maximal acceptable pour saisir/envoyer une commande, tranches horaires des heures de pointe, volume simultané attendu) ?
19. Sur quels équipements l’application sera-t-elle utilisée (téléphones ou tablettes des serveurs, écran en cuisine, ordinateur/caisse) ?
20. Confirmez-vous que la gestion des stocks d’ingrédients/fournisseurs, la réservation de tables et le paiement en ligne sont hors du périmètre de cette première version ?

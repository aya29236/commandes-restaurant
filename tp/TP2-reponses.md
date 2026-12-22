# TP2 — Réponses aux questions (Sujet 22 : commandes-restaurant)

**Équipe :** Aya Fayachi  
**Sujet :** Sujet 22 — Restaurant : prise des commandes en salle (`commandes-restaurant/`)

---

## Q3 — Les trois User Stories à corriger

En appliquant la critique du TP2 à trois stories types adaptées à notre sujet :

| Story problématique | Problème | Correction |
| :--- | :--- | :--- |
| **a)** *« En tant que développeur, je veux créer la table Commande dans la base de données. »* | Ce n’est pas une User Story, c’est une tâche technique : le développeur n’est pas un utilisateur métier, le client n’y voit aucune valeur, et l’énoncé impose déjà une solution technique (une table de base de données). | La retirer du backlog ; elle deviendra une tâche technique de **US-03** au TP4. |
| **b)** *« En tant que chef, je veux gérer les plats du jour. »* *(ou « En tant que serveur, je veux gérer mes commandes. »)* | Le verbe « gérer » est trop vague (même piège que REQ-F-03 / REQ-F-06 au TP1), la story est trop grosse et n’indique pas le bénéfice métier attendu. | La découper en actions précises conformes aux réponses R3–R6 : saisir les plats du jour (`US-05`), marquer un plat épuisé/disponible (`US-06`), saisir une commande (`US-03`) et annuler un plat non commencé (`US-04`). La modification directe d’une ligne est exclue par R3. |
| **c)** *« En tant qu’utilisateur, je veux partager l’addition d’une table entre plusieurs clients afin de payer séparément. »* | Le client n’a pas encore tranché sur le partage d’addition (**R7** : *« nous n’avons pas encore décidé »*), et « utilisateur » ne précise pas le rôle (caissière ? serveur ?). | Ne pas l’ajouter au backlog ; la conserver dans la section « Questions ouvertes » de `docs/exigences.md` et de `US-09`. |

---

## Q7 — Priorisation du backlog (MoSCoW)

- **Répartition :** 6 stories en **Must** sur 14 au total (soit 42,9 %, donc moins de la moitié), 6 en **Should**, 1 en **Could** et 1 en **Won't**.

| Priorité | Stories | Justification |
| :--- | :--- | :--- |
| **Must** | `US-01`, `US-02`, `US-03`, `US-05`, `US-07`, `US-09` | **R13** (*« L’essentiel : que les serveurs saisissent des commandes conformes à nos règles, avec un total juste, et que la cuisine les reçoive aussitôt »*) complété par le socle minimal d’exploitation quotidienne : ouvrir une table (`US-02`), saisir les plats du jour (`US-05`), voir les disponibilités (`US-01`) et encaisser l’addition (`US-09`). |
| **Should** | `US-04`, `US-06`, `US-08`, `US-10`, `US-11`, `US-12` | Fonctionnalités importantes pour l’exploitation complète (annulations avant/après préparation, rupture sur la carte, marquage « commencé » en cuisine, remise exceptionnelle, tableau de bord propriétaire), mais le cœur de saisie/envoi/encaissement peut démarrer sans elles en v1 minimale. |
| **Could** | `US-13` | D’après **R13**, la carte avec ses prix et la liste des tables avec leurs places sont importées depuis le tableur du propriétaire au démarrage ; l’écran d’import dans l’application est donc classé en **Could** car la première version peut fonctionner avec les données déjà chargées au déploiement. |
| **Won't** | `US-14` | **R14** : la commande par le client lui-même depuis son téléphone à table est explicitement exclue de la première version, mais reste visible au backlog. |

---

## Q8 — Stories prêtes (`Prêt ?`)

Une User Story est prête (`Oui`) uniquement si elle possède : une priorité, au moins 2 critères d’acceptation et aucune question ouverte bloquante.

- **Story prête :**
  - Seule **US-03** (*Saisir et envoyer une commande*) est prête (`Oui`) : elle a une priorité (`Must`), 17 exemples concrets et 7 critères d’acceptation vérifiables ; les questions ouvertes résiduelles (fenêtre exacte le jour même `J`, portée sur une table multi-commandes, horodatage de validation) n’empêchent pas de commencer avec les hypothèses documentées.
- **Stories non prêtes (`Non`) et ce qu’il leur manque :**
  - **US-01** : ne contient qu’un seul critère d’acceptation (modèle minimal, il en manque au moins un second).
  - **US-02**, **US-04**, **US-05**, **US-06**, **US-07**, **US-08**, **US-10**, **US-12**, **US-14** : ne contiennent aucun critère d’acceptation.
  - **US-09** : aucun critère d’acceptation et une question ouverte non tranchée sur le partage d’addition (**R7**).
  - **US-11** : aucun critère d’acceptation et une question ouverte sur la base de calcul de la remise exceptionnelle.
  - **US-13** : aucun critère d’acceptation et le format exact du tableur à préciser.

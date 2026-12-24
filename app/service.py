"""Couche Service (ADR-001) : règles métier dans l'ordre des diagrammes de séquence."""

from datetime import date, time
from typing import Optional

from app.depot import DepotMemoire
from app.modeles import (
    Commande,
    DemandeCommande,
    DemandeOuvertureTable,
    Disponibilites,
    LigneCommande,
    Plat,
    PlatDisponibilite,
    ServiceType,
    Table,
)


CATEGORIES_VALIDES = {"entree", "plat", "boisson"}


class RegleNonRespectee(Exception):
    """Demande invalide selon une règle métier (HTTP 400)."""


class Conflit(Exception):
    """Demande correcte mais incompatible avec l'état actuel (HTTP 409)."""


class ServiceRestaurant:
    """Service métier appliquant les règles RM-01 à RM-10 et REQ-F-*."""

    def __init__(self, depot: DepotMemoire) -> None:
        self.depot = depot

    def consulter_disponibilites(
        self,
        categorie: Optional[str] = None,
        jour: Optional[date] = None,
    ) -> Disponibilites:
        """US-01 : retourne l'état des tables et des plats disponibles."""
        if categorie is not None and categorie not in CATEGORIES_VALIDES:
            raise RegleNonRespectee(
                f"Catégorie invalide : {categorie}. Valeurs attendues : entree, plat, boisson."
            )

        date_ref = jour or date(2027, 3, 2)
        tables = self.depot.lire_tables()
        plats_dispo: list[PlatDisponibilite] = []
        for plat in self.depot.lire_plats(categorie=categorie):
            portions_restantes: Optional[int] = None
            epuise = plat.epuise
            if plat.estPlatDuJour and plat.portionsPreparees is not None:
                commandees = self.depot.portions_commandees_du_jour(
                    plat.nom, date_ref
                )
                portions_restantes = max(0, plat.portionsPreparees - commandees)
                epuise = portions_restantes == 0
            plats_dispo.append(
                PlatDisponibilite(
                    nom=plat.nom,
                    categorie=plat.categorie,
                    prix=plat.prix,
                    estPlatDuJour=plat.estPlatDuJour,
                    portionsRestantes=portions_restantes,
                    epuise=epuise,
                )
            )
        return Disponibilites(tables=tables, plats=plats_dispo)

    def ouvrir_table(self, demande: DemandeOuvertureTable) -> Table:
        """US-02 : ouvre une table en contrôlant couverts et disponibilité (RM-03)."""
        if demande.couverts < 1:
            raise RegleNonRespectee(
                "Le nombre de couverts doit être au moins égal à 1 (RM-03)."
            )

        table = self.depot.lire_table(demande.tableNumero)
        if table is None:
            raise Conflit(f"La table {demande.tableNumero} est introuvable.")
        if table.statut == "ouverte":
            raise Conflit(f"La table {demande.tableNumero} est déjà ouverte.")

        if demande.couverts > table.places:
            raise RegleNonRespectee(
                f"Le nombre de couverts ({demande.couverts}) dépasse la capacité "
                f"de la table ({table.places}) (RM-03)."
            )

        table.couverts = demande.couverts
        table.statut = "ouverte"
        table.serveurNom = demande.serveurNom
        return self.depot.enregistrer_table(table)

    def _verifier_jour_et_horaire(self, demande: DemandeCommande) -> ServiceType:
        """Étape 1 du diagramme de séquence US-03 : RM-01 et RM-02."""
        # weekday() : 0 = lundi ... 6 = dimanche
        if demande.dateHeure.weekday() == 0:
            raise RegleNonRespectee(
                "Le restaurant est fermé le lundi (RM-01)."
            )

        heure = demande.dateHeure.time()
        if time(12, 0) <= heure < time(14, 30):
            return "midi"
        if time(19, 0) <= heure < time(22, 30):
            return "soir"
        raise RegleNonRespectee(
            "La cuisine prend les commandes uniquement de 12h00 à 14h29 et de 19h00 à 22h29 (RM-02)."
        )

    def _verifier_autorisation_table(self, demande: DemandeCommande) -> None:
        """Étape 2 du diagramme de séquence US-03 : RM-04."""
        if demande.type == "a_emporter":
            return
        if demande.tableNumero is None:
            raise RegleNonRespectee(
                "Une commande sur place nécessite un numéro de table (RM-04)."
            )
        table = self.depot.lire_table(demande.tableNumero)
        if table is None or table.statut != "ouverte":
            raise RegleNonRespectee(
                f"La table {demande.tableNumero} n'est pas ouverte (RM-04)."
            )
        if table.serveurNom != demande.serveurNom:
            raise RegleNonRespectee(
                f"La table {demande.tableNumero} a été ouverte par un autre serveur (RM-04)."
            )

    def _verifier_disponibilite_et_priorite(
        self, demande: DemandeCommande
    ) -> list[tuple[Plat, int]]:
        """Étape 3 du diagramme de séquence US-03 : REQ-F-04, REQ-F-05, RM-05 à RM-08."""
        jour = demande.dateHeure.date()
        lignes_resolues: list[tuple[Plat, int]] = []
        cumul_plat_du_jour: dict[str, int] = {}

        for ligne in demande.lignes:
            plat = self.depot.lire_plat(ligne.platNom)
            if plat is None:
                raise RegleNonRespectee(f"Plat inconnu : {ligne.platNom}.")
            if not plat.estPlatDuJour:
                if plat.epuise:
                    raise Conflit(
                        f"Le plat de la carte « {plat.nom} » est épuisé (REQ-F-04, RM-06, RM-07)."
                    )
            else:
                cumul_plat_du_jour[plat.nom] = (
                    cumul_plat_du_jour.get(plat.nom, 0) + ligne.quantite
                )
            lignes_resolues.append((plat, ligne.quantite))

        for plat_nom, qte_totale in cumul_plat_du_jour.items():
            plat = self.depot.lire_plat(plat_nom)
            assert plat is not None
            preparees = plat.portionsPreparees or 0
            commandees = self.depot.portions_commandees_du_jour(plat.nom, jour)
            restantes = preparees - commandees

            if qte_totale > restantes:
                raise Conflit(
                    f"Stock insuffisant pour « {plat.nom} » : {restantes} portion(s) restante(s) "
                    f"(REQ-F-04, RM-05)."
                )
            if demande.type == "a_emporter" and (restantes - qte_totale) < 3:
                raise Conflit(
                    f"Les 3 dernières portions de « {plat.nom} » sont réservées aux clients "
                    f"sur place (REQ-F-05, RM-08)."
                )

        return lignes_resolues

    def creer_commande(self, demande: DemandeCommande) -> Commande:
        """US-03 (story principale) : vérifie les règles dans l'ordre du diagramme de séquence."""
        if not demande.lignes:
            raise RegleNonRespectee("La commande doit contenir au moins un plat.")

        # 1. Jour et horaire (RM-01, RM-02)
        service = self._verifier_jour_et_horaire(demande)

        # 2. Lecture de la table et autorisation serveur (RM-04)
        self._verifier_autorisation_table(demande)

        # 3. Lecture des plats/stocks, atomicité et priorité sur place (REQ-F-04, REQ-F-05, RM-05..RM-08)
        lignes_resolues = self._verifier_disponibilite_et_priorite(demande)

        # 4. Lecture fidélité (si téléphone) et calcul du total, formule du midi et fidélité (RM-09, RM-10)
        sous_total = round(
            sum(plat.prix * qte for plat, qte in lignes_resolues), 3
        )

        remise_formule = 0.0
        # Formule du midi : mardi (1) à vendredi (4), service midi (RM-09)
        if service == "midi" and demande.dateHeure.weekday() in (1, 2, 3, 4):
            nb_entrees = sum(
                qte for plat, qte in lignes_resolues if plat.categorie == "entree"
            )
            nb_plats_jour = sum(
                qte
                for plat, qte in lignes_resolues
                if plat.categorie == "plat" and plat.estPlatDuJour
            )
            nb_boissons = sum(
                qte for plat, qte in lignes_resolues if plat.categorie == "boisson"
            )
            nb_formules = min(nb_entrees, nb_plats_jour, nb_boissons)
            remise_formule = round(nb_formules * 4.0, 3)

        apres_formule = round(sous_total - remise_formule, 3)

        remise_fidelite = 0.0
        if demande.clientTelephone:
            nb_payees = self.depot.compter_commandes_payees_60j(
                demande.clientTelephone, demande.dateHeure.date()
            )
            if nb_payees >= 10:
                remise_fidelite = round(apres_formule * 0.10, 3)

        total = round(apres_formule - remise_fidelite, 3)

        # 5. Enregistrement et transmission immédiate en cuisine (REQ-F-01b, REQ-F-02)
        lignes_creees = [
            LigneCommande(
                platNom=plat.nom,
                quantite=qte,
                prixUnitaire=plat.prix,
                statut="en_attente",
            )
            for plat, qte in lignes_resolues
        ]
        commande = Commande(
            id=0,
            type=demande.type,
            tableNumero=demande.tableNumero if demande.type == "sur_place" else None,
            serveurNom=demande.serveurNom,
            dateHeure=demande.dateHeure,
            service=service,
            remiseFormule=remise_formule,
            remiseFidelite=remise_fidelite,
            total=total,
            statut="en_cours",
            lignes=lignes_creees,
            envoyeeCuisine=True,
        )
        return self.depot.enregistrer_commande(
            commande, telephone=demande.clientTelephone
        )

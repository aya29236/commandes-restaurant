"""Couche Dépôt (ADR-001) : lecture et persistance en mémoire."""

from datetime import date, timedelta
from typing import Optional

from app.modeles import Commande, Plat, Table


class DepotMemoire:
    """Dépôt en mémoire pour les tables, les plats et les commandes."""

    def __init__(
        self,
        tables: Optional[list[Table]] = None,
        plats: Optional[list[Plat]] = None,
        commandes: Optional[list[Commande]] = None,
    ) -> None:
        self._tables: dict[int, Table] = {
            t.numero: t.model_copy(deep=True) for t in (tables or [])
        }
        self._plats: dict[str, Plat] = {
            p.nom: p.model_copy(deep=True) for p in (plats or [])
        }
        self._commandes: list[Commande] = [
            c.model_copy(deep=True) for c in (commandes or [])
        ]
        self._prochain_id: int = (
            max((c.id for c in self._commandes), default=0) + 1
        )

    def lire_tables(self) -> list[Table]:
        return [t.model_copy(deep=True) for t in self._tables.values()]

    def lire_table(self, numero: int) -> Optional[Table]:
        table = self._tables.get(numero)
        return table.model_copy(deep=True) if table is not None else None

    def enregistrer_table(self, table: Table) -> Table:
        copie = table.model_copy(deep=True)
        self._tables[copie.numero] = copie
        return copie.model_copy(deep=True)

    def lire_plats(self, categorie: Optional[str] = None) -> list[Plat]:
        plats = self._plats.values()
        if categorie is not None:
            plats = [p for p in plats if p.categorie == categorie]
        return [p.model_copy(deep=True) for p in plats]

    def lire_plat(self, nom: str) -> Optional[Plat]:
        plat = self._plats.get(nom)
        return plat.model_copy(deep=True) if plat is not None else None

    def portions_commandees_du_jour(self, plat_nom: str, jour: date) -> int:
        """Retourne les portions déjà commandées ce jour-là hors lignes annulées avant démarrage (RM-05)."""
        total = 0
        for cmd in self._commandes:
            if cmd.dateHeure.date() != jour:
                continue
            for ligne in cmd.lignes:
                if (
                    ligne.platNom == plat_nom
                    and ligne.statut != "annulee_avant_debut"
                ):
                    total += ligne.quantite
        return total

    def compter_commandes_payees_60j(self, telephone: str, jour: date) -> int:
        """Compte les commandes payées sous ce numéro dans les 60 jours précédents [J-60, J-1] (RM-10)."""
        debut = jour - timedelta(days=60)
        fin = jour - timedelta(days=1)
        return sum(
            1
            for cmd in self._commandes
            if cmd.statut == "payee"
            and getattr(cmd, "_telephone", None) == telephone
            and debut <= cmd.dateHeure.date() <= fin
        )

    def enregistrer_historique_paye(
        self,
        telephone: str,
        date_commande: Commande,
    ) -> None:
        """Enregistre une commande payée rattachée à un numéro de téléphone."""
        copie = date_commande.model_copy(deep=True)
        object.__setattr__(copie, "_telephone", telephone)
        self._commandes.append(copie)
        if copie.id >= self._prochain_id:
            self._prochain_id = copie.id + 1

    def enregistrer_commande(
        self,
        commande: Commande,
        telephone: Optional[str] = None,
    ) -> Commande:
        copie = commande.model_copy(deep=True)
        copie.id = self._prochain_id
        self._prochain_id += 1
        if telephone:
            object.__setattr__(copie, "_telephone", telephone)
        self._commandes.append(copie)
        return copie.model_copy(deep=True)

    def lire_commandes_cuisine(self) -> list[Commande]:
        return [
            c.model_copy(deep=True)
            for c in self._commandes
            if c.envoyeeCuisine and c.statut == "en_cours"
        ]

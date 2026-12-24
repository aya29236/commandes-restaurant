"""Fixtures partagées reproduisant la situation de départ de US-03 (mardi 2 mars 2027)."""

from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from app.api import creer_app
from app.depot import DepotMemoire
from app.modeles import Commande, LigneCommande, Plat, Table
from app.service import ServiceRestaurant


@pytest.fixture
def depot() -> DepotMemoire:
    tables = [
        Table(numero=4, places=4, couverts=3, statut="ouverte", serveurNom="Ali"),
        Table(numero=7, places=4, couverts=2, statut="ouverte", serveurNom="Salma"),
        Table(numero=9, places=6, couverts=0, statut="libre", serveurNom=None),
    ]
    plats = [
        Plat(nom="Brik à l'œuf", categorie="entree", prix=6.0, estPlatDuJour=False),
        Plat(
            nom="Salade tunisienne",
            categorie="entree",
            prix=7.0,
            estPlatDuJour=False,
            epuise=True,
        ),
        Plat(nom="Citronnade", categorie="boisson", prix=4.0, estPlatDuJour=False),
        Plat(
            nom="Eau minérale 1L",
            categorie="boisson",
            prix=2.5,
            estPlatDuJour=False,
        ),
        Plat(
            nom="Ojja fruits de mer",
            categorie="plat",
            prix=24.0,
            estPlatDuJour=False,
        ),
        Plat(
            nom="Couscous agneau",
            categorie="plat",
            prix=18.0,
            estPlatDuJour=True,
            portionsPreparees=20,
        ),
        Plat(
            nom="Kamounia",
            categorie="plat",
            prix=16.0,
            estPlatDuJour=True,
            portionsPreparees=10,
        ),
    ]

    jour_reference = datetime(2027, 3, 2, 12, 5)
    commandes_du_jour = [
        Commande(
            id=1,
            type="sur_place",
            tableNumero=4,
            serveurNom="Ali",
            dateHeure=jour_reference,
            service="midi",
            total=252.0,
            statut="en_cours",
            lignes=[
                LigneCommande(
                    platNom="Couscous agneau",
                    quantite=14,
                    prixUnitaire=18.0,
                    statut="en_attente",
                ),
                LigneCommande(
                    platNom="Couscous agneau",
                    quantite=1,
                    prixUnitaire=18.0,
                    statut="annulee_avant_debut",
                ),
                LigneCommande(
                    platNom="Couscous agneau",
                    quantite=1,
                    prixUnitaire=18.0,
                    statut="annulee_apres_debut",
                ),
                LigneCommande(
                    platNom="Kamounia",
                    quantite=7,
                    prixUnitaire=16.0,
                    statut="en_attente",
                ),
            ],
        )
    ]

    repo = DepotMemoire(tables=tables, plats=plats, commandes=commandes_du_jour)

    # Client fidèle 22111000 : 10 commandes payées entre le 1er janvier et le 1er mars 2027
    for idx in range(10):
        date_passee = datetime(2027, 1, 10, 13, 0) + timedelta(days=idx * 4)
        repo.enregistrer_historique_paye(
            "22111000",
            Commande(
                id=100 + idx,
                type="a_emporter",
                tableNumero=None,
                serveurNom="Salma",
                dateHeure=date_passee,
                service="midi",
                total=18.0,
                statut="payee",
                lignes=[
                    LigneCommande(
                        platNom="Ojja fruits de mer",
                        quantite=1,
                        prixUnitaire=24.0,
                        statut="commencee",
                    )
                ],
            ),
        )

    # Client non éligible 29888777 : 9 dans les 60j + 2 le 27 décembre 2026 (> 60 jours)
    for idx in range(9):
        date_passee = datetime(2027, 1, 15, 13, 0) + timedelta(days=idx * 4)
        repo.enregistrer_historique_paye(
            "29888777",
            Commande(
                id=200 + idx,
                type="a_emporter",
                tableNumero=None,
                serveurNom="Salma",
                dateHeure=date_passee,
                service="midi",
                total=18.0,
                statut="payee",
                lignes=[
                    LigneCommande(
                        platNom="Ojja fruits de mer",
                        quantite=1,
                        prixUnitaire=24.0,
                        statut="commencee",
                    )
                ],
            ),
        )
    for idx in range(2):
        repo.enregistrer_historique_paye(
            "29888777",
            Commande(
                id=220 + idx,
                type="a_emporter",
                tableNumero=None,
                serveurNom="Salma",
                dateHeure=datetime(2026, 12, 27, 13, idx),
                service="midi",
                total=18.0,
                statut="payee",
                lignes=[
                    LigneCommande(
                        platNom="Ojja fruits de mer",
                        quantite=1,
                        prixUnitaire=24.0,
                        statut="commencee",
                    )
                ],
            ),
        )

    return repo


@pytest.fixture
def service(depot: DepotMemoire) -> ServiceRestaurant:
    return ServiceRestaurant(depot)


@pytest.fixture
def client(depot: DepotMemoire) -> TestClient:
    return TestClient(creer_app(depot))

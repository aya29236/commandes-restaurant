"""Couche API (ADR-001) : expose les routes OpenAPI et traduit les erreurs en codes HTTP."""

from datetime import date
from typing import Optional

from fastapi import Depends, FastAPI, Query
from fastapi.responses import JSONResponse

from app.depot import DepotMemoire
from app.modeles import (
    Commande,
    DemandeCommande,
    DemandeOuvertureTable,
    Disponibilites,
    Erreur,
    Table,
)
from app.service import Conflit, RegleNonRespectee, ServiceRestaurant


def creer_app(depot: Optional[DepotMemoire] = None) -> FastAPI:
    """Construit l'application FastAPI reliée à un Dépôt et un Service."""
    depot_courant = depot or DepotMemoire()
    service_courant = ServiceRestaurant(depot_courant)

    app = FastAPI(
        title="Restaurant — Prise des commandes en salle",
        version="1.0.0",
    )

    def get_service() -> ServiceRestaurant:
        return service_courant

    @app.exception_handler(RegleNonRespectee)
    async def gerer_regle_non_respectee(
        _request, exc: RegleNonRespectee
    ) -> JSONResponse:
        return JSONResponse(status_code=400, content={"message": str(exc)})

    @app.exception_handler(Conflit)
    async def gerer_conflit(_request, exc: Conflit) -> JSONResponse:
        return JSONResponse(status_code=409, content={"message": str(exc)})

    @app.get(
        "/disponibilites",
        response_model=Disponibilites,
        responses={400: {"model": Erreur}},
    )
    def consulter_disponibilites(
        categorie: Optional[str] = Query(default=None),
        jour: Optional[date] = Query(default=None),
        service: ServiceRestaurant = Depends(get_service),
    ) -> Disponibilites:
        return service.consulter_disponibilites(categorie=categorie, jour=jour)

    @app.post(
        "/tables/ouvertures",
        status_code=201,
        response_model=Table,
        responses={400: {"model": Erreur}, 409: {"model": Erreur}},
    )
    def ouvrir_table(
        demande: DemandeOuvertureTable,
        service: ServiceRestaurant = Depends(get_service),
    ) -> Table:
        return service.ouvrir_table(demande)

    @app.post(
        "/commandes",
        status_code=201,
        response_model=Commande,
        responses={400: {"model": Erreur}, 409: {"model": Erreur}},
    )
    def creer_commande(
        demande: DemandeCommande,
        service: ServiceRestaurant = Depends(get_service),
    ) -> Commande:
        return service.creer_commande(demande)

    return app


app = creer_app()

"""Modèles du domaine et schémas de l'API (alignés sur domaine.drawio.png et openapi.yaml)."""

from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field


CategoriePlat = Literal["entree", "plat", "boisson"]
StatutTable = Literal["libre", "ouverte"]
TypeCommande = Literal["sur_place", "a_emporter"]
ServiceType = Literal["midi", "soir"]
StatutLigne = Literal[
    "en_attente",
    "commencee",
    "annulee_avant_debut",
    "annulee_apres_debut",
]
StatutCommande = Literal["en_cours", "payee"]


class Table(BaseModel):
    numero: int
    places: int
    couverts: int = 0
    statut: StatutTable = "libre"
    serveurNom: Optional[str] = None


class Plat(BaseModel):
    nom: str
    categorie: CategoriePlat
    prix: float
    estPlatDuJour: bool = False
    portionsPreparees: Optional[int] = None
    epuise: bool = False


class PlatDisponibilite(BaseModel):
    nom: str
    categorie: CategoriePlat
    prix: float
    estPlatDuJour: bool
    portionsRestantes: Optional[int] = None
    epuise: bool


class Disponibilites(BaseModel):
    tables: list[Table]
    plats: list[PlatDisponibilite]


class DemandeOuvertureTable(BaseModel):
    tableNumero: int
    serveurNom: str
    couverts: int


class LigneDemandeCommande(BaseModel):
    platNom: str
    quantite: int = Field(ge=1)


class DemandeCommande(BaseModel):
    type: TypeCommande
    tableNumero: Optional[int] = None
    serveurNom: str
    dateHeure: datetime
    clientTelephone: Optional[str] = None
    lignes: list[LigneDemandeCommande] = Field(min_length=1)


class LigneCommande(BaseModel):
    platNom: str
    quantite: int
    prixUnitaire: float
    statut: StatutLigne = "en_attente"


class Commande(BaseModel):
    id: int
    type: TypeCommande
    tableNumero: Optional[int] = None
    serveurNom: str
    dateHeure: datetime
    service: ServiceType
    remiseFormule: float = 0.0
    remiseFidelite: float = 0.0
    total: float
    statut: StatutCommande = "en_cours"
    lignes: list[LigneCommande]
    envoyeeCuisine: bool = True


class Erreur(BaseModel):
    message: str

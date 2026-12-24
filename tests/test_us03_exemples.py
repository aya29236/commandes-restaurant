"""US-03 — Saisir et envoyer une commande : un test Service et un test API par exemple (17 exemples)."""

import pytest

from app.modeles import DemandeCommande
from app.service import Conflit, RegleNonRespectee


# Chaque tuple :
# (numero, payload_dict, decision_attendue, regle_ou_total_attendu, code_http)
EXEMPLES = [
    (
        1,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T12:30:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 1}],
        },
        "acceptee",
        18.0,
        201,
    ),
    (
        2,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-01T12:30:00",  # lundi
            "lignes": [{"platNom": "Couscous agneau", "quantite": 1}],
        },
        "refusee",
        "RM-01",
        400,
    ),
    (
        3,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T14:29:00",
            "lignes": [{"platNom": "Ojja fruits de mer", "quantite": 1}],
        },
        "acceptee",
        24.0,
        201,
    ),
    (
        4,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T14:30:00",
            "lignes": [{"platNom": "Ojja fruits de mer", "quantite": 1}],
        },
        "refusee",
        "RM-02",
        400,
    ),
    (
        5,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T22:30:00",
            "lignes": [{"platNom": "Ojja fruits de mer", "quantite": 1}],
        },
        "refusee",
        "RM-02",
        400,
    ),
    (
        6,
        {
            "type": "sur_place",
            "tableNumero": 7,  # ouverte par Salma
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Eau minérale 1L", "quantite": 1}],
        },
        "refusee",
        "RM-04",
        400,
    ),
    (
        7,
        {
            "type": "sur_place",
            "tableNumero": 9,  # non ouverte
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Eau minérale 1L", "quantite": 1}],
        },
        "refusee",
        "RM-04",
        400,
    ),
    (
        8,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [
                {"platNom": "Salade tunisienne", "quantite": 1},
                {"platNom": "Citronnade", "quantite": 1},
            ],
        },
        "refusee",
        "RM-06",
        409,
    ),
    (
        9,
        {
            "type": "a_emporter",
            "serveurNom": "Salma",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 2}],
        },
        "acceptee",
        36.0,
        201,
    ),
    (
        10,
        {
            "type": "a_emporter",
            "serveurNom": "Salma",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 3}],
        },
        "refusee",
        "RM-08",
        409,
    ),
    (
        11,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 5}],
        },
        "acceptee",
        90.0,
        201,
    ),
    (
        12,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 6}],
        },
        "refusee",
        "RM-05",
        409,
    ),
    (
        13,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T12:45:00",
            "lignes": [
                {"platNom": "Brik à l'œuf", "quantite": 2},
                {"platNom": "Couscous agneau", "quantite": 3},
                {"platNom": "Citronnade", "quantite": 2},
            ],
        },
        "acceptee",
        66.0,
        201,
    ),
    (
        14,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T20:00:00",
            "lignes": [
                {"platNom": "Brik à l'œuf", "quantite": 1},
                {"platNom": "Couscous agneau", "quantite": 1},
                {"platNom": "Citronnade", "quantite": 1},
            ],
        },
        "acceptee",
        28.0,
        201,
    ),
    (
        15,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-06T12:45:00",  # samedi
            "lignes": [
                {"platNom": "Brik à l'œuf", "quantite": 1},
                {"platNom": "Couscous agneau", "quantite": 1},
                {"platNom": "Citronnade", "quantite": 1},
            ],
        },
        "acceptee",
        28.0,
        201,
    ),
    (
        16,
        {
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T12:45:00",
            "clientTelephone": "22111000",
            "lignes": [
                {"platNom": "Brik à l'œuf", "quantite": 1},
                {"platNom": "Couscous agneau", "quantite": 1},
                {"platNom": "Citronnade", "quantite": 1},
            ],
        },
        "acceptee",
        21.6,
        201,
    ),
    (
        17,
        {
            "type": "a_emporter",
            "serveurNom": "Salma",
            "dateHeure": "2027-03-02T12:45:00",
            "clientTelephone": "29888777",
            "lignes": [
                {"platNom": "Brik à l'œuf", "quantite": 1},
                {"platNom": "Ojja fruits de mer", "quantite": 1},
                {"platNom": "Eau minérale 1L", "quantite": 1},
            ],
        },
        "acceptee",
        32.5,
        201,
    ),
]


@pytest.mark.parametrize(
    "num,payload,decision,attendu,code_http",
    EXEMPLES,
    ids=[f"exemple {ex[0]}" for ex in EXEMPLES],
)
def test_regle(service, num, payload, decision, attendu, code_http):
    demande = DemandeCommande(**payload)
    if decision == "acceptee":
        commande = service.creer_commande(demande)
        assert commande.total == pytest.approx(attendu)
        assert commande.envoyeeCuisine is True
    else:
        exc_type = RegleNonRespectee if code_http == 400 else Conflit
        with pytest.raises(exc_type) as exc_info:
            service.creer_commande(demande)
        assert attendu in str(exc_info.value)


@pytest.mark.parametrize(
    "num,payload,decision,attendu,code_http",
    EXEMPLES,
    ids=[f"exemple {ex[0]}" for ex in EXEMPLES],
)
def test_contrat(client, num, payload, decision, attendu, code_http):
    reponse = client.post("/commandes", json=payload)
    assert reponse.status_code == code_http
    body = reponse.json()
    if decision == "acceptee":
        assert body["total"] == pytest.approx(attendu)
        assert body["envoyeeCuisine"] is True
    else:
        assert attendu in body["message"]

"""Tests aux limites complémentaires pour US-03 (bornes horaires et cumul de lignes)."""

import pytest


@pytest.mark.parametrize(
    "heure,attendu",
    [
        ("2027-03-02T11:59:00", 400),
        ("2027-03-02T12:00:00", 201),
        ("2027-03-02T18:59:00", 400),
        ("2027-03-02T19:00:00", 201),
        ("2027-03-02T22:29:00", 201),
        ("2027-03-07T20:00:00", 201),  # dimanche soir accepté
    ],
)
def test_bornes_horaires_services(client, heure, attendu):
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": heure,
            "lignes": [{"platNom": "Ojja fruits de mer", "quantite": 1}],
        },
    )
    assert reponse.status_code == attendu


def test_cumul_lignes_meme_plat_du_jour_respecte_stock(client):
    # Il reste 5 portions : 3 + 3 = 6 sur 2 lignes doit être refusé (409)
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [
                {"platNom": "Couscous agneau", "quantite": 3},
                {"platNom": "Couscous agneau", "quantite": 3},
            ],
        },
    )
    assert reponse.status_code == 409
    assert "RM-05" in reponse.json()["message"]

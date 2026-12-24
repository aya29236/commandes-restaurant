"""US-02 — Ouvrir une table."""


def test_us02_ouvrir_table_libre_succes(client):
    reponse = client.post(
        "/tables/ouvertures",
        json={"tableNumero": 9, "serveurNom": "Ali", "couverts": 4},
    )
    assert reponse.status_code == 201
    table = reponse.json()
    assert table["numero"] == 9
    assert table["statut"] == "ouverte"
    assert table["couverts"] == 4
    assert table["serveurNom"] == "Ali"


def test_us02_couverts_superieurs_aux_places_retourne_400(client):
    reponse = client.post(
        "/tables/ouvertures",
        json={"tableNumero": 9, "serveurNom": "Ali", "couverts": 7},
    )
    assert reponse.status_code == 400
    assert "RM-03" in reponse.json()["message"]


def test_us02_table_deja_ouverte_retourne_409(client):
    reponse = client.post(
        "/tables/ouvertures",
        json={"tableNumero": 4, "serveurNom": "Salma", "couverts": 2},
    )
    assert reponse.status_code == 409

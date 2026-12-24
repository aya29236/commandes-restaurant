"""US-03 — Saisir et envoyer une commande : un test pour chacun des 7 critères d'acceptation."""

import pytest


def test_critere_1_commande_nominale_transmise_et_stock_decremente(client):
    # Étant donné : mardi 12h30, Ali a ouvert T4, 5 portions restantes de Couscous agneau
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T12:30:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 1}],
        },
    )
    # Alors : commande acceptée à 18,000 DT et transmise en cuisine
    assert reponse.status_code == 201
    cmd = reponse.json()
    assert cmd["total"] == pytest.approx(18.0)
    assert cmd["envoyeeCuisine"] is True

    # ... et il reste 4 portions de Couscous agneau
    dispos = client.get("/disponibilites").json()
    plats = {p["nom"]: p for p in dispos["plats"]}
    assert plats["Couscous agneau"]["portionsRestantes"] == 4


def test_critere_2_refus_coupure_cuisine_14h30(client):
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T14:30:00",
            "lignes": [{"platNom": "Ojja fruits de mer", "quantite": 1}],
        },
    )
    assert reponse.status_code == 400
    assert "14h29" in reponse.json()["message"]


def test_critere_3_refus_table_ouverte_par_autre_serveur(client):
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 7,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Eau minérale 1L", "quantite": 1}],
        },
    )
    assert reponse.status_code == 400
    assert "autre serveur" in reponse.json()["message"]


def test_critere_4_atomicite_refus_total_si_un_plat_epuise(client, depot):
    nb_commandes_avant = len(depot.lire_commandes_cuisine())
    reponse = client.post(
        "/commandes",
        json={
            "type": "sur_place",
            "tableNumero": 4,
            "serveurNom": "Ali",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [
                {"platNom": "Salade tunisienne", "quantite": 1},
                {"platNom": "Citronnade", "quantite": 1},
            ],
        },
    )
    assert reponse.status_code == 409
    assert "épuisé" in reponse.json()["message"]
    assert len(depot.lire_commandes_cuisine()) == nb_commandes_avant


def test_critere_5_priorite_sur_place_trois_dernieres_portions(client):
    # Salma à emporter : 3 portions refusées
    refus = client.post(
        "/commandes",
        json={
            "type": "a_emporter",
            "serveurNom": "Salma",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 3}],
        },
    )
    assert refus.status_code == 409
    assert "3 dernières portions" in refus.json()["message"]

    # Salma à emporter : 2 portions acceptées pour 36,000 DT
    succes = client.post(
        "/commandes",
        json={
            "type": "a_emporter",
            "serveurNom": "Salma",
            "dateHeure": "2027-03-02T13:00:00",
            "lignes": [{"platNom": "Couscous agneau", "quantite": 2}],
        },
    )
    assert succes.status_code == 201
    assert succes.json()["total"] == pytest.approx(36.0)


def test_critere_6_formule_du_midi_deux_trios(client):
    reponse = client.post(
        "/commandes",
        json={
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
    )
    assert reponse.status_code == 201
    body = reponse.json()
    assert body["remiseFormule"] == pytest.approx(8.0)
    assert body["total"] == pytest.approx(66.0)


def test_critere_7_combinaison_formule_midi_et_fidelite_10_pourcent(client):
    reponse = client.post(
        "/commandes",
        json={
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
    )
    assert reponse.status_code == 201
    body = reponse.json()
    assert body["remiseFormule"] == pytest.approx(4.0)
    assert body["remiseFidelite"] == pytest.approx(2.4)
    assert body["total"] == pytest.approx(21.6)

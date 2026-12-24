"""US-01 — Consulter la disponibilité des tables et des plats."""


def test_us01_critere_disponibilites_tables_et_plats(client):
    reponse = client.get("/disponibilites")
    assert reponse.status_code == 200
    data = reponse.json()

    tables_par_num = {t["numero"]: t for t in data["tables"]}
    assert tables_par_num[9]["statut"] == "libre"
    assert tables_par_num[4]["statut"] == "ouverte"

    plats_par_nom = {p["nom"]: p for p in data["plats"]}
    assert plats_par_nom["Salade tunisienne"]["epuise"] is True
    assert plats_par_nom["Couscous agneau"]["portionsRestantes"] == 5


def test_us01_categorie_invalide_retourne_400(client):
    reponse = client.get("/disponibilites", params={"categorie": "dessert"})
    assert reponse.status_code == 400
    assert "Catégorie invalide" in reponse.json()["message"]

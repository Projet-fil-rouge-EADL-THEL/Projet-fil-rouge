import os
os.environ["DATABASE_URL"] = "sqlite:///./test_signalement.db"

from fastapi.testclient import TestClient
from app.main import app
from data.charger import charger
from data.generer_donnees import generer
from datetime import datetime

generer(1, "tests/jeu_test", 50, datetime(2026, 9, 1, 7))
charger("tests/jeu_test")
client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200


def test_creer_signalement():
    r = client.post("/signalements", json={"titre": "Lampadaire éteint rue Haute", "categorie": "ECLAIRAGE", "quartier": "Q01"})
    assert r.status_code == 201
    assert r.json()["statut"] == "nouveau"


def test_lister():
    r = client.get("/signalements")
    assert r.status_code == 200

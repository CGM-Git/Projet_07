"""
Tests unitaires de l'API (lancés par pytest, en local et par GitHub Actions).

Lancement en local, depuis la racine du projet :
    python -m pytest
"""
from fastapi.testclient import TestClient

from api.api import app, clients, threshold

# Client de test : envoie des requêtes à l'API sans avoir à la démarrer
client = TestClient(app)


def test_home():
    """L'API répond et annonce le nombre de clients disponibles."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["nb_clients"] == len(clients)


def test_get_clients():
    """La liste des clients contient tous les identifiants."""
    response = client.get("/clients")

    assert response.status_code == 200
    assert len(response.json()["clients"]) == len(clients)


def test_predict_known_client():
    """Client connu : une probabilité entre 0 et 1, et une décision cohérente avec le seuil."""
    client_id = int(clients.index[0])
    response = client.get("/predict/" + str(client_id))

    assert response.status_code == 200

    result = response.json()
    assert 0 <= result["probabilite_defaut"] <= 1
    if result["probabilite_defaut"] >= threshold:
        assert result["decision"] == "refusé"
    else:
        assert result["decision"] == "accordé"


def test_predict_unknown_client():
    """Client inconnu : erreur 404."""
    response = client.get("/predict/0")

    assert response.status_code == 404

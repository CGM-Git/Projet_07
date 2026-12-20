"""
API de scoring crédit - Prêt à dépenser

Calcule la probabilité de défaut d'un client et la décision d'octroi du crédit
(accordé ou refusé), à partir du modèle entraîné dans le notebook de modélisation.

Lancement en local, depuis la racine du projet :
    python -m uvicorn api.api:app
Puis ouvrir http://127.0.0.1:8000/docs pour essayer l'API dans le navigateur.
"""
import os

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException

# === Chargement du modèle et des clients (une seule fois, au démarrage de l'API) ===
API_DIR = os.path.dirname(os.path.abspath(__file__))

# Modèle final et seuil de décision optimisé (exportés par le notebook de modélisation)
model_file = joblib.load(os.path.join(API_DIR, "model.joblib"))
model = model_file["model"]
threshold = model_file["threshold"]

# Échantillon de nouveaux clients, avec leurs variables déjà préparées
clients = pd.read_csv(os.path.join(API_DIR, "clients.csv"), index_col="SK_ID_CURR")

app = FastAPI(title="API de scoring crédit - Prêt à dépenser")


@app.get("/")
def home():
    """Vérifie que l'API fonctionne."""
    return {
        "message": "API de scoring crédit en ligne",
        "nb_clients": len(clients),
        "seuil": threshold
    }


@app.get("/clients")
def get_clients():
    """Renvoie la liste des identifiants des clients disponibles."""
    return {"clients": clients.index.tolist()}


@app.get("/predict/{client_id}")
def predict(client_id: int):
    """Renvoie la probabilité de défaut d'un client et la décision (crédit accordé ou refusé)."""

    # Client inconnu : erreur 404
    if client_id not in clients.index:
        raise HTTPException(status_code=404, detail="Client inconnu")

    # Probabilité de défaut (classe 1) calculée par le modèle
    features = clients.loc[[client_id]]
    proba = float(model.predict_proba(features)[0, 1])

    # Décision : crédit refusé si la probabilité atteint le seuil
    if proba >= threshold:
        decision = "refusé"
    else:
        decision = "accordé"

    return {
        "client_id": client_id,
        "probabilite_defaut": proba,
        "seuil": threshold,
        "decision": decision
    }

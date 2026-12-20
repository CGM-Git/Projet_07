# Projet 7 - Implémentez un modèle de scoring

Formation Data Scientist (OpenClassrooms) - Cédric MARTIN

## Objectif du projet

La société financière « Prêt à dépenser » propose des crédits à la consommation à des personnes ayant peu ou pas d'historique de prêt.

Elle souhaite un outil de « scoring crédit » qui :

- calcule la probabilité qu'un client ne rembourse pas son crédit ;
- classe la demande en crédit accordé ou refusé, à partir d'un seuil optimisé d'un point de vue métier (un mauvais client accepté coûte dix fois plus cher qu'un bon client refusé).

Le projet couvre toute la chaîne :

1. préparation des données (Kaggle : Home Credit Default Risk) ;
2. comparaison de modèles avec un score métier, suivi des expérimentations avec MLflow ;
3. mise à disposition du modèle par une API ;
4. tests unitaires et déploiement continu avec GitHub Actions ;
5. analyse du data drift avec evidently.

## Découpage des dossiers

| Dossier ou fichier | Contenu |
|---|---|
| `notebooks/1_preparation_des_donnees.ipynb` | Exploration des données, jointure des tables et création des variables (d'après deux kernels Kaggle) |
| `notebooks/2_modelisation.ipynb` | Score métier, comparaison des modèles, optimisation du seuil, importance des variables, suivi MLflow, export du modèle |
| `notebooks/3_data_drift.ipynb` | Analyse du data drift entre les données d'entraînement et les nouveaux clients (evidently) |
| `notebooks/4_test_API.ipynb` | Interface de test de l'API |
| `notebooks/requirements.txt` | Packages nécessaires aux notebooks |
| `api/api.py` | Code de l'API (FastAPI) |
| `api/model.joblib` | Modèle retenu et seuil de décision, exportés par le notebook de modélisation |
| `api/clients.csv` | Échantillon de 1000 nouveaux clients avec leurs variables préparées |
| `tests/test_api.py` | Tests unitaires de l'API (pytest) |
| `.github/workflows/tests_et_deploiement.yml` | Tests automatiques à chaque envoi de code, puis déploiement de l'API sur Render (GitHub Actions) |
| `requirements.txt` | Packages nécessaires à l'API et à ses tests |

Les données (dossier `Sources/`), l'environnement Python et le suivi MLflow ne sont pas dans le dépôt.

Les notebooks écrivent leurs graphiques, leurs tableaux de résultats et le tableau HTML d'evidently dans le dossier `notebooks/resultats/`, qui n'est pas dans le dépôt non plus.

## Installation

Python 3.11.

```
python -m venv env_Project07
env_Project07\Scripts\activate
python -m pip install -r notebooks/requirements.txt
```

Les 10 fichiers csv du jeu de données [Home Credit Default Risk](https://www.kaggle.com/c/home-credit-default-risk/data) sont à placer dans un dossier `Sources/` à la racine du projet.

## Utilisation

### Notebooks

À exécuter dans l'ordre, avec l'environnement `env_Project07`.

Interface web de MLflow, depuis le dossier `notebooks` :

```
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db
```

puis ouvrir http://127.0.0.1:5000

### API en ligne

L'API est déployée sur Render : https://projet-07.onrender.com

Documentation et test dans le navigateur : https://projet-07.onrender.com/docs

Exemple de scoring d'un client : https://projet-07.onrender.com/predict/208550

L'hébergement est gratuit : l'API se met en veille quand elle ne sert pas, le premier appel peut prendre environ une minute.

À chaque envoi de code sur la branche `main`, GitHub Actions exécute les tests unitaires. S'ils réussissent, l'API est redéployée sur Render.

### API en local

Depuis la racine du projet :

```
python -m uvicorn api.api:app
```

puis ouvrir http://127.0.0.1:8000/docs

| Adresse | Réponse |
|---|---|
| `/` | Vérifie que l'API fonctionne |
| `/clients` | Liste des identifiants des clients disponibles |
| `/predict/{client_id}` | Probabilité de défaut du client, seuil et décision (crédit accordé ou refusé) |

### Tests unitaires

Depuis la racine du projet :

```
python -m pytest
```

# Boussole Commerciale

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dash](https://img.shields.io/badge/Dash-1A1A1A?logo=plotly&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Scikit--learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikit-learn&logoColor=white)
![Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-000000?logo=vercel&logoColor=white)

Boussole Commerciale est une application d'analyse commerciale multi-région (2023-2025) qui centralise la performance, les écarts de segmentation et la prédiction de rachat client dans un tableau de bord interactif.

Démo en ligne : `AJOUTER_URL_VERCEL`

**Aperçu**

![Aperçu de l'application](assets/point.gif)

**Fonctionnalités clés**

- Exploration et filtrage multi-critères (région, segment, canal, produit, année)
- KPI commerciaux et synthèses exécutives
- Analyses descriptives, corrélations et tests statistiques
- Modélisation de la probabilité de rachat client
- Visualisations interactives et tableaux de synthèse

**Stack technique**

- Frontend data-app : Dash + Plotly
- Backend : Flask
- Data & ML : Pandas, NumPy, SciPy, Scikit-learn
- Déploiement : Vercel

**Démarrage rapide**

Installer les dépendances :

```bash
uv sync
```

Lancer la page d'accueil Flask :

```bash
uv run flask --app api.index:app run
```

Ouvrir ensuite :

```bash
http://127.0.0.1:5000
```

**Lancer directement le dashboard**

```bash
uv run boussole-commerciale-dash
```

**Générer un jeu de données (format FR)**

```bash
uv run boussole-commerciale-generate-data
```

**Architecture**

- `api/index.py` : page d'accueil Flask et guide de lecture
- `app_dash.py` : construction du tableau de bord Dash
- `src/boussole_commerciale/data_loader.py` : chargement, renommage, filtrage
- `src/boussole_commerciale/analytics.py` : KPI, stats descriptives, tests
- `src/boussole_commerciale/modeling.py` : modèle de rachat client
- `src/boussole_commerciale/visuals.py` : graphiques et visualisations
- `src/boussole_commerciale/narrative.py` : textes de synthèse
- `data/commercial_orders.csv` : jeu de données actuel

**Résumé**

Boussole Commerciale transforme un historique de commandes en indicateurs, analyses et visualisations pour piloter la performance commerciale.

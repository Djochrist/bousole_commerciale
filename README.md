# Boussole Commerciale

Boussole Commerciale est une application d'analyse commerciale développée en Python autour d'un périmètre multi-région couvrant la période 2023-2025.

Le projet réunit :

- un chargement et une préparation des données commerciales
- des indicateurs de performance
- des analyses statistiques
- une modélisation du rachat client
- une restitution interactive dans une interface web `Dash`

## À quoi sert ce projet ?

L'application centralise l'exploration et l'analyse d'un portefeuille commercial afin de faciliter la lecture de la performance, des écarts entre segments et des facteurs liés au rachat.

En pratique, l'application :

- charge un fichier de commandes
- enrichit les données avec des variables temporelles et de segmentation
- calcule les principaux indicateurs commerciaux
- produit des visualisations et des tableaux de synthèse
- présente les résultats dans une interface web structurée

## Comment le projet fonctionne

Le fonctionnement global est le suivant :

1. les données sont chargées depuis `data/commandes_commerciales.csv` ou `data/commercial_orders.csv`
2. elles sont préparées dans les modules Python du dossier `src/boussole_commerciale`
3. des analyses descriptives, statistiques et prédictives sont calculées
4. des visualisations interactives sont générées avec `Dash`
5. une page d'accueil `Flask` permet d'accéder à l'application

## Architecture du projet

Voici le rôle des principaux éléments du projet :

- `api/index.py` : page d'accueil Flask et guide de lecture
- `app_dash.py` : construction du tableau de bord principal Dash
- `src/boussole_commerciale/data_loader.py` : chargement, renommage et filtrage des données
- `src/boussole_commerciale/analytics.py` : calcul des KPI, statistiques descriptives, corrélations et tests
- `src/boussole_commerciale/modeling.py` : modèle prédictif de rachat client
- `src/boussole_commerciale/visuals.py` : graphiques et visualisations
- `src/boussole_commerciale/narrative.py` : textes de synthèse affichés dans l'interface
- `data/commercial_orders.csv` : jeu de données actuel

## Ce que l'utilisateur peut faire

Dans l'interface, l'utilisateur peut :

- filtrer les données par région, segment, canal, produit et année
- suivre les principaux indicateurs commerciaux
- comparer les performances par catégorie
- observer des corrélations entre variables
- consulter des résultats statistiques
- visualiser une estimation de probabilité de rachat

## Lancer le projet

Installer les dépendances :

```bash
uv sync
```

Lancer le site web local avec la page d'accueil :

```bash
uv run flask --app api.index:app run
```

Puis ouvrir :

```bash
http://127.0.0.1:5000
```

## Lancer directement le dashboard

```bash
uv run boussole-commerciale-dash
```

## Générer un jeu de données au format français

```bash
uv run boussole-commerciale-generate-data
```

## Résumé rapide

En résumé, Boussole Commerciale :

- exploite des données commerciales
- les transforme en indicateurs, analyses et visualisations
- les restitue dans une application web orientée pilotage

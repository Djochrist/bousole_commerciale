from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def construire_jeu_donnees(nombre_lignes: int = 1800, graine: int = 42) -> pd.DataFrame:
    generateur = np.random.default_rng(graine)
    dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")

    regions = generateur.choice(
        ["Amérique du Nord", "Europe", "Afrique", "Asie-Pacifique", "Amérique latine"],
        size=nombre_lignes,
        p=[0.3, 0.22, 0.12, 0.24, 0.12],
    )
    segments = generateur.choice(["Grand compte", "PME", "Grand public"], size=nombre_lignes, p=[0.26, 0.44, 0.30])
    canaux = generateur.choice(
        ["Organique", "Recherche payante", "Parrainage", "Email", "Social"],
        size=nombre_lignes,
        p=[0.24, 0.24, 0.16, 0.18, 0.18],
    )
    categories = generateur.choice(
        ["Plateforme BI", "Préparation des données", "Aide à la décision", "Services de formation"],
        size=nombre_lignes,
        p=[0.34, 0.2, 0.28, 0.18],
    )

    prix_base = {
        "Plateforme BI": 950,
        "Préparation des données": 720,
        "Aide à la décision": 1120,
        "Services de formation": 520,
    }
    coefficient_segment = {"Grand compte": 2.3, "PME": 1.4, "Grand public": 0.9}
    coefficient_canal = {
        "Organique": 0.6,
        "Recherche payante": 1.7,
        "Parrainage": 0.8,
        "Email": 0.7,
        "Social": 1.1,
    }

    unites = generateur.integers(1, 14, size=nombre_lignes)
    taux_remise = np.clip(generateur.normal(0.12, 0.06, size=nombre_lignes), 0, 0.35)
    depenses_marketing = np.clip(
        generateur.normal(420, 120, size=nombre_lignes) * np.vectorize(coefficient_canal.get)(canaux),
        60,
        None,
    )
    sessions_site = np.clip((depenses_marketing / 4.5) + generateur.normal(22, 12, size=nombre_lignes), 8, None)
    tickets_support = np.clip(generateur.poisson(1.7, size=nombre_lignes), 0, 8)
    anciennete_client_mois = np.clip(
        generateur.normal(18, 10, size=nombre_lignes)
        + np.where(segments == "Grand compte", 10, 0)
        + np.where(canaux == "Parrainage", 4, 0),
        1,
        60,
    ).round()
    client_recurrent = generateur.binomial(1, 0.46, size=nombre_lignes)
    delai_livraison = np.clip(
        generateur.normal(4.8, 1.6, size=nombre_lignes)
        + np.where(regions == "Afrique", 0.8, 0)
        + np.where(regions == "Amérique latine", 0.5, 0)
        - np.where(segments == "Grand compte", 0.3, 0),
        1,
        11,
    ).round(1)

    prix_reference = np.vectorize(prix_base.get)(categories)
    coefficient_reference = np.vectorize(coefficient_segment.get)(segments)

    valeur_commande = prix_reference * unites * coefficient_reference * (1 - taux_remise) + generateur.normal(0, 220, size=nombre_lignes)
    valeur_commande = np.clip(valeur_commande, 180, None).round(2)

    score_satisfaction = np.clip(
        3.4
        + 0.22 * client_recurrent
        + 0.18 * (canaux == "Parrainage").astype(int)
        + 0.15 * (segments == "Grand compte").astype(int)
        - 0.09 * delai_livraison
        - 0.08 * tickets_support
        + generateur.normal(0, 0.35, size=nombre_lignes),
        1.8,
        5.0,
    ).round(2)

    signal_lineaire = (
        -1.1
        + 0.00018 * valeur_commande
        + 0.018 * anciennete_client_mois
        + 0.42 * client_recurrent
        + 0.28 * (canaux == "Email").astype(int)
        + 0.34 * (canaux == "Parrainage").astype(int)
        + 0.22 * (segments == "Grand compte").astype(int)
        + 0.25 * (score_satisfaction - 3.5)
        - 0.16 * delai_livraison
        - 0.12 * tickets_support
        + 0.003 * sessions_site
    )
    probabilite_rachat = 1 / (1 + np.exp(-signal_lineaire))
    rachat_90_jours = generateur.binomial(1, probabilite_rachat)

    donnees = pd.DataFrame(
        {
            "id_commande": [f"CMD-{10000 + indice}" for indice in range(nombre_lignes)],
            "date_commande": generateur.choice(dates, size=nombre_lignes),
            "region": regions,
            "segment": segments,
            "canal": canaux,
            "categorie_produit": categories,
            "client_recurrent": client_recurrent,
            "unites": unites,
            "taux_remise": (taux_remise * 100).round(2),
            "depenses_marketing": depenses_marketing.round(2),
            "sessions_site": sessions_site.round().astype(int),
            "delai_livraison": delai_livraison,
            "tickets_support": tickets_support,
            "anciennete_client_mois": anciennete_client_mois.astype(int),
            "score_satisfaction": score_satisfaction,
            "valeur_commande": valeur_commande,
            "rachat_90_jours": rachat_90_jours,
        }
    ).sort_values("date_commande")

    return donnees.reset_index(drop=True)


def principal() -> None:
    racine_projet = Path(__file__).resolve().parents[2]
    chemin_sortie = racine_projet / "data" / "commandes_commerciales.csv"
    chemin_sortie.parent.mkdir(parents=True, exist_ok=True)
    construire_jeu_donnees().to_csv(chemin_sortie, index=False)
    print(f"Jeu de données écrit dans {chemin_sortie}")


if __name__ == "__main__":
    principal()

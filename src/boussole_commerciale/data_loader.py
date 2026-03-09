from __future__ import annotations

import pandas as pd

from .config import CHEMIN_DONNEES


RENOMMAGE_COLONNES = {
    "order_id": "id_commande",
    "order_date": "date_commande",
    "channel": "canal",
    "product_category": "categorie_produit",
    "is_returning_customer": "client_recurrent",
    "units": "unites",
    "discount_pct": "taux_remise",
    "marketing_spend": "depenses_marketing",
    "website_sessions": "sessions_site",
    "delivery_days": "delai_livraison",
    "support_tickets": "tickets_support",
    "customer_tenure_months": "anciennete_client_mois",
    "satisfaction_score": "score_satisfaction",
    "order_value": "valeur_commande",
    "repeat_purchase_next_90d": "rachat_90_jours",
}

RENOMMAGE_VALEURS = {
    "region": {
        "North America": "Amérique du Nord",
        "Europe": "Europe",
        "Africa": "Afrique",
        "Asia-Pacific": "Asie-Pacifique",
        "Latin America": "Amérique latine",
    },
    "segment": {
        "Enterprise": "Grand compte",
        "SMB": "PME",
        "Consumer": "Grand public",
    },
    "canal": {
        "Organic": "Organique",
        "Paid Search": "Recherche payante",
        "Referral": "Parrainage",
        "Email": "Email",
        "Social": "Social",
    },
    "categorie_produit": {
        "BI Platform": "Plateforme BI",
        "Data Prep": "Préparation des données",
        "Decision Support": "Aide à la décision",
        "Training Services": "Services de formation",
        "AI Insights": "Aide à la décision",
    },
}


def charger_donnees() -> pd.DataFrame:
    donnees = pd.read_csv(CHEMIN_DONNEES)
    donnees = donnees.rename(columns=RENOMMAGE_COLONNES)
    donnees["date_commande"] = pd.to_datetime(donnees["date_commande"])

    for colonne, renommage in RENOMMAGE_VALEURS.items():
        if colonne in donnees.columns:
            donnees[colonne] = donnees[colonne].replace(renommage)

    donnees["annee"] = donnees["date_commande"].dt.year
    donnees["mois"] = donnees["date_commande"].dt.to_period("M").astype(str)
    donnees["libelle_rachat"] = donnees["rachat_90_jours"].map({1: "Oui", 0: "Non"})
    return donnees


def appliquer_filtres(
    donnees: pd.DataFrame,
    regions: list[str] | None = None,
    segments: list[str] | None = None,
    canaux: list[str] | None = None,
    categories_produit: list[str] | None = None,
    annees: list[int] | None = None,
) -> pd.DataFrame:
    donnees_filtrees = donnees.copy()
    selections = {
        "region": regions,
        "segment": segments,
        "canal": canaux,
        "categorie_produit": categories_produit,
        "annee": annees,
    }
    for colonne, valeurs in selections.items():
        if valeurs:
            donnees_filtrees = donnees_filtrees[donnees_filtrees[colonne].isin(valeurs)]
    return donnees_filtrees

from __future__ import annotations

import pandas as pd


def synthese_executive(donnees: pd.DataFrame) -> list[str]:
    region_principale = donnees.groupby("region")["valeur_commande"].sum().idxmax()
    segment_principal = donnees.groupby("segment")["rachat_90_jours"].mean().idxmax()
    produit_principal = donnees.groupby("categorie_produit")["valeur_commande"].sum().idxmax()
    return [
        f"{region_principale} enregistre le volume de chiffre d'affaires le plus élevé sur la période.",
        f"{segment_principal} présente le taux de rachat le plus élevé parmi les segments observés.",
        f"{produit_principal} constitue la principale catégorie produit en valeur.",
    ]


def recit_inference(resultat_welch: dict, resultat_anova: dict, intervalle: dict) -> list[str]:
    return [
        f"La valeur moyenne des commandes est estimée à {intervalle['moyenne']:.0f}, avec un intervalle de confiance à 95 % compris entre {intervalle['borne_basse']:.0f} et {intervalle['borne_haute']:.0f}.",
        f"{resultat_welch['groupe_a']} vs {resultat_welch['groupe_b']} : p-value = {resultat_welch['p_valeur']:.4f}. {resultat_welch['interpretation']}",
        f"Comparaison des canaux : p-value = {resultat_anova['p_valeur']:.4f}. {resultat_anova['interpretation']}",
    ]


def recit_modelisation(metriques: dict[str, float], importance_variables: pd.DataFrame) -> list[str]:
    variables_principales = ", ".join(importance_variables.head(3)["variable"].tolist())
    return [
        f"Le modèle présente un score ROC AUC de {metriques['roc_auc']:.3f} et un score F1 de {metriques['score_f1']:.3f}.",
        f"Les variables les plus contributives sont {variables_principales}.",
        "Les résultats mettent en avant le rôle de la fidélisation, de la satisfaction et de l'engagement digital dans le rachat client.",
    ]

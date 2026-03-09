from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from .config import COLONNES_NUMERIQUES


def calculer_kpis(donnees: pd.DataFrame) -> dict[str, float]:
    return {
        "commandes": int(donnees.shape[0]),
        "chiffre_affaires": float(donnees["valeur_commande"].sum()),
        "panier_moyen": float(donnees["valeur_commande"].mean()),
        "taux_rachat": float(donnees["rachat_90_jours"].mean()),
        "satisfaction_moyenne": float(donnees["score_satisfaction"].mean()),
        "delai_livraison_moyen": float(donnees["delai_livraison"].mean()),
    }


def statistiques_descriptives(donnees: pd.DataFrame) -> pd.DataFrame:
    tableau_stats = donnees[COLONNES_NUMERIQUES].describe(percentiles=[0.25, 0.5, 0.75]).T
    tableau_stats = tableau_stats.rename(
        columns={
            "25%": "q1",
            "50%": "mediane",
            "75%": "q3",
            "std": "ecart_type",
            "mean": "moyenne",
            "min": "minimum",
            "max": "maximum",
        }
    )
    return tableau_stats[["moyenne", "mediane", "ecart_type", "minimum", "q1", "q3", "maximum"]].round(2)


def resume_par_groupe(donnees: pd.DataFrame, colonne_groupe: str) -> pd.DataFrame:
    resume = (
        donnees.groupby(colonne_groupe)
        .agg(
            commandes=("id_commande", "count"),
            chiffre_affaires=("valeur_commande", "sum"),
            panier_moyen=("valeur_commande", "mean"),
            taux_rachat=("rachat_90_jours", "mean"),
            satisfaction=("score_satisfaction", "mean"),
        )
        .reset_index()
    )
    resume["taux_rachat"] = (resume["taux_rachat"] * 100).round(1)
    return resume.round(2).sort_values("chiffre_affaires", ascending=False)


def intervalle_confiance_moyenne(serie: pd.Series, confiance: float = 0.95) -> dict[str, float]:
    echantillon = serie.dropna()
    moyenne = float(echantillon.mean())
    erreur_standard = stats.sem(echantillon)
    borne_basse, borne_haute = stats.t.interval(confiance, len(echantillon) - 1, loc=moyenne, scale=erreur_standard)
    return {"moyenne": moyenne, "borne_basse": float(borne_basse), "borne_haute": float(borne_haute)}


def test_welch(donnees: pd.DataFrame) -> dict[str, Any]:
    clients_recurrents = donnees.loc[donnees["client_recurrent"] == 1, "valeur_commande"]
    nouveaux_clients = donnees.loc[donnees["client_recurrent"] == 0, "valeur_commande"]
    statistique, p_valeur = stats.ttest_ind(clients_recurrents, nouveaux_clients, equal_var=False)
    return {
        "test": "Test de Welch",
        "metrique": "Valeur moyenne des commandes",
        "groupe_a": "Clients récurrents",
        "groupe_b": "Nouveaux clients",
        "moyenne_groupe_a": float(clients_recurrents.mean()),
        "moyenne_groupe_b": float(nouveaux_clients.mean()),
        "statistique": float(statistique),
        "p_valeur": float(p_valeur),
        "interpretation": (
            "L'écart observé est statistiquement significatif."
            if p_valeur < 0.05
            else "L'écart observé n'est pas statistiquement significatif."
        ),
    }


def anova_par_canal(donnees: pd.DataFrame) -> dict[str, Any]:
    groupes = [groupe["score_satisfaction"].values for _, groupe in donnees.groupby("canal")]
    statistique, p_valeur = stats.f_oneway(*groupes)
    return {
        "test": "ANOVA à un facteur",
        "metrique": "Score de satisfaction par canal",
        "statistique": float(statistique),
        "p_valeur": float(p_valeur),
        "interpretation": (
            "Au moins un canal présente un niveau de satisfaction sensiblement différent."
            if p_valeur < 0.05
            else "Les écarts de satisfaction entre canaux restent limités dans cet échantillon."
        ),
    }


def matrice_correlation(donnees: pd.DataFrame) -> pd.DataFrame:
    return donnees[COLONNES_NUMERIQUES + ["rachat_90_jours"]].corr(numeric_only=True).round(2)


def correlations_plus_fortes(matrice: pd.DataFrame, cible: str = "valeur_commande", nombre_top: int = 4) -> pd.DataFrame:
    serie = matrice[cible].drop(cible).sort_values(key=np.abs, ascending=False).head(nombre_top)
    return serie.reset_index().rename(columns={"index": "variable", cible: "correlation"})


def performance_mensuelle(donnees: pd.DataFrame) -> pd.DataFrame:
    performance = (
        donnees.groupby("mois")
        .agg(
            chiffre_affaires=("valeur_commande", "sum"),
            commandes=("id_commande", "count"),
            taux_rachat=("rachat_90_jours", "mean"),
        )
        .reset_index()
    )
    performance["taux_rachat"] = performance["taux_rachat"] * 100
    return performance.round(2)

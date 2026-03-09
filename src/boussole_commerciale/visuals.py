from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


PALETTE_COULEURS = ["#0f766e", "#0ea5e9", "#f59e0b", "#ef4444", "#7c3aed"]


def appliquer_theme(graphique):
    graphique.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15,23,42,0.0)",
        plot_bgcolor="rgba(15,23,42,0.0)",
        font={"color": "#e2e8f0"},
        margin=dict(l=40, r=30, t=60, b=40),
    )
    return graphique


def courbe_chiffre_affaires_mensuel(performance_mensuelle: pd.DataFrame):
    graphique = px.line(
        performance_mensuelle,
        x="mois",
        y="chiffre_affaires",
        markers=True,
        title="Évolution mensuelle du chiffre d'affaires",
        color_discrete_sequence=[PALETTE_COULEURS[0]],
    )
    graphique.update_layout(height=360, xaxis_title="", yaxis_title="Chiffre d'affaires", hovermode="x unified")
    return appliquer_theme(graphique)


def graphique_distribution(donnees: pd.DataFrame, colonne: str):
    libelles = {
        "valeur_commande": "la valeur des commandes",
        "score_satisfaction": "le score de satisfaction",
    }
    graphique = px.histogram(
        donnees,
        x=colonne,
        nbins=30,
        marginal="box",
        title=f"Distribution de {libelles.get(colonne, colonne.replace('_', ' '))}",
        color_discrete_sequence=[PALETTE_COULEURS[1]],
    )
    graphique.update_layout(height=360, bargap=0.05)
    return appliquer_theme(graphique)


def graphique_comparaison_categories(resume: pd.DataFrame, categorie: str):
    graphique = px.bar(
        resume,
        x=categorie,
        y="chiffre_affaires",
        color="taux_rachat",
        title=f"Chiffre d'affaires et taux de rachat par {categorie}",
        color_continuous_scale="Tealgrn",
        text="commandes",
    )
    graphique.update_layout(height=360, xaxis_title="", yaxis_title="Chiffre d'affaires")
    return appliquer_theme(graphique)


def carte_correlation(matrice: pd.DataFrame):
    graphique = px.imshow(
        matrice,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="RdBu_r",
        title="Matrice de corrélation",
    )
    graphique.update_layout(height=520)
    return appliquer_theme(graphique)


def nuage_relation(donnees: pd.DataFrame, axe_x: str, axe_y: str, couleur: str):
    graphique = px.scatter(
        donnees,
        x=axe_x,
        y=axe_y,
        color=couleur,
        size="valeur_commande",
        hover_data=["region", "segment", "categorie_produit"],
        title=f"{axe_y.replace('_', ' ').title()} selon {axe_x.replace('_', ' ').title()}",
        color_discrete_sequence=PALETTE_COULEURS,
    )
    graphique.update_layout(height=420)
    return appliquer_theme(graphique)


def graphique_taux_rachat_par_categorie(donnees: pd.DataFrame, categorie: str):
    resume = (
        donnees.groupby(categorie)
        .agg(taux_rachat=("rachat_90_jours", "mean"), chiffre_affaires=("valeur_commande", "sum"))
        .reset_index()
    )
    resume["taux_rachat"] = resume["taux_rachat"] * 100
    graphique = px.bar(
        resume.sort_values("taux_rachat", ascending=False),
        x=categorie,
        y="taux_rachat",
        color="chiffre_affaires",
        title=f"Taux de rachat par {categorie}",
        color_continuous_scale="Viridis",
    )
    graphique.update_layout(height=360, yaxis_title="Taux de rachat (%)")
    return appliquer_theme(graphique)

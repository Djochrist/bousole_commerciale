from __future__ import annotations

import sys
from pathlib import Path

import dash
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Input, Output, dash_table, dcc, html

RACINE_PROJET = Path(__file__).resolve().parent
DOSSIER_ASSETS = RACINE_PROJET / "assets"

sys.path.append(str(RACINE_PROJET / "src"))

from boussole_commerciale.analytics import (  # noqa: E402
    anova_par_canal,
    calculer_kpis,
    correlations_plus_fortes,
    intervalle_confiance_moyenne,
    matrice_correlation,
    performance_mensuelle,
    resume_par_groupe,
    statistiques_descriptives,
    test_welch,
)
from boussole_commerciale.data_loader import appliquer_filtres, charger_donnees  # noqa: E402
from boussole_commerciale.modeling import (  # noqa: E402
    entrainer_modele_rachat,
    graphique_importance_variables,
)
from boussole_commerciale.narrative import recit_inference, recit_modelisation, synthese_executive  # noqa: E402
from boussole_commerciale.visuals import (  # noqa: E402
    carte_correlation,
    courbe_chiffre_affaires_mensuel,
    graphique_comparaison_categories,
    graphique_distribution,
    graphique_taux_rachat_par_categorie,
    nuage_relation,
)

donnees = charger_donnees()


def options_filtre(colonne: str) -> list[dict]:
    return [{"label": valeur, "value": valeur} for valeur in sorted(donnees[colonne].unique())]


def carte_kpi(titre: str, valeur: str) -> dbc.Card:
    return dbc.Card(
        dbc.CardBody([html.Div(titre, className="kpi-title"), html.Div(valeur, className="kpi-value")]),
        className="kpi-card",
    )


def tableau(dataframe: pd.DataFrame) -> dash_table.DataTable:
    return dash_table.DataTable(
        data=dataframe.round(3).to_dict("records"),
        columns=[{"name": colonne, "id": colonne} for colonne in dataframe.columns],
        style_as_list_view=True,
        style_table={"overflowX": "auto"},
        style_cell={"backgroundColor": "#0f172a", "color": "#e2e8f0", "border": "none", "padding": "10px"},
        style_header={"backgroundColor": "#111827", "color": "#f8fafc", "fontWeight": "600", "border": "none"},
    )


def liste_insights(elements: list[str]) -> list[html.Div]:
    return [html.Div(element, className="insight-note") for element in elements]


def bloc_aide(titre: str, texte: str) -> html.Div:
    return html.Div([html.Div(titre, className="help-title"), html.P(texte, className="help-text")], className="help-block")


def guide_kpis() -> html.Div:
    return html.Div(
        [
            bloc_aide("Commandes", "Nombre total de commandes dans le périmètre filtré."),
            bloc_aide("Chiffre d'affaires", "Somme des montants des commandes sélectionnées."),
            bloc_aide("Panier moyen", "Montant moyen par commande."),
            bloc_aide("Taux de rachat", "Part des cas où un rachat a lieu dans les 90 jours."),
            bloc_aide("Satisfaction", "Note moyenne de satisfaction client sur 5."),
        ],
        className="help-grid",
    )


def introduction_onglet(onglet_actif: str) -> html.Div:
    explications = {
        "accueil": (
            "Lecture rapide",
            "Cette vue résume la performance globale. Commencez ici pour voir la tendance du chiffre d'affaires et les principaux points d'attention.",
        ),
        "descriptif": (
            "Analyse descriptive",
            "Cette section décrit les données telles qu'elles sont observées : moyennes, médianes, dispersion et comparaisons entre groupes.",
        ),
        "inference": (
            "Inférence statistique",
            "Cette section vérifie si certains écarts observés sont statistiquement solides. Une p-value faible indique qu'un écart a peu de chances d'être dû au hasard seul.",
        ),
        "correlation": (
            "Corrélations",
            "Cette section montre quelles variables évoluent ensemble. Une corrélation aide à repérer un lien, sans prouver une relation de cause à effet.",
        ),
        "modele": (
            "Modélisation",
            "Cette section estime la probabilité de rachat. L'exactitude, la précision, le rappel, le score F1 et le ROC AUC servent à évaluer la qualité du modèle.",
        ),
        "visualisations": (
            "Visualisations complémentaires",
            "Cette section facilite l'exploration visuelle des relations entre variables et des différences entre segments.",
        ),
    }
    titre, texte = explications[onglet_actif]
    return html.Div([html.Div(titre, className="section-note-title"), html.P(texte, className="section-note-text")], className="section-note")


def mise_en_page_accueil(donnees_filtrees: pd.DataFrame):
    return html.Div(
        [
            introduction_onglet("accueil"),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=courbe_chiffre_affaires_mensuel(performance_mensuelle(donnees_filtrees)), config={"displayModeBar": False}), lg=8),
                    dbc.Col(html.Div(liste_insights(synthese_executive(donnees_filtrees)), className="panel-card h-100"), lg=4),
                ],
                className="g-4",
            ),
            dbc.Row(
                [
                    dbc.Col(html.Div([html.H4("Performance par région"), tableau(resume_par_groupe(donnees_filtrees, "region"))], className="panel-card"), lg=6),
                    dbc.Col(html.Div([html.H4("Performance par segment"), tableau(resume_par_groupe(donnees_filtrees, "segment"))], className="panel-card"), lg=6),
                ],
                className="g-4 mt-1",
            ),
        ]
    )


def mise_en_page_descriptive(donnees_filtrees: pd.DataFrame):
    return html.Div(
        [
            introduction_onglet("descriptif"),
            dbc.Row(
                [
                    dbc.Col(html.Div([html.H4("Statistiques descriptives"), tableau(statistiques_descriptives(donnees_filtrees).reset_index())], className="panel-card"), lg=6),
                    dbc.Col(dcc.Graph(figure=graphique_comparaison_categories(resume_par_groupe(donnees_filtrees, "categorie_produit"), "categorie_produit"), config={"displayModeBar": False}), lg=6),
                ],
                className="g-4",
            ),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=graphique_distribution(donnees_filtrees, "valeur_commande"), config={"displayModeBar": False}), lg=6),
                    dbc.Col(dcc.Graph(figure=graphique_distribution(donnees_filtrees, "score_satisfaction"), config={"displayModeBar": False}), lg=6),
                ],
                className="g-4 mt-1",
            ),
        ]
    )


def mise_en_page_inference(donnees_filtrees: pd.DataFrame):
    resultat_welch = test_welch(donnees_filtrees)
    resultat_anova = anova_par_canal(donnees_filtrees)
    intervalle = intervalle_confiance_moyenne(donnees_filtrees["valeur_commande"])
    synthese = recit_inference(resultat_welch, resultat_anova, intervalle)
    graphique_boite = px.box(
        donnees_filtrees,
        x="libelle_rachat",
        y="valeur_commande",
        color="libelle_rachat",
        title="Valeur des commandes selon le rachat",
        color_discrete_sequence=["#0f766e", "#f59e0b"],
    )
    return html.Div(
        [
            introduction_onglet("inference"),
            dbc.Row(
                [
                    dbc.Col(carte_kpi("IC 95% du panier", f"${intervalle['borne_basse']:,.0f} - ${intervalle['borne_haute']:,.0f}"), lg=4),
                    dbc.Col(carte_kpi("p-value test de Welch", f"{resultat_welch['p_valeur']:.4f}"), lg=4),
                    dbc.Col(carte_kpi("p-value ANOVA", f"{resultat_anova['p_valeur']:.4f}"), lg=4),
                ],
                className="g-4",
            ),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=graphique_boite, config={"displayModeBar": False}), lg=7),
                    dbc.Col(html.Div([html.H4("Synthèse statistique"), *liste_insights(synthese)], className="panel-card h-100"), lg=5),
                ],
                className="g-4 mt-1",
            ),
        ]
    )


def mise_en_page_correlation(donnees_filtrees: pd.DataFrame):
    matrice = matrice_correlation(donnees_filtrees)
    top_correlations = correlations_plus_fortes(matrice, "rachat_90_jours", nombre_top=5)
    graphique_nuage = nuage_relation(donnees_filtrees, "sessions_site", "valeur_commande", "segment")
    return html.Div(
        [
            introduction_onglet("correlation"),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=carte_correlation(matrice), config={"displayModeBar": False}), lg=7),
                    dbc.Col(html.Div([html.H4("Variables les plus corrélées au rachat"), tableau(top_correlations)], className="panel-card h-100"), lg=5),
                ],
                className="g-4",
            ),
            dbc.Row([dbc.Col(dcc.Graph(figure=graphique_nuage, config={"displayModeBar": False}), lg=12)], className="g-4 mt-1"),
        ]
    )


def mise_en_page_modele(donnees_filtrees: pd.DataFrame):
    resultats_modele = entrainer_modele_rachat(donnees_filtrees)
    cartes_metriques = html.Div(
        [carte_kpi(libelle.upper(), f"{valeur:.3f}") for libelle, valeur in resultats_modele.metriques.items()],
        className="kpi-grid",
    )
    return html.Div(
        [
            introduction_onglet("modele"),
            cartes_metriques,
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=graphique_importance_variables(resultats_modele.importance_variables), config={"displayModeBar": False}), lg=7),
                    dbc.Col(
                        html.Div(
                            [
                                html.H4("Synthèse du modèle"),
                                *liste_insights(recit_modelisation(resultats_modele.metriques, resultats_modele.importance_variables)),
                                html.H4("Matrice de confusion", className="mt-4"),
                                tableau(resultats_modele.matrice_confusion.reset_index()),
                            ],
                            className="panel-card h-100",
                        ),
                        lg=5,
                    ),
                ],
                className="g-4 mt-1",
            ),
        ]
    )


def mise_en_page_visualisations(donnees_filtrees: pd.DataFrame):
    return html.Div(
        [
            introduction_onglet("visualisations"),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=graphique_taux_rachat_par_categorie(donnees_filtrees, "canal"), config={"displayModeBar": False}), lg=6),
                    dbc.Col(dcc.Graph(figure=graphique_taux_rachat_par_categorie(donnees_filtrees, "segment"), config={"displayModeBar": False}), lg=6),
                ],
                className="g-4",
            ),
            dbc.Row(
                [
                    dbc.Col(dcc.Graph(figure=nuage_relation(donnees_filtrees, "sessions_site", "valeur_commande", "categorie_produit"), config={"displayModeBar": False}), lg=6),
                    dbc.Col(dcc.Graph(figure=nuage_relation(donnees_filtrees, "delai_livraison", "score_satisfaction", "region"), config={"displayModeBar": False}), lg=6),
                ],
                className="g-4 mt-1",
            ),
        ]
    )


def creer_application_dash(server=None, routes_pathname_prefix: str = "/", requests_pathname_prefix: str | None = None) -> dash.Dash:
    application_dash = dash.Dash(
        __name__,
        server=server if server is not None else True,
        external_stylesheets=[dbc.themes.BOOTSTRAP],
        suppress_callback_exceptions=True,
        routes_pathname_prefix=routes_pathname_prefix,
        requests_pathname_prefix=requests_pathname_prefix or routes_pathname_prefix,
        assets_folder=str(DOSSIER_ASSETS),
    )
    application_dash.title = "Boussole Commerciale | Dash"

    application_dash.layout = dbc.Container(
        [
            html.Div(
                [
                    html.Div(
                        [
                            html.P("Boussole Commerciale", className="eyebrow"),
                            html.H1("Tableau de bord d'analyse commerciale"),
                            html.P(
                                "Suivi de la performance commerciale, analyses statistiques et lecture des facteurs liés au rachat."
                            ),
                        ],
                        className="hero-copy",
                    ),
                ],
                className="hero-banner",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        dbc.Card(
                            dbc.CardBody(
                                [
                                    html.H4("Filtres"),
                                    html.Label("Région"),
                                    dcc.Dropdown(id="filtre-region", options=options_filtre("region"), multi=True, value=sorted(donnees["region"].unique())),
                                    html.Label("Segment", className="mt-3"),
                                    dcc.Dropdown(id="filtre-segment", options=options_filtre("segment"), multi=True, value=sorted(donnees["segment"].unique())),
                                    html.Label("Canal", className="mt-3"),
                                    dcc.Dropdown(id="filtre-canal", options=options_filtre("canal"), multi=True, value=sorted(donnees["canal"].unique())),
                                    html.Label("Produit", className="mt-3"),
                                    dcc.Dropdown(id="filtre-produit", options=options_filtre("categorie_produit"), multi=True, value=sorted(donnees["categorie_produit"].unique())),
                                    html.Label("Année", className="mt-3"),
                                    dcc.Dropdown(id="filtre-annee", options=options_filtre("annee"), multi=True, value=sorted(donnees["annee"].unique())),
                                ]
                            ),
                            className="panel-card sticky-card",
                        ),
                        lg=3,
                    ),
                    dbc.Col(
                        [
                            html.Div(id="rangee-kpis", className="kpi-grid"),
                            html.Div(
                                [
                                    html.Div("Repères de lecture", className="section-note-title"),
                                    html.P(
                                        "Les indicateurs ci-dessous résument le périmètre filtré. Ils changent automatiquement selon la région, le segment, le canal, le produit et l'année sélectionnés.",
                                        className="section-note-text",
                                    ),
                                    guide_kpis(),
                                ],
                                className="section-note section-note-compact",
                            ),
                            dbc.Tabs(
                                [
                                    dbc.Tab(label="Accueil", tab_id="accueil"),
                                    dbc.Tab(label="Analyse descriptive", tab_id="descriptif"),
                                    dbc.Tab(label="Inférence", tab_id="inference"),
                                    dbc.Tab(label="Corrélations", tab_id="correlation"),
                                    dbc.Tab(label="Modèle", tab_id="modele"),
                                    dbc.Tab(label="Visualisations", tab_id="visualisations"),
                                ],
                                id="onglets",
                                active_tab="accueil",
                                className="onglets-tableau",
                            ),
                            html.Div(id="contenu-onglet", className="mt-4"),
                        ],
                        lg=9,
                    ),
                ],
                className="g-4",
            ),
        ],
        fluid=True,
        className="app-shell py-4",
    )

    @application_dash.callback(
        Output("rangee-kpis", "children"),
        Output("contenu-onglet", "children"),
        Input("onglets", "active_tab"),
        Input("filtre-region", "value"),
        Input("filtre-segment", "value"),
        Input("filtre-canal", "value"),
        Input("filtre-produit", "value"),
        Input("filtre-annee", "value"),
    )
    def rendre_tableau_de_bord(onglet_actif, regions, segments, canaux, produits, annees):
        donnees_filtrees = appliquer_filtres(
            donnees,
            regions=regions,
            segments=segments,
            canaux=canaux,
            categories_produit=produits,
            annees=annees,
        )

        if donnees_filtrees.empty:
            vide = html.Div("Aucune donnée pour cette sélection.", className="panel-card p-4")
            return [], vide

        kpis = calculer_kpis(donnees_filtrees)
        cartes = [
            carte_kpi("Commandes", f"{kpis['commandes']:,}"),
            carte_kpi("Chiffre d'affaires", f"${kpis['chiffre_affaires']:,.0f}"),
            carte_kpi("Panier moyen", f"${kpis['panier_moyen']:,.0f}"),
            carte_kpi("Taux de rachat", f"{kpis['taux_rachat'] * 100:.1f}%"),
            carte_kpi("Satisfaction", f"{kpis['satisfaction_moyenne']:.2f}/5"),
        ]

        if onglet_actif == "accueil":
            return cartes, mise_en_page_accueil(donnees_filtrees)
        if onglet_actif == "descriptif":
            return cartes, mise_en_page_descriptive(donnees_filtrees)
        if onglet_actif == "inference":
            return cartes, mise_en_page_inference(donnees_filtrees)
        if onglet_actif == "correlation":
            return cartes, mise_en_page_correlation(donnees_filtrees)
        if onglet_actif == "modele":
            return cartes, mise_en_page_modele(donnees_filtrees)
        return cartes, mise_en_page_visualisations(donnees_filtrees)

    return application_dash


app = creer_application_dash()


if __name__ == "__main__":
    app.run(debug=True)

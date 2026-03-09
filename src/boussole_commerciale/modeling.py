from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
import plotly.express as px
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from .config import COLONNE_CIBLE, VARIABLES_MODELE


@dataclass
class ResultatsModelisation:
    metriques: dict[str, float]
    importance_variables: pd.DataFrame
    tableau_evaluation: pd.DataFrame
    matrice_confusion: pd.DataFrame


def entrainer_modele_rachat(donnees: pd.DataFrame) -> ResultatsModelisation:
    variables_explicatives = donnees[VARIABLES_MODELE]
    variable_cible = donnees[COLONNE_CIBLE]

    variables_categorielles = variables_explicatives.select_dtypes(include="object").columns.tolist()
    variables_numeriques = [colonne for colonne in VARIABLES_MODELE if colonne not in variables_categorielles]

    preprocesseur = ColumnTransformer(
        transformers=[
            (
                "categoriel",
                Pipeline([("imputation", SimpleImputer(strategy="most_frequent")), ("encodage", OneHotEncoder(handle_unknown="ignore"))]),
                variables_categorielles,
            ),
            ("numerique", Pipeline([("imputation", SimpleImputer(strategy="median"))]), variables_numeriques),
        ]
    )

    modele = Pipeline(
        steps=[
            ("preprocesseur", preprocesseur),
            ("classifieur", RandomForestClassifier(n_estimators=300, max_depth=8, random_state=42)),
        ]
    )

    variables_apprentissage, variables_test, cible_apprentissage, cible_test = train_test_split(
        variables_explicatives, variable_cible, test_size=0.25, random_state=42, stratify=variable_cible
    )
    modele.fit(variables_apprentissage, cible_apprentissage)
    probabilites = modele.predict_proba(variables_test)[:, 1]
    predictions = (probabilites >= 0.5).astype(int)

    metriques = {
        "exactitude": accuracy_score(cible_test, predictions),
        "precision": precision_score(cible_test, predictions),
        "rappel": recall_score(cible_test, predictions),
        "score_f1": f1_score(cible_test, predictions),
        "roc_auc": roc_auc_score(cible_test, probabilites),
    }

    noms_variables = modele.named_steps["preprocesseur"].get_feature_names_out()
    importances = modele.named_steps["classifieur"].feature_importances_
    importance_variables = (
        pd.DataFrame({"variable": noms_variables, "importance": importances})
        .sort_values("importance", ascending=False)
        .head(12)
    )
    importance_variables["variable"] = (
        importance_variables["variable"].str.replace("categoriel__", "", regex=False).str.replace("numerique__", "", regex=False)
    )

    tableau_evaluation = variables_test.copy()
    tableau_evaluation["reel"] = cible_test.values
    tableau_evaluation["probabilite_predite"] = probabilites
    tableau_evaluation["classe_predite"] = predictions

    matrice_confusion = pd.DataFrame(
        confusion_matrix(cible_test, predictions),
        index=["Réel : Non", "Réel : Oui"],
        columns=["Prédit : Non", "Prédit : Oui"],
    )

    return ResultatsModelisation(
        metriques={cle: round(valeur, 3) for cle, valeur in metriques.items()},
        importance_variables=importance_variables.reset_index(drop=True),
        tableau_evaluation=tableau_evaluation.reset_index(drop=True),
        matrice_confusion=matrice_confusion,
    )


def graphique_importance_variables(importance_variables: pd.DataFrame):
    return px.bar(
        importance_variables.sort_values("importance"),
        x="importance",
        y="variable",
        orientation="h",
        title="Importance des variables dans la prédiction du rachat",
        color="importance",
        color_continuous_scale="Tealgrn",
        template="plotly_dark",
    ).update_layout(
        coloraxis_showscale=False,
        height=420,
        paper_bgcolor="rgba(15,23,42,0.0)",
        plot_bgcolor="rgba(15,23,42,0.0)",
        font={"color": "#e2e8f0"},
    )

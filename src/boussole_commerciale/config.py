from pathlib import Path

RACINE_PROJET = Path(__file__).resolve().parents[2]
CHEMIN_DONNEES = RACINE_PROJET / "data" / "commandes_commerciales.csv"
if not CHEMIN_DONNEES.exists():
    CHEMIN_DONNEES = RACINE_PROJET / "data" / "commercial_orders.csv"

COLONNES_NUMERIQUES = [
    "valeur_commande",
    "taux_remise",
    "unites",
    "depenses_marketing",
    "sessions_site",
    "delai_livraison",
    "score_satisfaction",
    "tickets_support",
    "anciennete_client_mois",
]

COLONNES_FILTRES = ["region", "segment", "canal", "categorie_produit", "annee"]

VARIABLES_MODELE = [
    "region",
    "segment",
    "canal",
    "categorie_produit",
    "client_recurrent",
    "taux_remise",
    "unites",
    "depenses_marketing",
    "sessions_site",
    "delai_livraison",
    "score_satisfaction",
    "tickets_support",
    "anciennete_client_mois",
]

COLONNE_CIBLE = "rachat_90_jours"

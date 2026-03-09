from __future__ import annotations

import sys
from pathlib import Path

from flask import Flask, render_template_string

RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.append(str(RACINE_PROJET))
sys.path.append(str(RACINE_PROJET / "src"))

from app_dash import creer_application_dash  # noqa: E402

app = Flask(__name__)
creer_application_dash(server=app, routes_pathname_prefix="/dash/", requests_pathname_prefix="/dash/")

STYLES_COMMUNS = """
<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #08101d;
      --bg-soft: rgba(10, 20, 36, 0.92);
      --bg-panel: rgba(12, 24, 43, 0.92);
      --line: rgba(148, 163, 184, 0.14);
      --text: #e5eefb;
      --muted: #98a8bf;
      --accent: #0f766e;
      --accent-2: #38bdf8;
      --shadow: 0 28px 80px rgba(2, 6, 23, 0.42);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Inter", sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at top left, rgba(15, 118, 110, 0.24), transparent 28%),
        radial-gradient(circle at top right, rgba(56, 189, 248, 0.16), transparent 24%),
        linear-gradient(180deg, #020617 0%, var(--bg) 100%);
    }
    a { color: inherit; text-decoration: none; }
    .shell { width: min(1160px, calc(100% - 32px)); margin: 0 auto; padding: 28px 0 52px; }
    .topbar, .panel, .hero, .card {
      border: 1px solid var(--line);
      border-radius: 24px;
      box-shadow: var(--shadow);
    }
    .topbar {
      display: flex; align-items: center; justify-content: space-between; gap: 18px;
      margin-bottom: 18px; padding: 14px 18px; background: rgba(8, 16, 29, 0.72);
    }
    .brand { display: flex; align-items: center; gap: 12px; }
    .brand-mark {
      width: 42px; height: 42px; border-radius: 14px;
      background: linear-gradient(135deg, rgba(15, 118, 110, 0.95), rgba(56, 189, 248, 0.95));
    }
    .brand-name, h1, h2, h3 { font-family: "Manrope", sans-serif; letter-spacing: -0.03em; }
    .brand-note, .footer-note { color: var(--muted); font-size: 0.92rem; }
    .topbar-links { display: flex; gap: 10px; flex-wrap: wrap; }
    .mini-link, .button {
      display: inline-flex; align-items: center; justify-content: center; min-height: 48px;
      padding: 0 18px; border-radius: 14px; font-weight: 700;
    }
    .mini-link { background: rgba(15, 23, 42, 0.68); border: 1px solid rgba(148, 163, 184, 0.12); }
    .button-primary { background: linear-gradient(90deg, var(--accent), var(--accent-2)); color: white; }
    .button-secondary { background: rgba(12, 24, 43, 0.88); border: 1px solid var(--line); }
    .hero, .panel, .card { background: var(--bg-soft); }
    .hero { padding: 42px; }
    .hero-grid, .grid, .guide-grid, .stats, .info-grid, .cta-row { display: grid; gap: 18px; }
    .hero-grid { grid-template-columns: 1.2fr 0.8fr; }
    .grid { grid-template-columns: 1.25fr 0.95fr; margin-top: 26px; }
    .guide-grid { grid-template-columns: 1fr; margin-top: 26px; }
    .stats, .info-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .cta-row { grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); }
    .eyebrow { text-transform: uppercase; letter-spacing: 0.16em; font-size: 0.72rem; color: #7dd3fc; margin: 0 0 16px; }
    h1 { font-size: clamp(2.5rem, 5vw, 4.6rem); line-height: 0.95; margin: 0 0 18px; }
    .lead, .section-text { color: #ccdae9; line-height: 1.78; }
    .panel, .card { padding: 24px; }
    .metric, .definition-item, .info-card, .audience-note {
      padding: 16px 18px; border-radius: 18px; background: rgba(10, 20, 36, 0.82);
      border: 1px solid rgba(148, 163, 184, 0.12);
    }
    .hero-metrics { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
    .metric-label, .label { color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.14em; margin-bottom: 10px; }
    .metric-value, .value { font-family: "Manrope", sans-serif; font-weight: 800; }
    .definition-list { display: grid; gap: 12px; }
    .definition-item strong { display: block; margin-bottom: 6px; color: #f8fbff; }
    .footer-note { margin-top: 18px; text-align: center; }
    @media (max-width: 900px) {
      .topbar { flex-direction: column; align-items: flex-start; }
      .hero-grid, .grid, .stats, .info-grid, .hero-metrics { grid-template-columns: 1fr; }
      .shell { width: min(100% - 20px, 1180px); }
    }
  </style>
</head>
"""

PAGE_ACCUEIL = (
    STYLES_COMMUNS
    + """
<body>
  <main class="shell">
    <section class="topbar">
      <div class="brand">
        <div class="brand-mark"></div>
        <div>
          <div class="brand-name">Boussole Commerciale</div>
          <div class="brand-note">Analyse commerciale, statistiques et modélisation.</div>
        </div>
      </div>
      <div class="topbar-links">
        <a class="mini-link" href="/guide/">Guide de lecture</a>
        <a class="mini-link" href="/dash/">Dash</a>
      </div>
    </section>
    <section class="hero">
      <div class="hero-grid">
        <div>
          <p class="eyebrow">Analyse commerciale</p>
          <h1>Boussole Commerciale</h1>
          <p class="lead">Une interface claire pour suivre la performance, comprendre les écarts et explorer les facteurs associés au rachat client.</p>
          <div class="cta-row">
            <a class="button button-primary" href="/dash/">Ouvrir Dash</a>
            <a class="button button-secondary" href="/guide/">Comprendre les analyses</a>
          </div>
        </div>
        <div class="hero-metrics">
          <div class="metric"><div class="metric-label">Périmètre</div><div class="metric-value">Commerce multi-région</div></div>
          <div class="metric"><div class="metric-label">Interface</div><div class="metric-value">Dash</div></div>
          <div class="metric"><div class="metric-label">Méthodes</div><div class="metric-value">Statistiques, corrélations, modélisation</div></div>
          <div class="metric"><div class="metric-label">Lecture</div><div class="metric-value">Pilotage et compréhension</div></div>
        </div>
      </div>
    </section>
    <section class="grid">
      <article class="panel">
        <h2>Présentation</h2>
        <p class="lead">L'application centralise les indicateurs commerciaux, les analyses statistiques et les visualisations afin de faciliter l'exploration des résultats par région, segment, canal et catégorie produit.</p>
        <ul>
          <li>Suivi des KPI commerciaux et de la performance mensuelle.</li>
          <li>Analyse descriptive par région, segment, canal et catégorie produit.</li>
          <li>Tests statistiques pour comparer les écarts entre populations.</li>
          <li>Corrélations pour identifier les variables liées au rachat client.</li>
          <li>Modèle prédictif pour estimer la probabilité de rachat à 90 jours.</li>
        </ul>
      </article>
      <aside class="panel">
        <h2>Fonctionnalités</h2>
        <div class="stats">
          <div class="card"><div class="label">Analyse</div><div class="value">Vue descriptive</div><p>KPI, distributions et comparaisons segmentées.</p></div>
          <div class="card"><div class="label">Statistiques</div><div class="value">Inférence</div><p>Tests d'hypothèses et intervalles de confiance.</p></div>
          <div class="card"><div class="label">Modélisation</div><div class="value">Probabilité de rachat</div><p>Estimation du rachat et lecture des variables les plus contributives.</p></div>
          <div class="card"><div class="label">Visualisation</div><div class="value">Navigation par onglets</div><p>Interface interactive structurée autour d'une base analytique commune.</p></div>
        </div>
      </aside>
    </section>
    <div class="footer-note">Application web d'analyse commerciale avec page de lecture méthodologique et tableau de bord Dash.</div>
  </main>
</body>
</html>
"""
)

PAGE_GUIDE = (
    STYLES_COMMUNS
    + """
<body>
  <main class="shell">
    <section class="topbar">
      <div class="brand">
        <div class="brand-mark"></div>
        <div>
          <div class="brand-name">Boussole Commerciale</div>
          <div class="brand-note">Analyse commerciale, statistiques et modélisation.</div>
        </div>
      </div>
      <div class="topbar-links">
        <a class="mini-link" href="/">Accueil</a>
        <a class="mini-link" href="/guide/">Guide de lecture</a>
        <a class="mini-link" href="/dash/">Dash</a>
      </div>
    </section>
    <section class="hero">
      <p class="eyebrow">Guide de lecture</p>
      <h1>Comprendre les indicateurs, les analyses et la logique du tableau de bord.</h1>
      <p class="lead">Cette page explique les métriques et les méthodes dans un langage accessible, tout en gardant les repères techniques utiles à un lecteur plus expérimenté.</p>
      <div class="cta-row">
        <a class="button button-primary" href="/dash/">Ouvrir Dash</a>
        <a class="button button-secondary" href="/">Retour à l'accueil</a>
      </div>
    </section>
    <section class="guide-grid">
      <article class="panel">
        <h2>1. Finalité du projet</h2>
        <p class="section-text">Boussole Commerciale analyse une activité commerciale à partir d'un historique de commandes. Le tableau de bord permet d'examiner la performance globale, de comparer plusieurs segments de clientèle et d'évaluer les facteurs associés au rachat dans les 90 jours.</p>
        <div class="audience-note">La plateforme répond à trois questions simples : combien l'activité génère, où se situent les écarts de performance et quels éléments semblent influencer le rachat. Pour les lecteurs plus familiers avec l'analyse de données, elle combine aussi analyse descriptive, inférence statistique, corrélations et classification supervisée.</div>
      </article>
      <article class="panel">
        <h2>2. Données utilisées</h2>
        <p class="section-text">Le projet s'appuie sur un fichier de commandes contenant la date, la région, le segment client, le canal d'acquisition, la catégorie produit, les volumes, la valeur de commande, les dépenses marketing, le trafic web, la satisfaction, les tickets support et une variable cible indiquant s'il y a eu rachat dans les 90 jours.</p>
        <div class="info-grid">
          <div class="info-card"><h3>Variables métier</h3><div class="definition-list"><div class="definition-item"><strong>Région</strong>Zone géographique de la commande.</div><div class="definition-item"><strong>Segment</strong>Type de clientèle.</div><div class="definition-item"><strong>Canal</strong>Origine commerciale ou marketing de l'acquisition.</div><div class="definition-item"><strong>Catégorie produit</strong>Famille de produit ou de service vendue.</div></div></div>
          <div class="info-card"><h3>Variables quantitatives</h3><div class="definition-list"><div class="definition-item"><strong>Valeur de commande</strong>Montant de la commande.</div><div class="definition-item"><strong>Unités</strong>Nombre d'unités commandées.</div><div class="definition-item"><strong>Dépenses marketing</strong>Investissement marketing lié à la vente.</div><div class="definition-item"><strong>Sessions site</strong>Nombre de sessions web liées au parcours client.</div><div class="definition-item"><strong>Score de satisfaction</strong>Mesure d'expérience client.</div><div class="definition-item"><strong>Délai de livraison</strong>Temps moyen de livraison.</div></div></div>
        </div>
      </article>
      <article class="panel">
        <h2>3. Signification des KPI</h2>
        <p class="section-text">Les KPI, ou indicateurs clés de performance, sont les chiffres de synthèse affichés en haut du dashboard. Ils donnent une lecture rapide de l'activité avant d'entrer dans les détails.</p>
        <div class="definition-list">
          <div class="definition-item"><strong>Commandes</strong>Nombre de commandes dans la sélection active.</div>
          <div class="definition-item"><strong>Chiffre d'affaires</strong>Somme de la valeur des commandes sur le périmètre filtré.</div>
          <div class="definition-item"><strong>Panier moyen</strong>Valeur moyenne des commandes.</div>
          <div class="definition-item"><strong>Taux de rachat</strong>Part des cas où un rachat a lieu dans les 90 jours.</div>
          <div class="definition-item"><strong>Satisfaction</strong>Moyenne des notes de satisfaction client.</div>
        </div>
      </article>
      <article class="panel">
        <h2>4. Analyses réalisées</h2>
        <div class="info-grid">
          <div class="info-card"><h3>Analyse descriptive</h3><p class="section-text">Elle décrit les données : moyennes, médianes, dispersion et comparaisons entre groupes.</p></div>
          <div class="info-card"><h3>Inférence statistique</h3><p class="section-text">Elle utilise un intervalle de confiance, un test de Welch et une ANOVA pour vérifier si les écarts observés sont solides statistiquement.</p></div>
          <div class="info-card"><h3>Corrélations</h3><p class="section-text">La corrélation indique si deux variables ont tendance à évoluer ensemble, sans prouver une relation de cause à effet.</p></div>
          <div class="info-card"><h3>Modélisation prédictive</h3><p class="section-text">Le modèle estime la probabilité de rachat à partir des variables commerciales, comportementales et relationnelles.</p></div>
        </div>
      </article>
    </section>
    <div class="footer-note">Guide de lecture destiné à accompagner l'utilisation du tableau de bord Dash.</div>
  </main>
</body>
</html>
"""
)


@app.route("/")
def accueil():
    return render_template_string(PAGE_ACCUEIL)


@app.route("/guide/")
def guide():
    return render_template_string(PAGE_GUIDE)

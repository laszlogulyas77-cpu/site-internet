from __future__ import annotations

import json
import re
import unicodedata
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(".")
BASE = "https://www.groupe-serilec.fr"
PROJECTS_FILE = ROOT / "data/projects.json"
OUT = ROOT / "realisations"
SITEMAP = ROOT / "sitemap.xml"

INCOMPLETE_MARKERS = (
    "a completer",
    "a preciser",
    "issue du site historique",
    "details a completer",
    "details de mission a completer",
    "photo a ajouter",
)

def plain(value: object) -> str:
    return str(value or "").strip()

def normalized(value: object) -> str:
    text = unicodedata.normalize("NFKD", plain(value))
    return "".join(ch for ch in text if not unicodedata.combining(ch)).lower()

def slugify(value: object) -> str:
    text = normalized(value)
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:90] or "projet-serilec"

def eligible(project: dict) -> bool:
    if project.get("published", True) is False:
        return False
    title = plain(project.get("title"))
    description = plain(project.get("description"))
    location = plain(project.get("location"))
    services = project.get("services") or []
    image = plain(project.get("image"))
    haystack = normalized(" ".join([title, description, image]))
    if not title or len(description) < 70 or not location or not services:
        return False
    if not image or image.endswith("photo-a-ajouter.svg"):
        return False
    return not any(marker in haystack for marker in INCOMPLETE_MARKERS)

def rel_asset(path: object) -> str:
    value = plain(path)
    if not value:
        return "../assets/uploads/references/photo-a-ajouter.svg"
    if value.startswith(("http://", "https://")):
        return escape(value)
    return "../" + escape(value.lstrip("/"))

def expertise_links(project: dict) -> list[tuple[str, str]]:
    links: list[tuple[str, str]] = []
    category = plain(project.get("category"))
    if category == "hotel":
        links.append(("../electricite-hotellerie-paris.html", "Électricité hôtelière à Paris"))
    if category == "office":
        links.append(("../electricite-bureaux-paris-ile-de-france.html", "Électricité bureaux Paris / IDF"))
    if category == "retail":
        links.append(("../electricite-retail-paris-ile-de-france.html", "Électricité retail et commerces"))
    if category == "restaurant":
        links.append(("../electricite-restaurants-paris-ile-de-france.html", "Électricité restaurants"))
    services = {normalized(item) for item in (project.get("services") or [])}
    if "cfo" in services or "cfa" in services:
        links.append(("../cfo-cfa-paris-ile-de-france.html", "CFO / CFA Paris & Île-de-France"))
    if "gtb" in services or "gtc" in services:
        links.append(("../gtb-gtc-paris-ile-de-france.html", "Gestion technique du bâtiment GTB/GTC"))
    if "ssi" in services:
        links.append(("../ssi-securite-incendie-paris-ile-de-france.html", "Installation et rénovation SSI"))
    links.append(("../maintenance-electrique-tertiaire-paris-ile-de-france.html", "Maintenance électrique tertiaire"))
    seen = set()
    deduped = []
    for href, label in links:
        if href in seen:
            continue
        seen.add(href)
        deduped.append((href, label))
    return deduped

def render_page(project: dict, slug: str) -> str:
    title = plain(project.get("title"))
    description = plain(project.get("description"))
    location = plain(project.get("location"))
    client = plain(project.get("client"))
    year = plain(project.get("year"))
    category_label = plain(project.get("category_label")) or "Projet tertiaire"
    services = [plain(item) for item in (project.get("services") or []) if plain(item)]
    image = rel_asset(project.get("image"))
    gallery = [rel_asset(item) for item in (project.get("gallery") or []) if plain(item)]
    canonical = f"{BASE}/realisations/{slug}.html"
    meta_description = f"{title} — {description}"
    if len(meta_description) > 158:
        meta_description = meta_description[:155].rstrip() + "…"
    chips = "".join(f"<span>{escape(item)}</span>" for item in services)
    details = []
    if location:
        details.append(f"<div><strong>Localisation</strong><span>{escape(location)}</span></div>")
    if year:
        details.append(f"<div><strong>Année</strong><span>{escape(year)}</span></div>")
    if client:
        details.append(f"<div><strong>Client / MOA</strong><span>{escape(client)}</span></div>")
    details_html = "".join(details)
    gallery_html = ""
    if gallery:
        gallery_html = (
            '<section class="section section-soft"><div class="container"><div class="section-head"><div>'
            '<span class="eyebrow">Galerie</span><h2>Le projet en images</h2></div></div>'
            '<div class="grid grid-3 detail-gallery">'
            + "".join(f'<img src="{src}" alt="{escape(title)}" loading="lazy">' for src in gallery)
            + "</div></div></section>"
        )
    related = "".join(
        f'<a class="news-link" href="{href}">{escape(label)}</a>'
        for href, label in expertise_links(project)
    )
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": canonical + "#webpage",
                "url": canonical,
                "name": f"{title} | Réalisation SERILEC",
                "description": description,
                "inLanguage": "fr-FR",
                "about": {
                    "@type": "Organization",
                    "name": "SERILEC",
                    "url": BASE + "/",
                },
                "primaryImageOfPage": {
                    "@type": "ImageObject",
                    "url": f"{BASE}/{plain(project.get('image')).lstrip('/')}",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Projets réalisés", "item": BASE + "/projets.html"},
                    {"@type": "ListItem", "position": 3, "name": title, "item": canonical},
                ],
            },
        ],
    }, ensure_ascii=False, separators=(",", ":"))
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(meta_description)}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<title>{escape(title)} | Réalisation SERILEC</title><link rel="canonical" href="{escape(canonical)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="SERILEC"><meta property="og:title" content="{escape(title)} | Réalisation SERILEC">
<meta property="og:description" content="{escape(meta_description)}"><meta property="og:url" content="{escape(canonical)}"><meta property="og:image" content="{BASE}/{escape(plain(project.get("image")).lstrip("/"))}">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../assets/css/styles.css"><link rel="stylesheet" href="../assets/css/brand-fix.css?v=20260811-stable-v18">
<style>.detail-hero{{display:grid;grid-template-columns:1.15fr .85fr;gap:42px;align-items:center}}.detail-hero img{{width:100%;height:420px;object-fit:cover;border-radius:22px}}.detail-tags{{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0}}.detail-tags span{{border:1px solid rgba(0,26,54,.14);border-radius:999px;padding:8px 12px;font-size:.82rem;font-weight:700}}.detail-facts{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:28px}}.detail-facts div{{padding:18px;border-radius:16px;background:#f4f7fa}}.detail-facts strong,.detail-facts span{{display:block}}.detail-facts span{{margin-top:7px}}.detail-gallery img{{width:100%;height:290px;object-fit:cover;border-radius:18px}}.detail-related{{display:flex;gap:14px;flex-wrap:wrap;margin-top:18px}}@media(max-width:800px){{.detail-hero{{grid-template-columns:1fr}}.detail-hero img{{height:280px}}.detail-facts{{grid-template-columns:1fr}}}}</style>
<script type="application/ld+json">{jsonld}</script></head><body>
<header class="site-header"><div class="container nav-wrap"><a class="logo" href="../index.html" aria-label="SERILEC — Accueil"><span class="logo-mark">S</span><span class="logo-copy">SERILEC<small>ÉLECTRICITÉ • CFO • CFA</small></span></a><button class="menu-toggle" aria-label="Ouvrir le menu" aria-expanded="false">☰</button><nav class="nav-links"><a href="../index.html">Accueil</a><a href="../competences.html">Compétences</a><a class="active" href="../projets.html">Projets réalisés</a><a href="../partenaires.html">Clients & Partenaires</a><a href="../actualites.html">Actualités</a><a class="nav-cta" href="../index.html#contact">Nous contacter</a></nav></div></header>
<main><section class="page-hero projets"><div class="container"><span class="eyebrow">{escape(category_label)} • Réalisation SERILEC</span><h1>{escape(title)}</h1><p>{escape(location)}</p></div></section>
<section class="section"><div class="container detail-hero"><div><span class="eyebrow">Mission</span><h2>{escape(title)}</h2><p class="lead">{escape(description)}</p><div class="detail-tags">{chips}</div><div class="detail-facts">{details_html}</div></div><img src="{image}" alt="{escape(plain(project.get("alt")) or title)}"></div></section>
{gallery_html}
<section class="section"><div class="container"><div class="band"><div class="band-grid"><div><span class="eyebrow">Expertises associées</span><h2>Un projet tertiaire à étudier ?</h2><p>Découvrez nos expertises liées à cette réalisation ou contactez SERILEC pour votre opération.</p><div class="detail-related">{related}</div></div><div><a class="btn btn-primary" href="mailto:contact@groupe-serilec.fr">contact@groupe-serilec.fr</a><p style="margin-top:14px"><a class="news-link" href="../projets.html">Retour à toutes les réalisations</a></p></div></div></div></div></section></main>
<footer class="site-footer"><div class="container"><div class="footer-grid"><div class="footer-brand"><div class="footer-logo"><span class="logo-mark">S</span>SERILEC</div><p>Entreprise d’électricité générale spécialisée dans les projets tertiaires à forte exigence technique et architecturale.</p></div><div><div class="footer-title">Navigation</div><div class="footer-links"><a href="../index.html">Accueil</a><a href="../competences.html">Compétences</a><a href="../projets.html">Projets réalisés</a><a href="../actualites.html">Actualités</a></div></div><div><div class="footer-title">Expertises</div><div class="footer-links"><a href="../electricite-bureaux-paris-ile-de-france.html">Électricité bureaux</a><a href="../electricite-hotellerie-paris.html">Électricité hôtelière</a><a href="../cfo-cfa-paris-ile-de-france.html">CFO / CFA</a><a href="../maintenance-electrique-tertiaire-paris-ile-de-france.html">Maintenance</a></div></div><div><div class="footer-title">Contact</div><div class="footer-links"><a href="mailto:contact@groupe-serilec.fr">contact@groupe-serilec.fr</a><a href="tel:0160638754">01 60 63 87 54</a><span>Île-de-France • France</span></div></div></div><div class="footer-bottom"><span>© 2026 SERILEC</span><span>Entreprise générale d’électricité — Cesson</span></div></div></footer><script src="../assets/js/main.js?v=20260811-stable-v18"></script></body></html>'''

def add_links(path: Path, projects: list[tuple[dict, str]]) -> None:
    if not path.exists():
        return
    html = path.read_text(encoding="utf-8")
    for project, slug in projects:
        title = escape(plain(project.get("title")))
        old = f"<h3>{title}</h3>"
        new = f'<h3><a href="realisations/{slug}.html" style="color:inherit;text-decoration:none">{title}</a></h3>'
        html = html.replace(old, new)
    path.write_text(html, encoding="utf-8")

def append_sitemap(projects: list[tuple[dict, str]]) -> None:
    if not SITEMAP.exists():
        return
    xml = SITEMAP.read_text(encoding="utf-8")
    entries = []
    today = date.today().isoformat()
    for _, slug in projects:
        loc = f"{BASE}/realisations/{slug}.html"
        if f"<loc>{loc}</loc>" in xml:
            continue
        entries.append(
            "  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <lastmod>{today}</lastmod>\n"
            "    <changefreq>yearly</changefreq>\n"
            "    <priority>0.7</priority>\n"
            "  </url>"
        )
    if entries:
        xml = xml.replace("</urlset>", "\n".join(entries) + "\n</urlset>", 1)
        SITEMAP.write_text(xml, encoding="utf-8")

if not PROJECTS_FILE.exists():
    raise SystemExit(0)

projects = json.loads(PROJECTS_FILE.read_text(encoding="utf-8"))
selected = [(project, slugify(project.get("title"))) for project in projects if eligible(project)]

OUT.mkdir(parents=True, exist_ok=True)
for project, slug in selected:
    (OUT / f"{slug}.html").write_text(render_page(project, slug), encoding="utf-8")

add_links(ROOT / "projets.html", selected)
add_links(ROOT / "index.html", selected)
append_sitemap(selected)

print(f"{len(selected)} fiches chantier SEO générées.")

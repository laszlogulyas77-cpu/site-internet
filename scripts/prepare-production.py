from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

ROOT = Path('.')
BASE = 'https://www.groupe-serilec.fr'

site = json.loads((ROOT / 'data/site.json').read_text(encoding='utf-8'))
hero_image = (site.get('home') or {}).get('hero_image') or ''
hero_url = f"{BASE}/{hero_image}" if hero_image else f"{BASE}/assets/uploads/chatgpt-image-10-aout-2026-235845.png"
logo_url = f"{BASE}/{site.get('logo', 'assets/uploads/chatgpt-image-10-aout-2026-235845.png')}"
linkedin_url = site.get('linkedin_url', 'https://www.linkedin.com/company/groupe-serilec')

pages = {
    'index.html': {
        'path': '/',
        'label': 'Accueil',
        'title': 'Entreprise d’électricité tertiaire à Paris & Île-de-France | SERILEC',
        'description': 'SERILEC, entreprise familiale créée en 1980, réalise les installations électriques CFO, CFA, SSI, GTB, photovoltaïque, IRVE et maintenance pour hôtels, bureaux et bâtiments tertiaires à Paris, en Île-de-France et en France.',
        'priority': '1.0',
        'changefreq': 'weekly',
    },
    'competences.html': {
        'path': '/competences.html',
        'label': 'Compétences',
        'title': 'CFO, CFA, SSI, GTB & maintenance électrique | SERILEC',
        'description': 'Découvrez les compétences SERILEC en courants forts, courants faibles, SSI, VDI, GTB, HTA/BT, photovoltaïque, IRVE, études d’exécution et maintenance électrique.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'electricite-hotellerie-paris.html': {
        'path': '/electricite-hotellerie-paris.html',
        'label': 'Électricité hôtelière à Paris',
        'title': 'Électricité hôtelière à Paris | CFO, CFA, SSI | SERILEC',
        'description': 'SERILEC réalise les installations électriques CFO, CFA et SSI pour hôtels à Paris : rénovation, TGBT, VDI, sûreté, sécurité incendie, éclairage et maintenance.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'cfo-cfa-paris-ile-de-france.html': {
        'path': '/cfo-cfa-paris-ile-de-france.html',
        'label': 'CFO CFA Paris Île-de-France',
        'title': 'Entreprise CFO CFA à Paris & Île-de-France | SERILEC',
        'description': 'SERILEC réalise les installations électriques CFO et CFA pour hôtels, bureaux, commerces et bâtiments tertiaires à Paris et en Île-de-France : HTA/BT, TGBT, distribution, VDI, sûreté et SSI.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'electricite-bureaux-paris-ile-de-france.html': {
        'path': '/electricite-bureaux-paris-ile-de-france.html',
        'label': 'Électricité bureaux Paris Île-de-France',
        'title': 'Électricité bureaux Paris & Île-de-France | SERILEC',
        'description': 'SERILEC réalise les installations électriques CFO, CFA, SSI et VDI pour bureaux à Paris et en Île-de-France : sièges sociaux, plateaux tertiaires, restructurations et aménagements haut de gamme.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'maintenance-electrique-tertiaire-paris-ile-de-france.html': {
        'path': '/maintenance-electrique-tertiaire-paris-ile-de-france.html',
        'label': 'Maintenance électrique tertiaire Paris Île-de-France',
        'title': 'Maintenance électrique tertiaire Paris & Île-de-France | SERILEC',
        'description': 'SERILEC assure la maintenance électrique tertiaire à Paris et en Île-de-France : maintenance préventive et corrective, dépannage, contrôles, CFO, CFA, SSI et accompagnement des exploitants.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'ssi-securite-incendie-paris-ile-de-france.html': {
        'path': '/ssi-securite-incendie-paris-ile-de-france.html',
        'label': 'Sécurité incendie SSI Paris Île-de-France',
        'title': 'Installation SSI à Paris & Île-de-France | SERILEC',
        'description': 'SERILEC installe et rénove les systèmes de sécurité incendie (SSI) pour hôtels, bureaux et bâtiments tertiaires à Paris et en Île-de-France : études, travaux et essais.',
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'electricite-retail-paris-ile-de-france.html': {
        'path': '/electricite-retail-paris-ile-de-france.html',
        'label': "Électricité retail et commerces",
        'title': "Électricité retail, boutiques et flagships à Paris | SERILEC",
        'description': "SERILEC réalise les installations électriques CFO, CFA et SSI des boutiques, flagships et commerces à Paris et en Île-de-France : éclairage, distribution, sûreté et rénovation.",
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'electricite-restaurants-paris-ile-de-france.html': {
        'path': '/electricite-restaurants-paris-ile-de-france.html',
        'label': "Électricité restaurants",
        'title': "Électricité restaurants à Paris | CFO, CFA, SSI | SERILEC",
        'description': "SERILEC réalise l’électricité des restaurants à Paris et en Île-de-France : courants forts, faibles, SSI, éclairage, distribution des cuisines et sûreté.",
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'gtb-gtc-paris-ile-de-france.html': {
        'path': '/gtb-gtc-paris-ile-de-france.html',
        'label': "GTB et GTC",
        'title': "GTB GTC à Paris & Île-de-France | SERILEC",
        'description': "SERILEC intègre la gestion technique du bâtiment (GTB/GTC) dans les installations tertiaires : pilotage, supervision, coordination et mise en service à Paris et en Île-de-France.",
        'priority': '0.9',
        'changefreq': 'monthly',
    },
    'projets.html': {
        'path': '/projets.html',
        'label': 'Projets réalisés',
        'title': 'Réalisations électriques hôtels, bureaux & tertiaire | SERILEC',
        'description': 'Réalisations SERILEC en électricité CFO/CFA et SSI : hôtels, bureaux, tertiaire, restauration, santé, enseignement et bâtiments haut de gamme à Paris, en Île-de-France et en France.',
        'priority': '0.9',
        'changefreq': 'weekly',
    },
    'partenaires.html': {
        'path': '/partenaires.html',
        'label': 'Clients & Partenaires',
        'title': 'Clients, partenaires & témoignages | SERILEC',
        'description': 'Découvrez les clients et partenaires de SERILEC ainsi que des témoignages liés à nos opérations électriques dans l’hôtellerie, les bureaux et le tertiaire.',
        'priority': '0.7',
        'changefreq': 'monthly',
    },
    'actualites.html': {
        'path': '/actualites.html',
        'label': 'Actualités',
        'title': 'Actualités chantiers & expertise électrique | SERILEC',
        'description': 'Suivez les chantiers, livraisons, innovations, expertises techniques et temps forts de SERILEC dans l’électricité tertiaire, l’hôtellerie et les bureaux.',
        'priority': '0.7',
        'changefreq': 'weekly',
    },
    'mentions-legales.html': {
        'path': '/mentions-legales.html',
        'label': 'Mentions légales',
        'title': 'Mentions légales | SERILEC',
        'description': 'Mentions légales, éditeur, hébergement OVH, propriété intellectuelle et protection des données du site SERILEC.',
        'priority': '0.2',
        'changefreq': 'yearly',
    },
}

organization_id = f'{BASE}/#organization'
website_id = f'{BASE}/#website'
organization = {
    '@type': ['Organization', 'Electrician'],
    '@id': organization_id,
    'name': 'SERILEC',
    'legalName': 'SERILEC',
    'alternateName': ['SERILEC Cesson', 'SERILEC Électricité'],
    'url': f'{BASE}/',
    'logo': {
        '@type': 'ImageObject',
        'url': logo_url,
    },
    'image': hero_url,
    'description': 'Entreprise familiale d’électricité générale spécialisée dans les installations CFO, CFA, SSI, VDI, GTB et la maintenance pour les projets tertiaires, hôteliers et de bureaux.',
    'foundingDate': '1980',
    'email': site.get('email', 'contact@groupe-serilec.fr'),
    'telephone': '+33 1 60 63 87 54',
    'address': {
        '@type': 'PostalAddress',
        'streetAddress': '43 rue de la Fontaine',
        'postalCode': '77240',
        'addressLocality': 'Cesson',
        'addressRegion': 'Île-de-France',
        'addressCountry': 'FR',
    },
    'identifier': {
        '@type': 'PropertyValue',
        'propertyID': 'SIREN',
        'value': '318584554',
    },
    'areaServed': [
        {'@type': 'City', 'name': 'Paris'},
        {'@type': 'AdministrativeArea', 'name': 'Île-de-France'},
        {'@type': 'Country', 'name': 'France'},
    ],
    'knowsAbout': [
        'Courants forts (CFO)',
        'Courants faibles (CFA)',
        'Sécurité incendie (SSI)',
        'VDI',
        'Gestion technique du bâtiment (GTB)',
        'Installations HTA/BT',
        'Photovoltaïque',
        'IRVE',
        'Maintenance électrique',
        'Électricité tertiaire',
        'Électricité hôtelière',
        'Électricité retail et commerces',
        'Électricité des restaurants',
    ],
    'sameAs': [linkedin_url, 'https://annuaire-entreprises.data.gouv.fr/entreprise/318584554'],
}

def normalize_service(value: str) -> str:
    normalized = ''.join(ch for ch in str(value or '').lower() if ch.isalnum())
    aliases = {
        'cfo': 'cfo', 'courantsforts': 'cfo', 'courantfort': 'cfo',
        'cfa': 'cfa', 'courantsfaibles': 'cfa', 'courantfaible': 'cfa',
        'ssi': 'ssi', 'securiteincendie': 'ssi',
        'gtb': 'gtb', 'gestiontechniquedubatiment': 'gtb',
        'photovoltaique': 'photovoltaique', 'solaire': 'photovoltaique',
        'irve': 'irve', 'bornederecharge': 'irve', 'bornesderecharge': 'irve',
    }
    return aliases.get(normalized, normalized)

def render_project_card(project: dict) -> str:
    title = escape(str(project.get('title', '')).strip())
    category = escape(str(project.get('category', '')).strip())
    premium = 'true' if project.get('premium') is True else 'false'
    services = ' '.join(
        dict.fromkeys(
            normalize_service(item)
            for item in (project.get('services') or [])
            if normalize_service(item)
        )
    )
    image = escape(str(project.get('image') or 'assets/uploads/references/photo-a-ajouter.svg'))
    alt = escape(str(project.get('alt') or project.get('title') or 'Projet SERILEC'))
    category_label = escape(str(project.get('category_label', '')).strip())
    location = escape(str(project.get('location', '')).strip())
    description = escape(str(project.get('description', '')).strip())
    client = escape(str(project.get('client', '')).strip())
    year = escape(str(project.get('year', '')).strip())
    metadata = ''
    if client or year:
        parts = []
        if client:
            parts.append(f'<span><strong>MOA</strong> {client}</span>')
        if year:
            parts.append(f'<span><strong>Année</strong> {year}</span>')
        metadata = '<div class="project-meta">' + ''.join(parts) + '</div>'
    lead = f'{location} — ' if location else ''
    return (
        f'<article class="project-card reveal is-visible" data-category="{category}" '
        f'data-premium="{premium}" data-services="{escape(services)}">'
        f'<img src="{image}" alt="{alt}" loading="lazy">'
        f'<div class="project-overlay"><span class="project-tag">{category_label}</span>'
        f'<h3>{title}</h3><p>{lead}{description}</p>{metadata}</div></article>'
    )

def prerender_projects() -> None:
    try:
        projects = json.loads((ROOT / 'data/projects.json').read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return
    published = [item for item in projects if item.get('published', True) is not False]

    projects_page = ROOT / 'projets.html'
    if projects_page.exists():
        html = projects_page.read_text(encoding='utf-8')
        cards = ''.join(render_project_card(item) for item in published)
        html = re.sub(
            r'(<div class="project-grid" data-cms-projects>).*?(</div>)',
            lambda m: m.group(1) + cards + m.group(2),
            html,
            count=1,
            flags=re.DOTALL,
        )
        projects_page.write_text(html, encoding='utf-8')

    home_page = ROOT / 'index.html'
    if home_page.exists():
        html = home_page.read_text(encoding='utf-8')
        featured = [item for item in published if item.get('featured')][:3]
        cards = ''.join(render_project_card(item) for item in featured)
        html = re.sub(
            r'(<div class="project-grid" data-cms-featured-projects>).*?(</div>)',
            lambda m: m.group(1) + cards + m.group(2),
            html,
            count=1,
            flags=re.DOTALL,
        )
        home_page.write_text(html, encoding='utf-8')

website = {
    '@type': 'WebSite',
    '@id': website_id,
    'url': f'{BASE}/',
    'name': 'SERILEC',
    'alternateName': 'SERILEC — Électricité tertiaire',
    'inLanguage': 'fr-FR',
    'publisher': {'@id': organization_id},
}

for filename, cfg in pages.items():
    path = ROOT / filename
    if not path.exists():
        continue
    html = path.read_text(encoding='utf-8')

    html = re.sub(
        r'<title>.*?</title>',
        f'<title>{escape(cfg["title"])}</title>',
        html,
        count=1,
        flags=re.IGNORECASE | re.DOTALL,
    )
    description_tag = f'<meta name="description" content="{escape(cfg["description"])}">'
    if re.search(r'<meta\s+name=["\']description["\'][^>]*>', html, flags=re.IGNORECASE):
        html = re.sub(
            r'<meta\s+name=["\']description["\'][^>]*>',
            description_tag,
            html,
            count=1,
            flags=re.IGNORECASE,
        )
    else:
        html = html.replace('</head>', description_tag + '</head>', 1)

    canonical = f"{BASE}{cfg['path']}"
    indexable = cfg.get('index', True)
    robots = 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1' if indexable else 'noindex,follow'
    seo = (
        f'<meta name="robots" content="{robots}">'
        f'<meta name="author" content="SERILEC">'
        f'<meta name="application-name" content="SERILEC">'
        f'<link rel="canonical" href="{escape(canonical)}">'
        f'<link rel="alternate" hreflang="fr-FR" href="{escape(canonical)}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:locale" content="fr_FR">'
        f'<meta property="og:site_name" content="SERILEC">'
        f'<meta property="og:title" content="{escape(cfg["title"])}">'
        f'<meta property="og:description" content="{escape(cfg["description"])}">'
        f'<meta property="og:url" content="{escape(canonical)}">'
        f'<meta property="og:image" content="{escape(hero_url)}">'
        f'<meta property="og:image:alt" content="SERILEC — entreprise d’électricité tertiaire">'
        f'<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{escape(cfg["title"])}">'
        f'<meta name="twitter:description" content="{escape(cfg["description"])}">'
        f'<meta name="twitter:image" content="{escape(hero_url)}">'
    )

    graph = [organization, website]
    if filename != 'index.html':
        graph.append({
            '@type': 'BreadcrumbList',
            '@id': f'{canonical}#breadcrumb',
            'itemListElement': [
                {
                    '@type': 'ListItem',
                    'position': 1,
                    'name': 'Accueil',
                    'item': f'{BASE}/',
                },
                {
                    '@type': 'ListItem',
                    'position': 2,
                    'name': cfg['label'],
                    'item': canonical,
                },
            ],
        })

    if filename == 'projets.html':
        try:
            projects = json.loads((ROOT / 'data/projects.json').read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            projects = []
        published_projects = [item for item in projects if item.get('published', True) is not False]
        graph.append({
            '@type': 'CollectionPage',
            '@id': f'{canonical}#collection',
            'url': canonical,
            'name': cfg['title'],
            'description': cfg['description'],
            'isPartOf': {'@id': website_id},
            'about': {'@id': organization_id},
            'mainEntity': {
                '@type': 'ItemList',
                'numberOfItems': len(published_projects),
                'itemListElement': [
                    {
                        '@type': 'ListItem',
                        'position': index,
                        'name': str(item.get('title', '')).strip(),
                        'item': {
                            '@type': 'Thing',
                            'name': str(item.get('title', '')).strip(),
                            'description': str(item.get('description', '')).strip(),
                        },
                    }
                    for index, item in enumerate(published_projects, start=1)
                    if str(item.get('title', '')).strip()
                ],
            },
        })

    if filename in {'electricite-hotellerie-paris.html', 'electricite-bureaux-paris-ile-de-france.html', 'cfo-cfa-paris-ile-de-france.html', 'maintenance-electrique-tertiaire-paris-ile-de-france.html', 'ssi-securite-incendie-paris-ile-de-france.html', 'electricite-retail-paris-ile-de-france.html', 'electricite-restaurants-paris-ile-de-france.html', 'gtb-gtc-paris-ile-de-france.html'}:
        service_name = {
            'electricite-retail-paris-ile-de-france.html': "Installations électriques retail et commerces à Paris et en Île-de-France",
            'electricite-restaurants-paris-ile-de-france.html': "Installations électriques pour restaurants à Paris et en Île-de-France",
            'gtb-gtc-paris-ile-de-france.html': "Gestion technique du bâtiment GTB et GTC à Paris et en Île-de-France",
            'ssi-securite-incendie-paris-ile-de-france.html': 'Installation et rénovation de systèmes de sécurité incendie à Paris et en Île-de-France',
            'electricite-hotellerie-paris.html': 'Électricité hôtelière à Paris',
            'electricite-bureaux-paris-ile-de-france.html': 'Électricité des bureaux à Paris et en Île-de-France',
            'cfo-cfa-paris-ile-de-france.html': 'Installations électriques CFO CFA à Paris et en Île-de-France',
            'maintenance-electrique-tertiaire-paris-ile-de-france.html': 'Maintenance électrique tertiaire à Paris et en Île-de-France',
        }[filename]
        service_type = {
            'electricite-retail-paris-ile-de-france.html': "Installations électriques retail et commerces",
            'electricite-restaurants-paris-ile-de-france.html': "Installations électriques pour restaurants",
            'gtb-gtc-paris-ile-de-france.html': "Gestion technique du bâtiment GTB et GTC",
            'ssi-securite-incendie-paris-ile-de-france.html': 'Systèmes de sécurité incendie SSI',
            'electricite-hotellerie-paris.html': 'Électricité hôtelière',
            'electricite-bureaux-paris-ile-de-france.html': 'Installations électriques pour bureaux et immeubles tertiaires',
            'cfo-cfa-paris-ile-de-france.html': 'Courants forts CFO et courants faibles CFA',
            'maintenance-electrique-tertiaire-paris-ile-de-france.html': 'Maintenance électrique tertiaire',
        }[filename]
        service_area = {'@type': 'City', 'name': 'Paris'} if filename == 'electricite-hotellerie-paris.html' else {'@type': 'AdministrativeArea', 'name': 'Île-de-France'}
        graph.append({
            '@type': 'Service',
            '@id': f'{canonical}#service',
            'name': service_name,
            'serviceType': service_type,
            'url': canonical,
            'description': cfg['description'],
            'provider': {'@id': organization_id},
            'areaServed': service_area,
            'hasOfferCatalog': {
                '@type': 'OfferCatalog',
                'name': 'Prestations électriques SERILEC',
                'itemListElement': [
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Courants forts CFO'}},
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Courants faibles CFA'}},
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Sécurité incendie SSI'}},
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'Maintenance électrique'}},
                ],
            },
        })

    if filename == 'actualites.html':
        try:
            news = json.loads((ROOT / 'data/news.json').read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            news = []
        published_news = [item for item in news if item.get('published', True) is not False]
        graph.append({
            '@type': 'CollectionPage',
            '@id': f'{canonical}#collection',
            'url': canonical,
            'name': cfg['title'],
            'description': cfg['description'],
            'isPartOf': {'@id': website_id},
            'about': {'@id': organization_id},
            'mainEntity': {
                '@type': 'ItemList',
                'numberOfItems': len(published_news),
                'itemListElement': [
                    {
                        '@type': 'ListItem',
                        'position': index,
                        'name': str(item.get('title', '')).strip(),
                    }
                    for index, item in enumerate(published_news, start=1)
                    if str(item.get('title', '')).strip()
                ],
            },
        })

    seo += (
        '<script type="application/ld+json">'
        + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))
        + '</script>'
    )

    if filename == 'index.html' and hero_image and (ROOT / hero_image).exists():
        safe_hero = hero_image.replace("'", '%27')
        seo += (
            f'<link rel="preload" as="image" href="{escape(hero_image)}">'
            '<style id="cms-hero-initial">'
            '.hero{background-image:linear-gradient(90deg,rgba(0,20,43,.98) 0%,rgba(0,26,54,.9) 42%,rgba(0,26,54,.28) 76%),'
            f"url('{safe_hero}')!important;background-position:center!important;background-size:cover!important}}"
            '</style>'
        )
        html = html.replace('<link rel="stylesheet" href="assets/css/hero-cache-fix.css?v=20260824-hero-cache-fix-v1">', '')

    html = html.replace('</head>', seo + '</head>', 1)
    # Coordonnées visibles dans le HTML initial, même sans JavaScript.
    for attr, key in [('phone', 'phone'), ('address', 'address'), ('location', 'location_label'), ('footer-description', 'footer_description')]:
        value = escape(str(site.get(key) or ''))
        if value:
            html = re.sub(r'(<(?:span|strong|p)\b[^>]*\bdata-cms-' + attr + r'\b[^>]*>)\s*(</(?:span|strong|p)>)', lambda m: m.group(1) + value + m.group(2), html)
    path.write_text(html, encoding='utf-8')

prerender_projects()

error_page = ROOT / '404.html'
if error_page.exists():
    html = error_page.read_text(encoding='utf-8')
    if 'name="robots"' not in html:
        html = html.replace('</head>', '<meta name="robots" content="noindex,follow"></head>', 1)
    error_page.write_text(html, encoding='utf-8')

entries = []
for filename, cfg in pages.items():
    if cfg.get('index', True) is False:
        continue
    loc = f"{BASE}{cfg['path']}"
    entries.append(
        '  <url>\n'
        f'    <loc>{loc}</loc>\n'
        f'    <changefreq>{cfg["changefreq"]}</changefreq>\n'
        f'    <priority>{cfg["priority"]}</priority>\n'
        '  </url>'
    )
(ROOT / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + '\n'.join(entries)
    + '\n</urlset>\n',
    encoding='utf-8',
)
(ROOT / 'robots.txt').write_text(
    'User-agent: *\nAllow: /\n\nSitemap: https://www.groupe-serilec.fr/sitemap.xml\n',
    encoding='utf-8',
)

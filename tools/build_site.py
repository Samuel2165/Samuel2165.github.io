# Generates the three language versions of the site from one template.
import os, re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://samuel2165.github.io"
CANONICAL_NAME = "Samuel Gómez Hincapié"

LANGS = {
"en": dict(
  path="", p="", lang="en", og="en_US",
  title="Samuel Gómez Hincapié — Industrial Engineer & Data Scientist",
  desc="Industrial engineer and data analyst in Sophia Antipolis, France. Statistics, optimization, machine learning and data visualization. From Colombia.",
  og_title="Samuel Gómez Hincapié — Industrial Engineer & Data Scientist",
  og_desc="Industrial engineer and data analyst in Sophia Antipolis, France. Statistics, optimization, machine learning and visualization.",
  og_alt="Glass blocks refracting blue and amber light on black",
  job="Industrial Engineer and Data Scientist",
  knows=["Mathematical optimization", "Data analysis", "Data analytics", "Machine learning", "Statistics", "Data visualization"],
  skip="Skip to content",
  sig_label="Samuel Gómez Hincapié — back to top",
  nav_label="Sections",
  lang_label="Language",
  nav=["About", "Projects", "Contact"],
  eyebrow="Industrial Engineer & Data Scientist",
  lead="Statistics, research operations, machine learning, web technologies, data visualization and more.",
  foot=["Born in Colombia, currently in France", "EURECOM"],
  sec_profile="About",
  h2_profile="Turning messy information into decisions that help people.",
  facts=[("Based", "Sophia Antipolis, France"), ("Focus", "Optimization · Analysis · Visualization"), ("Languages", "Spanish (native) · English (C2) · French (B2+)")],
  p_lead="I'm an industrial engineer and data analyst from Colombia, based in Sophia Antipolis, France. I turn complex, often qualitative information into models, insights and decisions that help people.",
  p_1="I work at the intersection of <strong>mathematical optimization</strong>, <strong>data analysis</strong> and <strong>visualization</strong>: models structured cleanly, data made legible, and visuals that carry a story rather than just a chart. Right now that means a master's in Data Science at <a href=\"https://www.eurecom.fr/\">EURECOM</a> and a stochastic optimization model for distributing perishable food in Colombia. I hold a B.Sc. in Industrial Engineering from the <a href=\"https://utp.edu.co/\">Universidad Tecnológica de Pereira</a> (UTP) and collaborate with the university on academic projects in analytics and visualization.",
  p_2="I like tools built in the open — GNU/Linux, Git, Markdown, Python — and AI applied to narrow, practical problems, preferably local-first and privacy-friendly. If you have an interesting idea and think I could help, <a href=\"mailto:samuel.gomez-hincapie@eurecom.fr\">write to me</a>.",
  sec_now="Projects",
  h2_now="What I'm working on",
  now_intro="Updated December 2026.",
  now=[("EURECOM", "Master in Engineering — Data Science",
        "Graduate coursework and projects in Sophia Antipolis, France, after completing my degree in industrial engineering in Colombia."),
       ("Operations research", "Stochastic optimization for perishable food",
        "A distribution model for perishable food in Colombia that stays useful when demand and shelf life are uncertain — the project on my workbench I find most exciting."),
       ("UTP", "Collaborations with Universidad Tecnológica de Pereira",
        "Academic and applied projects on analytics, visualization and decision models."),
       ("Learning", "Applied AI for narrow, real problems",
        "Local-first and privacy-friendly tooling, open standards, and optimization under uncertainty — small, well-solved problems over general-purpose systems.")],
  sec_elsewhere="Contact",
  h2_elsewhere="The places I keep",
  elsewhere_intro="Current, canonical profiles — and the fastest way to reach me.",
  email_name="Email",
  footer_place="Updated <time datetime=\"2026-12-17\">December 2026</time>",
  copyright="Design and code of this site",
  colophon="Cover image by <a href=\"https://unsplash.com/@a_chosensoul\">A Chosen Soul</a> on <a href=\"https://unsplash.com/photos/ResvUgDlY74\">Unsplash</a>, used under the <a href=\"https://unsplash.com/license\">Unsplash License</a>. Type: <a href=\"https://fonts.google.com/noto\">Noto Sans and Noto Serif</a> (<a href=\"https://openfontlicense.org\">SIL Open Font License</a>). Icons: <a href=\"https://simpleicons.org\">Simple Icons</a> (<a href=\"https://creativecommons.org/publicdomain/zero/1.0/\">CC0 1.0 Universal</a>). No analytics, no cookies, no external requests.",
),
"es": dict(
  path="es/", p="../", lang="es", og="es_ES",
  title="Samuel Gómez Hincapié — Ingeniero Industrial y Científico de Datos",
  desc="Ingeniero industrial y analista de datos en Sophia Antipolis (Francia). Estadística, optimización, aprendizaje automático y visualización. De Colombia.",
  og_title="Samuel Gómez Hincapié — Ingeniero Industrial y Científico de Datos",
  og_desc="Ingeniero industrial y analista de datos en Sophia Antipolis (Francia). Estadística, optimización, aprendizaje automático y visualización.",
  og_alt="Bloques de vidrio refractando luz azul y ámbar sobre fondo negro",
  job="Ingeniero Industrial y Científico de Datos",
  knows=["Optimización matemática", "Análisis de datos", "Analítica de datos", "Aprendizaje automático", "Estadística", "Visualización de datos"],
  skip="Saltar al contenido",
  sig_label="Samuel Gómez Hincapié — volver arriba",
  nav_label="Secciones",
  lang_label="Idioma",
  nav=["Sobre mí", "Proyectos", "Contacto"],
  eyebrow="Industrial Engineer & Data Scientist",
  lead="Estadística, operaciones de investigación, aprendizaje automático, tecnologías web, visualización de datos y más.",
  foot=["Nacido en Colombia, residiendo en Francia", "EURECOM"],
  sec_profile="Sobre mí",
  h2_profile="Convertir información desordenada en decisiones que ayudan a las personas.",
  facts=[("Residencia", "Sophia Antipolis (Francia)"), ("Enfoque", "Optimización · Análisis · Visualización"), ("Idiomas", "Español (nativo) · Inglés (C2) · Francés (B2+)")],
  p_lead="Soy ingeniero industrial y analista de datos colombiano, y vivo en Sophia Antipolis (Francia). Convierto información compleja, a menudo cualitativa, en modelos, hallazgos y decisiones que ayudan a las personas.",
  p_1="Trabajo en la intersección de la <strong>optimización matemática</strong>, el <strong>análisis de datos</strong> y la <strong>visualización</strong>: modelos bien estructurados, datos legibles y gráficos que cuentan una historia y no son solo un diagrama. Ahora mismo eso significa un máster en Ciencia de Datos en <a href=\"https://www.eurecom.fr/\">EURECOM</a> y un modelo de optimización estocástica para distribuir alimentos perecederos en Colombia. Soy Ingeniero Industrial de la <a href=\"https://utp.edu.co/\">Universidad Tecnológica de Pereira</a> (UTP) y colaboro con la universidad en proyectos académicos de analítica y visualización.",
  p_2="Me gustan las herramientas construidas en abierto — GNU/Linux, Git, Markdown, Python — y la IA aplicada a problemas concretos y acotados, preferiblemente en local y respetuosa con la privacidad. Si tienes una idea interesante y crees que puedo ayudar, <a href=\"mailto:samuel.gomez-hincapie@eurecom.fr\">escríbeme</a>.",
  sec_now="Proyectos",
  h2_now="En qué estoy trabajando",
  now_intro="Actualizado en diciembre de 2026.",
  now=[("EURECOM", "Máster en Ingeniería — Ciencia de Datos",
        "Estudios de posgrado y proyectos en Sophia Antipolis (Francia), tras terminar mi grado en ingeniería industrial en Colombia."),
       ("Investigación operativa", "Optimización estocástica de alimentos perecederos",
        "Un modelo de distribución de alimentos perecederos en Colombia que sigue siendo útil cuando la demanda y la vida útil son inciertas: el proyecto entre manos que más me entusiasma."),
       ("UTP", "Colaboraciones con la Universidad Tecnológica de Pereira",
        "Proyectos académicos y aplicados de analítica, visualización y modelos de decisión."),
       ("Aprendizaje", "IA aplicada a problemas concretos y reales",
        "Herramientas locales y respetuosas con la privacidad, estándares abiertos y optimización bajo incertidumbre: problemas pequeños y bien resueltos antes que sistemas genéricos.")],
  sec_elsewhere="Contacto",
  h2_elsewhere="Los sitios donde estoy",
  elsewhere_intro="Perfiles actuales y canónicos, y la vía más rápida para llegar a mí.",
  email_name="Correo",
  footer_place="Actualizado en <time datetime=\"2026-12-17\">diciembre de 2026</time>",
  copyright="Diseño y código de este sitio",
  colophon="Imagen de portada de <a href=\"https://unsplash.com/@a_chosensoul\">A Chosen Soul</a> en <a href=\"https://unsplash.com/photos/ResvUgDlY74\">Unsplash</a>, usada bajo la <a href=\"https://unsplash.com/license\">Licencia de Unsplash</a>. Tipografía: <a href=\"https://fonts.google.com/noto\">Noto Sans y Noto Serif</a> (<a href=\"https://openfontlicense.org\">SIL Open Font License</a>). Iconos: <a href=\"https://simpleicons.org\">Simple Icons</a> (<a href=\"https://creativecommons.org/publicdomain/zero/1.0/\">CC0 1.0 Universal</a>). Sin analítica, sin cookies, sin peticiones externas.",
),
"fr": dict(
  path="fr/", p="../", lang="fr", og="fr_FR",
  title="Samuel Gómez Hincapié — Ingénieur industriel et data scientist",
  desc="Ingénieur industriel et analyste de données à Sophia Antipolis (France). Statistique, optimisation, apprentissage automatique et visualisation. De Colombie.",
  og_title="Samuel Gómez Hincapié — Ingénieur industriel et data scientist",
  og_desc="Ingénieur industriel et analyste de données à Sophia Antipolis (France). Statistique, optimisation, apprentissage automatique et visualisation.",
  og_alt="Blocs de verre réfractant une lumière bleue et ambrée sur fond noir",
  job="Ingénieur industriel et data scientist",
  knows=["Optimisation mathématique", "Analyse de données", "Analytique de données", "Apprentissage automatique", "Statistique", "Visualisation de données"],
  skip="Aller au contenu",
  sig_label="Samuel Gómez Hincapié — retour en haut",
  nav_label="Sections",
  lang_label="Langue",
  nav=["À propos", "Projets", "Contact"],
  eyebrow="Industrial Engineer & Data Scientist",
  lead="Statistique, opérations de recherche, apprentissage automatique, technologies web, visualisation de données et plus.",
  foot=["Né en Colombie, vivant actuellement en France", "EURECOM"],
  sec_profile="À propos",
  h2_profile="Transformer une information désordonnée en décisions qui aident les personnes.",
  facts=[("Résidence", "Sophia Antipolis (France)"), ("Axes", "Optimisation · Analyse · Visualisation"), ("Langues", "Espagnol (langue maternelle) · Anglais (C2) · Français (B2+)")],
  p_lead="Je suis ingénieur industriel et analyste de données colombien, installé à Sophia Antipolis (France). Je transforme une information complexe, souvent qualitative, en modèles, en éclairages et en décisions utiles aux personnes.",
  p_1="Je travaille à l'intersection de l'<strong>optimisation mathématique</strong>, de l'<strong>analyse de données</strong> et de la <strong>visualisation</strong> : des modèles proprement structurés, des données rendues lisibles et des graphiques qui racontent une histoire plutôt que de simples courbes. En ce moment, cela passe par un master en science des données à l'<a href=\"https://www.eurecom.fr/\">EURECOM</a> et par un modèle d'optimisation stochastique pour la distribution de denrées périssables en Colombie. Je suis ingénieur industriel diplômé de l'<a href=\"https://utp.edu.co/\">Universidad Tecnológica de Pereira</a> (UTP) et je collabore avec l'université sur des projets académiques d'analytique et de visualisation.",
  p_2="J'aime les outils construits en ouvert — GNU/Linux, Git, Markdown, Python — et l'IA appliquée à des problèmes précis et concrets, de préférence en local et respectueuse de la vie privée. Si vous avez une idée intéressante et pensez que je peux aider, <a href=\"mailto:samuel.gomez-hincapie@eurecom.fr\">écrivez-moi</a>.",
  sec_now="Projets",
  h2_now="Sur quoi je travaille",
  now_intro="Mis à jour en décembre 2026.",
  now=[("EURECOM", "Master en ingénierie — Science des données",
        "Enseignements de master et projets à Sophia Antipolis, en France, après mon diplôme d'ingénieur industriel en Colombie."),
       ("Recherche opérationnelle", "Optimisation stochastique pour denrées périssables",
        "Un modèle de distribution de denrées périssables en Colombie qui reste utile lorsque la demande et la durée de conservation sont incertaines — le projet sur mon établi qui m'intéresse le plus."),
       ("UTP", "Collaborations avec l'Universidad Tecnológica de Pereira",
        "Projets académiques et appliqués d'analytique, de visualisation et de modèles de décision."),
       ("Apprentissage", "IA appliquée à des problèmes précis et réels",
        "Outils locaux et respectueux de la vie privée, standards ouverts et optimisation sous incertitude : de petits problèmes bien résolus plutôt que des systèmes génériques.")],
  sec_elsewhere="Contact",
  h2_elsewhere="Là où l'on me trouve",
  elsewhere_intro="Profils actuels et canoniques — et le moyen le plus rapide de me joindre.",
  email_name="E-mail",
  footer_place="Mis à jour en <time datetime=\"2026-12-17\">décembre 2026</time>",
  copyright="Design et code de ce site",
  colophon="Image de couverture par <a href=\"https://unsplash.com/@a_chosensoul\">A Chosen Soul</a> sur <a href=\"https://unsplash.com/photos/ResvUgDlY74\">Unsplash</a>, utilisée sous la <a href=\"https://unsplash.com/license\">licence Unsplash</a>. Typographie : <a href=\"https://fonts.google.com/noto\">Noto Sans et Noto Serif</a> (<a href=\"https://openfontlicense.org\">SIL Open Font License</a>). Icônes : <a href=\"https://simpleicons.org\">Simple Icons</a> (<a href=\"https://creativecommons.org/publicdomain/zero/1.0/\">CC0 1.0 Universal</a>). Sans mesure d'audience, sans cookies, sans requêtes externes.",
),
}

# Regional name forms: given name + family name (family set slightly bolder in CSS).
NAMES = {
  "en": ("Samuel", "Gomez Hincapie"),
  "es": ("Samuel", "Gómez Hincapié"),
  "fr": ("Samuel", "GÓMEZ HINCAPIÉ"),
}
for _code, _d in LANGS.items():
    _g, _f = NAMES[_code]
    _d["name_given"], _d["name_family"] = _g, _f
    _d["full_name"] = f"{_g} {_f}"
    for _k in ("title", "og_title", "sig_label"):
        _d[_k] = _d[_k].replace("Samuel Gómez Hincapié", _d["full_name"])

LINKS = [
  ("orcid",    "ORCID",    "https://orcid.org/0009-0000-1999-7929", "0009-0000-1999-7929", True),
  ("linkedin", "LinkedIn", "https://www.linkedin.com/in/samuel-gomez-hincapie", "in/samuel-gomez-hincapie", True),
  ("bluesky",  "Bluesky",  "https://bsky.app/profile/samuel2165.bsky.social", "@samuel2165.bsky.social", True),
  ("github",   "GitHub",   "https://github.com/Samuel2165", "Samuel2165", True),
  ("mail",     None,       "mailto:samuel.gomez-hincapie@eurecom.fr", "samuel.gomez-hincapie@eurecom.fr", False),
]

def page(code):
    d = LANGS[code]; p = d["p"]; year = __import__("datetime").date.today().year
    url = f"{BASE}/{d['path']}"
    alts = "".join(f'\n  <link rel="alternate" hreflang="{c}" href="{BASE}/{LANGS[c]["path"]}">' for c in ("en","es","fr"))
    og_alts = "".join(f'\n  <meta property="og:locale:alternate" content="{LANGS[c]["og"]}">' for c in ("en","es","fr") if c != code)
    lang_items = "".join(
        f'<li><a href="/{LANGS[c]["path"]}" hreflang="{c}" lang="{c}"{" aria-current=\"page\"" if c==code else ""}>{c.upper()}</a></li>'
        for c in ("en","es","fr"))
    nav_items = "".join(f'\n            <a href="#{["about","projects","contact"][i]}">{t}</a>' for i,t in enumerate(d["nav"]))
    facts = "".join(f'\n              <dt>{k}</dt>\n              <dd>{v}</dd>' for k,v in d["facts"])
    now = "".join(f'''
            <li>
              <p class="now__tag">{tag}</p>
              <div>
                <h3>{h3}</h3>
                <p>{body}</p>
              </div>
            </li>''' for tag,h3,body in d["now"])
    links = ""
    for icon, name, href, handle, is_me in LINKS:
        nm = name if name else d["email_name"]
        rel = ' rel="me"' if is_me else ""
        arrow = '\n                <span class="link__arrow" aria-hidden="true">↗</span>' if is_me else ""
        links += f'''
            <li>
              <a class="link" href="{href}"{rel}>
                <span class="link__glyph link__glyph--{icon}" aria-hidden="true"></span>
                <span class="link__name">{nm}</span>
                <span class="link__handle">{handle}</span>{arrow}
              </a>
            </li>'''
    ld = {
      "@context": "https://schema.org", "@type": "Person",
      "@id": BASE + "/#person",
      "name": CANONICAL_NAME,
      "alternateName": ["Samuel Gomez Hincapie", "Samuel GÓMEZ HINCAPIÉ", "Samuel Ingeniero UTP"],
      "url": BASE + "/",
      "image": {"@type": "ImageObject", "url": BASE + "/assets/img/favicon-512.png", "width": 512, "height": 512},
      "description": d["desc"],
      "email": "samuel.gomez-hincapie@eurecom.fr",
      "jobTitle": d["job"],
      "nationality": {"@type": "Country", "name": "Colombia"},
      "address": {"@type": "PostalAddress", "addressLocality": "Sophia Antipolis", "addressCountry": "FR"},
      "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universidad Tecnológica de Pereira", "alternateName": "UTP", "url": "https://utp.edu.co/"},
      "affiliation": {"@type": "CollegeOrUniversity", "name": "EURECOM", "url": "https://www.eurecom.fr/"},
      "knowsAbout": d["knows"],
      "sameAs": ["https://orcid.org/0009-0000-1999-7929","https://www.linkedin.com/in/samuel-gomez-hincapie","https://bsky.app/profile/samuel2165.bsky.social","https://github.com/Samuel2165"],
    }
    import json
    ld_txt = "\n".join("  " + l for l in json.dumps(ld, ensure_ascii=False, indent=2).splitlines())
    html = f'''<!DOCTYPE html>
<html lang="{d["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <title>{d["title"]}</title>
  <meta name="description" content="{d["desc"]}">
  <meta name="author" content="{d["full_name"]}">
  <link rel="canonical" href="{url}">{alts}
  <link rel="alternate" hreflang="x-default" href="{BASE}/">

  <meta property="og:type" content="profile">
  <meta property="og:site_name" content="Samuel Gómez Hincapié">
  <meta property="og:title" content="{d["og_title"]}">
  <meta property="og:description" content="{d["og_desc"]}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/assets/img/blocks-hero.webp">
  <meta property="og:image:type" content="image/webp">
  <meta property="og:image:width" content="1800">
  <meta property="og:image:height" content="1200">
  <meta property="og:image:alt" content="{d["og_alt"]}">
  <meta property="og:locale" content="{d["og"]}">{og_alts}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{d["og_title"]}">
  <meta name="twitter:description" content="{d["og_desc"]}">
  <meta name="twitter:image" content="{BASE}/assets/img/blocks-hero.webp">

  <meta name="theme-color" content="#06080D">
  <meta name="apple-mobile-web-app-title" content="Samuel Gómez">
  <link rel="icon" href="{p}assets/img/favicon-16.png" type="image/png" sizes="16x16">
  <link rel="icon" href="{p}assets/img/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml" sizes="any">
  <link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png" sizes="180x180">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="{p}assets/fonts/notosans-var-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{p}assets/fonts/notoserif-italic-var-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{p}assets/css/style.css">

  <script type="application/ld+json">
{ld_txt}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">{d["skip"]}</a>

  <header class="hero" id="top">
    <div class="hero__media" aria-hidden="true">
      <picture>
        <source media="(max-width: 640px)" srcset="{p}assets/img/blocks-portrait.webp">
        <img src="{p}assets/img/blocks-hero.webp" alt="" width="1800" height="1200" decoding="async">
      </picture>
    </div>

    <div class="hero__inner">
      <div class="hero__bar">
        <a class="brand" href="#top" aria-label="{d["sig_label"]}"><img class="brand__mark" src="{p}assets/img/favicon.svg" alt="" width="32" height="32"></a>
        <div class="hero__tools">
          <nav class="hero__nav" aria-label="{d["nav_label"]}">{nav_items}
          </nav>
          <ul class="lang" aria-label="{d["lang_label"]}">{lang_items}</ul>
        </div>
      </div>

      <div class="hero__base">
        <div class="hero__text">
          <h1><span class="name__given">{d["name_given"]}</span> <span class="name__family">{d["name_family"]}</span></h1>
          <p class="hero__role">{d["eyebrow"]}</p>
          <p class="hero__lead">{d["lead"]}</p>
        </div>

        <div class="hero__foot">
{chr(10).join(f'          <span>{x}</span>' for x in d["foot"])}
        </div>
      </div>
    </div>
  </header>

  <main id="main">
    <section class="section" id="about" aria-labelledby="about-title">
      <div class="wrap">
        <p class="eyebrow">{d["sec_profile"]}</p>
        <div class="section__grid">
          <div>
            <h2 id="about-title">{d["h2_profile"]}</h2>
            <dl class="facts">{facts}
            </dl>
          </div>

          <div class="prose">
            <p class="lead">{d["p_lead"]}</p>
            <p>{d["p_1"]}</p>
            <p>{d["p_2"]}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="projects" aria-labelledby="projects-title">
      <div class="wrap">
        <p class="eyebrow">{d["sec_now"]}</p>
        <div class="section__grid">
          <div>
            <h2 id="projects-title">{d["h2_now"]}</h2>
            <p class="contact__intro">{d["now_intro"]}</p>
          </div>

          <ol class="now">{now}
          </ol>
        </div>
      </div>
    </section>

    <section class="section" id="contact" aria-labelledby="contact-title">
      <div class="wrap">
        <p class="eyebrow">{d["sec_elsewhere"]}</p>
        <div class="section__grid">
          <div>
            <h2 id="contact-title">{d["h2_elsewhere"]}</h2>
            <p class="contact__intro">{d["elsewhere_intro"]}</p>
          </div>

          <ul class="links">{links}
          </ul>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer__id">
        <p class="footer__name"><img class="footer__mark" src="{p}assets/img/favicon.svg" alt="" width="26" height="26"><span>{d["full_name"]}</span></p>
        <p class="footer__place">{d["footer_place"]}</p>
      </div>

      <p class="colophon">
        {d["colophon"]}
      </p>
      <p class="copyright">© <time id="copyright-year" datetime="{year}">{year}</time> {d["full_name"]}. {d["copyright"]}.</p>
    </div>
  </footer>
<script>document.getElementById("copyright-year").textContent=new Date().getFullYear();</script>
</body>
</html>
'''
    if code == "fr":
        html = re.sub(r" (?=[;:?!»])", "\u00a0", html)
    out = os.path.join(REPO, d["path"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    old = open(out, encoding="utf-8").read() if os.path.exists(out) else ""
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    return out, len(html), old != html

def write_sitemap(changed):
    """lastmod is the day a page's HTML actually changed, never today by default."""
    import datetime
    sm = os.path.join(REPO, "sitemap.xml")
    prev = dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>",
                           open(sm, encoding="utf-8").read())) if os.path.exists(sm) else {}
    today = datetime.date.today().isoformat()
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{BASE}/{LANGS[c]["path"]}"/>'
                   for c in ("en", "es", "fr"))
    urls = ""
    for c in ("en", "es", "fr"):
        u = f'{BASE}/{LANGS[c]["path"]}'
        lm = today if changed[c] else prev.get(u, today)
        urls += (f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{lm}</lastmod>{alts}\n"
                 f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>\n  </url>\n')
    with open(sm, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
                '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")

changed = {}
for c in ("en","es","fr"):
    out, n, ch = page(c)
    changed[c] = ch
    print(out, n, "changed" if ch else "unchanged")
write_sitemap(changed)

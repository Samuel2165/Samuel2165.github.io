# Samuel2165.github.io

Source code of my personal website: **https://samuel2165.github.io/**.

A static, multilingual, dependency-free site. English is served at `/`, Spanish at `/es/` and French at `/fr/`.

My profile README lives in a separate repository, [`Samuel2165/Samuel2165`](https://github.com/Samuel2165/Samuel2165). This repository contains only the website.

## Repository structure

```text
.
├── index.html              # English page (served at /)
├── es/index.html           # Spanish page (served at /es/)
├── fr/index.html           # French page (served at /fr/)
├── assets/
│   ├── css/style.css       # Design tokens, layout, light/dark scheme
│   ├── fonts/              # Self-hosted Noto fonts and their OFL licences
│   └── img/
│       ├── blocks-hero.webp
│       ├── blocks-portrait.webp
│       ├── favicon.svg            # Origami butterfly master (all sizes)
│       ├── favicon-16.png
│       ├── favicon-32.png
│       ├── favicon-48.png
│       ├── favicon-192.png        # Web app / manifest icon
│       ├── favicon-512.png        # Manifest and JSON-LD image
│       ├── favicon-512-maskable.png
│       ├── favicon-1024.png       # 1024x1024 poster master (not linked)
│       ├── apple-touch-icon.png   # 180x180, opaque navy background
│       └── icons/                 # Local SVG icons from Simple Icons (CC0)
├── favicon.ico                    # 16–256 from the origami master
├── site.webmanifest               # Home-screen / web app icon declarations
├── tools/build_site.py            # Generates the three HTML pages from one template
├── tools/make_icons.py            # Regenerates every PNG/ICO from the SVG master
├── _config.yml             # Keeps repository-only files out of the published site
├── LICENSE                 # CC BY-NC-ND 4.0
├── README.md
├── robots.txt
└── sitemap.xml
```

## Languages

| Language | URL | File |
|---|---|---|
| English (`en`) | `/` | `index.html` |
| Spanish (`es`) | `/es/` | `es/index.html` |
| French (`fr`) | `/fr/` | `fr/index.html` |

All three pages come from `tools/build_site.py`. Edit the content in its `LANGS` dictionary (`en`, `es`, `fr`) and run the generator; do not edit the HTML files by hand, because they are overwritten. The generator keeps the shared template, header, language selector and footer in sync across the three languages.

## Key elements

- **Identity**: Samuel Gómez Hincapié — *Industrial Engineer & Data Scientist*. Sections: About, Projects and Contact.
- **Typography**: self-hosted Noto Sans for body text and Noto Serif italic for headings only. Do not load fonts from a third party.
- **Palette and layout**: design tokens live at the top of `assets/css/style.css` — navy accent `#14213d`, night surfaces `#06080d`, 1120px container, 68ch measure, a 1.25 type scale and an 8px spacing rhythm. Dark mode follows `prefers-color-scheme`.
- **Mark**: the red butterfly is `assets/img/favicon.svg`; it also appears in the header and footer and is part of the personal identity.
- **Favicons and home-screen icons**: `assets/img/favicon.svg` is the single detailed origami master. It is the header/footer mark, the SVG favicon and the source of every PNG, Apple touch icon, maskable icon and `/favicon.ico` page (16, 24, 32, 48, 64, 128 and 256 px; 256 is the ICO maximum and lets feed readers such as NetNewsWire take a high-resolution frame); the generator exports each size directly from the vector, so the origami folds are always preserved. Raster exports scale the artwork to 88 % and center it so the wing tips stay inside the circular Google/Gravatar profile frame; the maskable icon uses 72.5 % within Android's 80 % safe circle. The SVG master itself is unchanged. Raster exports use `#EE2B3B` rather than the master's `#FF3C4A`: Safari adds a light contrast plate behind transparent favicons whose red sits above its brightness threshold, and this slightly deeper red clears its check in light and dark tab bars while looking identical at favicon sizes. Only the 16px and 32px PNGs are declared as `<link rel="icon">` (Safari's tab chooser prefers the largest declared icon, so declaring 48px made it use that frame instead of the 32px one the tab needs); `/favicon.ico` remains at the root as the automatic fallback and `favicon-48.png` stays for consumers that ask for it explicitly. Run `python3 tools/make_icons.py` (requires Inkscape) after any change to the SVG. `site.webmanifest` declares the 192, 512 and maskable 512 icons for Android and installable web apps; iOS uses `apple-touch-icon.png` (180×180, opaque navy). `favicon-1024.png` is a 1024×1024 opaque navy poster master (the iPhone App Store icon size) exported from the same vector for the rare case that demands a very large PNG; it is intentionally not linked from any page or the manifest. RSS readers and link-preview services such as Bluesky's `cardyb` rely on ICO/PNG, so regenerate the set whenever the master changes.
- **Search and social metadata**: every page carries a localized `<title>`, description, canonical URL and `hreflang` links; a `Person` JSON-LD block with the canonical name, alternate names (including “Samuel Ingeniero UTP”), `alumniOf` UTP, `affiliation` EURECOM, `knowsAbout` and `sameAs`; and Open Graph / Twitter Card tags that use `blocks-hero.webp` as the preview image. All of it is generated by `tools/build_site.py`.
- **Icons**: local SVGs in `assets/img/icons/` (Bluesky, GitHub, LinkedIn, email, ORCID), credited to Simple Icons in the colophon. To change a link or add an icon, update the link list in `tools/build_site.py` and add the matching SVG to `assets/img/icons/`.
- **Privacy**: no analytics, cookies or external requests. A single inline script updates the copyright year.
- **Crawlers**: `robots.txt` allows people, search engines and AI answer engines (OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User, Claude-Web, DuckAssistBot — they cite the site to someone asking) and blocks AI-training scrapers and commercial SEO crawlers. `sitemap.xml` is written by `tools/build_site.py`: each `<lastmod>` is the day that page's HTML actually changed, so unchanged pages keep their old date.
- **Publication**: GitHub Pages deploys from the `main` branch root. `_config.yml` excludes `README.md`, `LICENSE` and `tools/` from the published site so they remain repository files only.

## Working on the site

Requirements: Python 3 (standard library only) and Git. The HTML build has nothing to install. Regenerating the icon set additionally needs Inkscape.

```bash
git clone https://github.com/Samuel2165/Samuel2165.github.io.git
cd Samuel2165.github.io
python3 tools/build_site.py
python3 -m http.server 8123 --bind 127.0.0.1
```

Open <http://127.0.0.1:8123/> and check the three language versions.

1. Edit the content in `tools/build_site.py` (or the styles in `assets/css/style.css`).
2. Run `python3 tools/build_site.py` to regenerate the three pages.
3. If the butterfly changes, edit `assets/img/favicon.svg`, then run `python3 tools/make_icons.py` to regenerate every PNG and `favicon.ico`.
4. Review `git diff`; update `assets/` if needed (`sitemap.xml` is regenerated by step 2).
5. Commit and push to `main`. GitHub Pages builds automatically.
6. Once the deploy is live, `python3 tools/indexnow.py` notifies Bing, DuckDuckGo and Yandex of the changed URLs (the key is the 32-hex `.txt` file at the repository root; IndexNow rejects submissions made before the key is published).

To check the latest deployment:

```bash
gh api repos/Samuel2165/Samuel2165.github.io/pages/builds/latest --jq '.status'
```

## License

© 2026 Samuel Gómez Hincapié. All original works in this repository — the website text, design, stylesheets, code, the red butterfly favicon and personal mark (`assets/img/favicon.svg`), its raster derivatives (`favicon.ico`, `favicon-*.png`, `apple-touch-icon.png`), the web app manifest (`site.webmanifest`), and all other original graphics — are licensed under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International** license (`CC-BY-NC-ND-4.0`). The complete legal text is in [`LICENSE`](LICENSE).

The butterfly is the personal mark of Samuel Gómez Hincapié. This license grants copyright permissions only; it does not grant trademark rights or permission to imply endorsement.

Third-party assets keep their own licenses: Noto fonts under the [SIL Open Font License 1.1](https://openfontlicense.org) (see `assets/fonts/OFL.txt`), the cover photograph by A Chosen Soul on Unsplash under the [Unsplash License](https://unsplash.com/license), and the icons from Simple Icons under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).

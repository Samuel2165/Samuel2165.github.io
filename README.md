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
│       ├── favicon.svg     # Red butterfly mark (also used in header/footer)
│       └── icons/          # Local SVG icons from Simple Icons (CC0)
├── tools/build_site.py     # Generates the three HTML pages from one template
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
- **Icons**: local SVGs in `assets/img/icons/` (Bluesky, GitHub, LinkedIn, email, ORCID), credited to Simple Icons in the colophon. To change a link or add an icon, update the link list in `tools/build_site.py` and add the matching SVG to `assets/img/icons/`.
- **Privacy**: no analytics, cookies or external requests. A single inline script updates the copyright year.
- **Crawlers**: `robots.txt` allows people and blocks AI crawlers. `sitemap.xml` lists the three language versions; update its `lastmod` date when content changes.
- **Publication**: GitHub Pages deploys from the `main` branch root. `_config.yml` excludes `README.md`, `LICENSE` and `tools/` from the published site so they remain repository files only.

## Working on the site

Requirements: Python 3 (standard library only) and Git. There is nothing to install.

```bash
git clone https://github.com/Samuel2165/Samuel2165.github.io.git
cd Samuel2165.github.io
python3 tools/build_site.py
python3 -m http.server 8123 --bind 127.0.0.1
```

Open <http://127.0.0.1:8123/> and check the three language versions.

1. Edit the content in `tools/build_site.py` (or the styles in `assets/css/style.css`).
2. Run `python3 tools/build_site.py` to regenerate the three pages.
3. Review `git diff`; update `assets/` and `sitemap.xml` if needed.
4. Commit and push to `main`. GitHub Pages builds automatically.

To check the latest deployment:

```bash
gh api repos/Samuel2165/Samuel2165.github.io/pages/builds/latest --jq '.status'
```

## License

© 2026 Samuel Gómez Hincapié. All original works in this repository — the website text, design, stylesheets, code, the red butterfly favicon and personal mark (`assets/img/favicon.svg`), and all other original graphics — are licensed under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International** license (`CC-BY-NC-ND-4.0`). The complete legal text is in [`LICENSE`](LICENSE).

The butterfly is the personal mark of Samuel Gómez Hincapié. This license grants copyright permissions only; it does not grant trademark rights or permission to imply endorsement.

Third-party assets keep their own licenses: Noto fonts under the SIL Open Font License 1.1 (see `assets/fonts/`), the cover photograph by A Chosen Soul on Unsplash under the Unsplash License, and the icons from Simple Icons under CC0 1.0 Universal.

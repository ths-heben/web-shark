# web-shark – das neue 304shark.info

Vorschau der neuen Website für 304shark.info (SHARK und TWIN SHARK, Shark-Treffen).

- `preview/` – fertige statische Vorschau (Designrichtung A "Horizont"), wird per GitHub Actions auf GitHub Pages veröffentlicht
- `preview-src/` – Quellen der Vorschau; `python3 build.py` baut nach `dist/` (Bilder liegen in `preview/assets/img`)
- `.github/workflows/pages.yml` – Deploy auf GitHub Pages

Nächster Schritt: Umbau auf Statamic Core mit statischem Export (statamic/ssg) für GitHub Pages.
Die Vorschau ist für Suchmaschinen gesperrt (`noindex`, `robots.txt`).

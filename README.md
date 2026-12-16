# web-shark – the new 304shark.info

Statamic Core (flat-file) site for 304shark.info: the SHARK glider family, TWIN SHARK and the Shark-Treffen.
Design direction A "Horizont". All site content is German.

## How it runs

- **Preview (now):** GitHub Actions installs Statamic, exports static HTML with `statamic/ssg` and publishes it to GitHub Pages at https://ths-heben.github.io/web-shark/ (workflow: `.github/workflows/pages.yml`). The contact form is not active in the static preview.
- **Later:** the same project runs as a full Statamic site on the shared PHP hosting of 304shark.info, with the control panel for editing.

## Work locally

```bash
composer install
cp .env.example .env && php artisan key:generate
php artisan serve          # site at http://localhost:8000, control panel at /cp (php please make:user first)
APP_URL=https://ths-heben.github.io/web-shark ./build.sh   # static export into storage/app/static/web-shark
```

## Where things are

- `content/collections/` – pages (`pages`), SHARK models (`modelle`), Treffen (`treffen`), stories (`geschichten`)
- `content/globals/default/einstellungen.yaml` – next Treffen, footer text
- `resources/fieldsets/abschnitte.yaml` – the page sections editors can combine
- `resources/views/` – Antlers templates; `resources/views/sets/` has one partial per section type
- `public/site/` – CSS, JS and self-hosted fonts; `public/assets/bilder/` – photos
- `tools/content_seed.py` – one-off script that wrote the initial content (do not re-run once content is edited)

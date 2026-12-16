# web-shark (304shark.info)

Private side project. New German-language site for 304shark.info, replacing a WordPress site. Gustav Remschnig approves content and design; Thomas builds it with Claude.

- Stack: Statamic Core (free edition: one super admin, one form), flat-file, Antlers templates. No Tailwind/Vite in use: plain CSS in `public/site/site.css`.
- Preview hosting: GitHub Pages via `.github/workflows/pages.yml` + `build.sh` (statamic/ssg). The site lives under the sub-path `/web-shark`, taken from APP_URL. Never hard-code `/web-shark` in templates: use `{{ link to="/..." }}`, entry `url`s, and the `verweise` modifier (`asset:` and `site:/` prefixes) in Markdown.
- All site text in German (du-Form), no invented facts or figures: specs and dates come from the old site or from Gustav.
- Photos are from the old site; credit photographers where known. Search engines are blocked (noindex + robots.txt) while this is a preview.
- YouTube only via the click-to-load pattern (`sets/_video`), fonts self-hosted.
- Before pushing: run `./build.sh` and check that all 25+ pages generate and no links break.

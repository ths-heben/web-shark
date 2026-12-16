#!/usr/bin/env bash
# Builds the static site for GitHub Pages into storage/app/static/<base path>.
# The base path comes from APP_URL (e.g. https://ths-heben.github.io/web-shark -> web-shark).
set -euo pipefail
cd "$(dirname "$0")"
APP_URL_VALUE=${APP_URL:-$(grep -E '^APP_URL=' .env | cut -d= -f2- | tr -d '"')}
BASE=$(php -r 'echo trim(parse_url($argv[1], PHP_URL_PATH) ?? "", "/");' "$APP_URL_VALUE")
OUT=storage/app/static
rm -rf "$OUT"
php please stache:clear >/dev/null
php please ssg:generate
# Glide images are written to $OUT/img but linked under the base path.
if [ -n "$BASE" ] && [ -d "$OUT/img" ]; then
  mv "$OUT/img" "$OUT/$BASE/img"
fi
DEPLOY="$OUT${BASE:+/$BASE}"
printf 'User-agent: *\nDisallow: /\n' > "$DEPLOY/robots.txt"
touch "$DEPLOY/.nojekyll"
echo "Deploy folder: $DEPLOY"

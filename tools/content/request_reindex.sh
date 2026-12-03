#!/usr/bin/env bash
# Tell search engines that pages changed.
#
#   tools/content/request_reindex.sh urls.txt
#
# 1. Bing, Yandex, Seznam, Naver: submitted now through IndexNow, using the
#    site's public key (served at /indexnow-key.txt; the key only proves site
#    ownership and is not secret). Expect "HTTP 200" or "HTTP 202".
# 2. Google: if a service-account key is configured (GOOGLE_SERVICE_ACCOUNT_JSON
#    or GOOGLE_APPLICATION_CREDENTIALS; see google_index.mjs), this sends an
#    Indexing API notification per URL, resubmits sitemap.xml and prints each
#    URL's index status. Without a key it prints the Search Console checklist.
#    The sitemap lastmod already moves because loading a profile bumps updated_at.
set -euo pipefail
LIST="${1:?usage: request_reindex.sh urls.txt}"
SITE="${SITE_URL:-https://www.nigeriandirectory.com.ng}"
cd "$(dirname "$0")/../../frontend"
mapfile -t URLS < <(grep -v '^\s*#' "$LIST" | sed '/^\s*$/d')
KEY="$(curl -fsS "$SITE/indexnow-key.txt")"
INDEXNOW_KEY="$KEY" node scripts/indexnow-submit.mjs "${URLS[@]}"
if [[ -n "${GOOGLE_SERVICE_ACCOUNT_JSON:-}" || -n "${GOOGLE_APPLICATION_CREDENTIALS:-}" ]]; then
  echo
  echo "Google:"
  node ../tools/content/google_index.mjs all "${URLS[@]}" || echo "(some Google calls failed; see above)"
else
  cat <<MSG

Google Search Console (no service-account key configured, so by hand):
  1. Sitemaps: resubmit $SITE/sitemap.xml
  2. URL inspection: paste each URL below, press "Request indexing"
     (Google allows only a limited number of requests per day; do the most
      important pages first and the rest on later days)
MSG
  printf '     %s\n' "${URLS[@]}"
fi

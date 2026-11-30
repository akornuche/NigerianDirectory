#!/usr/bin/env bash
# Tell search engines that pages changed.
#
#   tools/content/request_reindex.sh urls.txt
#
# 1. Bing, Yandex, Seznam, Naver: submitted now through IndexNow, using the
#    site's public key (served at /indexnow-key.txt; the key only proves site
#    ownership and is not secret). Expect "HTTP 200" or "HTTP 202".
# 2. Google: there is no API to request indexing of ordinary pages (Google's
#    Indexing API is only for job postings and livestreams), so this prints
#    the checklist for a person to do in Search Console. The sitemap lastmod
#    already moves because loading a profile bumps updated_at.
set -euo pipefail
LIST="${1:?usage: request_reindex.sh urls.txt}"
SITE="${SITE_URL:-https://www.nigeriandirectory.com.ng}"
cd "$(dirname "$0")/../../frontend"
mapfile -t URLS < <(grep -v '^\s*#' "$LIST" | sed '/^\s*$/d')
KEY="$(curl -fsS "$SITE/indexnow-key.txt")"
INDEXNOW_KEY="$KEY" node scripts/indexnow-submit.mjs "${URLS[@]}"
cat <<MSG

Google Search Console (by hand, signed in as a site owner):
  1. Sitemaps: resubmit $SITE/sitemap.xml
  2. URL inspection: paste each URL below, press "Request indexing"
     (Google allows only a limited number of requests per day; do the most
      important pages first and the rest on later days)
MSG
printf '     %s\n' "${URLS[@]}"

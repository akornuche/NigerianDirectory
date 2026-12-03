# Content tools

Tools for the method in [`documents/CONTENT_PLAYBOOK.md`](../../documents/CONTENT_PLAYBOOK.md). Read the playbook first.

| Script | Use |
|---|---|
| `wiki_fetch.py --out DIR "Title" …` | Fetch Wikipedia articles as text (cached, polite, handles 429) |
| `page_fetch.py --out DIR key url …` | Fetch official notices and news pages (and PDFs) as text |
| `excerpt.py FILE "<heading regex>" [max]` | Print a fetched article's paragraphs, tagged by section |
| `validate_profile.py FILE…` | Check profile files against the rules (CI job `content-check`) |
| `load_profiles.mjs [--dry-run] FILE…` | Load profiles into `schools.profile` in one checked transaction |
| `measure_pages.py URL… \| --file F [--base URL]` | Live word count, FAQPage and noindex check |
| `request_reindex.sh urls.txt` | Submit URLs to IndexNow, then Google (API if a key is set, else a checklist) |
| `google_index.mjs check\|sitemap\|inspect\|notify\|all` | Google Search Console and Indexing API (needs `GOOGLE_SERVICE_ACCOUNT_JSON`) |

Research downloads are untrusted: run Python with `-I` and keep `--out` outside the repository.

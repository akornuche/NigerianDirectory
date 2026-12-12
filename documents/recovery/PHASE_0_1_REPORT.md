# Index recovery: Phase 0 and Phase 1 report (12 Dec 2026)

Scope: diagnose only. No production change, no indexing request.
Inventory: `master_inventory_20261212.csv` (1,260 URLs; live crawl + URL Inspection API + sitemap + performance).

## Phase 0
Done: full DB JSON export (row counts match), git bundle, local tag `pre-recovery-20261212` (on main d0694cf), config snapshots, Search Console baseline (19 Oct-12 Dec: 31 clicks, 3,127 impressions; sitemaps submitted, 0 errors).
Gaps: no Neon branch snapshot, no Vercel logs, no Page-indexing UI export (API cannot provide it), no analytics export.

## Google state by group (1,256 inspected)
| Group | URLs | Google state |
|---|---|---|
| University profiles | 328 live records + aliases | 256 crawled-not-indexed, 70 unknown, 1 noindex, 1 5xx |
| University served at /schools/ URL | 328 | 325 unknown, 3 crawled-not-indexed |
| School profiles | 156 | 129 unknown, 24 crawled-not-indexed, 3 indexed |
| /register/ pages | 152 | 152 unknown |
| News (days, months, index) | 105 | 105 unknown |
| State pages (school) | 37 | 27 unknown, 9 crawled-not-indexed, 1 5xx |
| State pages (university) | 41 | 37 crawled-not-indexed, 3 redirect |
| 410 school/alias URLs | 97 | crawled-not-indexed (now 410) |
| Home | 1 | indexed |

## Causes established (evidence-backed)
1. **Stale crawls of rewritten pages.** 201 indexable university profiles are "crawled - not indexed"; 144 were last crawled 20 Oct, before the batch upgrades. They now have a median 2,851 words and pass the quality gate. Google has not re-evaluated them; reassessment, not rewriting, is the next step for these (after the fixes below).
2. **Discovery gap.** All 105 news URLs, 27 school state pages and most school profiles are "URL unknown to Google" although listed in sitemap.xml. The sitemap shows 0 indexed. Likely the sitemap is not being processed or discovery depends on internal links; needs the Search Console sitemap/Page-indexing UI view to confirm.
3. **University links that redirect (corrected).** An earlier draft said the 328 universities were served as duplicates at /education/schools/.... That was wrong: those URLs return a 308 permanent redirect to the university URL (my crawler followed it; the inventory shows hops=1). The real fault is that school state pages and the featured list link to the redirecting URLs, so crawlers meet 328 redirects (the likely source of "Page with redirect"). Fixing cause 4 removes those links. Four school slugs under a wrong area also redirect.
4. **Schools pages list universities.** `School.getByState` and `getFeatured` have no `institution_category` filter. All 37 school state pages and the featured list mix categories. The landing page also claims "thousands of schools", unsupported by 152 records.
5. **152 thin /register/ pages** (~148 words, identical generic title, indexable, no canonical, linked from every school profile). Currently unknown to Google; a probable source of future "crawled-not-indexed".
6. **Thin profiles.** 42 school and 90 university profiles are noindex (median 212-298 words); indexable schools have median 363 words.
7. **Redirect cases.** The 3 redirect URLs found are non-trailing-slash university state URLs (301 to the slash version). Source of the non-slash links still to be traced.
8. **5xx (2 found).** `/education/schools/osun/` and the Ibrahim Badamasi Babangida University page returned a server error to Google on 14-15 Nov. Both return 200 now (3 of 3 tries). Intermittent; needs Vercel logs to explain.
9. **Noindex (1).** Federal University of Agriculture and Technology, Obio Akpa: noindex via the quality gate (thin). Google's selected canonical is the city page.
10. **410s.** 84 school URLs and 13 aliases are intentional 410/301. Google still lists them as crawled; they should drop out on their own.

## Not found
Sitemap conflicts (all 538 URLs return 200, self-canonical, indexable); robots.txt blocking; guide's visitor/review claims on the live site; any 5xx in my own crawl.

## Recommended Phase 2/3 (not started)
1. Filter school endpoints by category (done in Phase 2 commit; the /schools/ to /universities/ redirect already exists).
2. noindex or remove the /register/ pages (or give each a unique title and canonical).
3. Correct landing-page claims; single source of truth for counts.
4. Trace the non-slash links; fix the 5xx using Vercel logs.
5. Only after that: review the sitemap, then request reassessment in small batches.

## Phase 2 changes made (branch, not deployed)
- `School.getByState` and `getFeatured` exclude universities.
- `/register/` pages: noindex,follow and a unique title.
- Removed the "thousands of schools" claim from the schools landing page.

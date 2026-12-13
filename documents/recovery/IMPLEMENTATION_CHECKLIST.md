# Implementation checklist: Google Index Recovery Guide v1.0 (section by section)

Status: DONE / PARTIAL / TODO / BLOCKED (needs owner input or access). Updated 13 Dec 2026.

| Guide § | Requirement | Status | Notes |
|---|---|---|---|
| 3.1 | DB backup, verified restorable to staging | DONE | JSON export (counts match) and Neon branch `pre-recovery-2026-12-13` (br-frosty-paper-arv6hj02). Restore test passed: staging branch `staging-recovery-2026-12-13` (br-frosty-recipe-arh74013) made from the snapshot; all 14 tables match the manifest row counts. |
| 3.1 | Code/config backup, release tag, staging env | PARTIAL | Bundle + local tag (main d0694cf). Tag not pushed. Staging = Vercel preview + Neon branch (blocked). |
| 3.1 | Who approves deploy/rollback | TODO | Owner to name. |
| 3.2 | GSC page-indexing exports (448/173/all statuses) | BLOCKED | UI-only. Owner must export. |
| 3.2 | Sitemaps, URL Inspection, performance, | DONE | Sitemap status, 1,256 inspections, 55 days of performance (API gives up to 16 months: re-run for the full range). |
| 3.2 | Manual actions / security issues | BLOCKED | Not in API. Owner to screenshot. |
| 3.2 | Server/CDN logs (30 days), analytics | BLOCKED | Vercel team token works (project nigeriandirectory-frontend), but the runtime-logs endpoint is a never-ending stream that the sandbox proxy does not pass through. Need a Vercel Logs UI export (Googlebot / 5xx, from 14 Nov) or a log drain. GA export also needed. |
| 3.3 | Baseline dashboard | PARTIAL | Counts by state/cohort exist; Googlebot/5xx/latency need logs. |
| 4.1 | Master URL inventory (Appendix A columns) | PARTIAL | 22 columns built; Appendix A has 35 (add robots_txt, X-Robots-Tag, live-test, orphan, duplicate_group, decision, owner). |
| 4.2-4.5 | Template grouping, 448/173 protocols, sampling | PARTIAL | Grouped and inspected all 1,256. Live test (UI-only) and soft-404 review not done. |
| 5.1 | Fix 3 server errors | TODO | 2 found, both 200 now. Needs logs. Add monitoring/alerts. |
| 5.2 | Response-code rules | PARTIAL | 410/301 in place; deceptive-200 thin pages to review. |
| 5.3 | Robots / noindex audit | PARTIAL | robots.txt reviewed (no block). Per-record gate OK. Register pages now noindex (c47c2b5). |
| 5.4 | Canonical correctness, one host/slash/case/param policy | PARTIAL | Query variants canonicalise to the clean URL. apex is already a 308 to www in Vercel; http://apex needs 2 hops (https, then www), which is Vercel's default and acceptable. |
| 5.5 | SSR/crawlable anchors/mobile parity | TODO | Need rendered-HTML check of profile and state pages. |
| 6.1 | Taxonomy: schools query excludes universities, regression tests | DONE | Query fixed (c47c2b5); regression test added (backend publication-gate). Universities landing query to verify. Breadcrumbs/routes already 308 universities away from /schools/. |
| 6.2 | One source for counts; claims | PARTIAL | About-page claims gone from live HTML. Counts still hard-coded in places; "36 states" vs "36 states and the FCT" mixed. |
| 6.3-6.4 | Publication gate and content model | PARTIAL | Gate exists (content-quality.ts); verification fields exist. Not all of the guide's fields (reviewer, last_substantive_review_at). |
| 6.5-6.7 | No empty sections; thin-page decisions | TODO | Per-record decision for the 42 + 90 noindex and 114 thin schools. |
| 7.1-7.5 | Page-type standards | PARTIAL | Register/filter pages handled. State pages with few records: review. |
| 8 | News editorial standard, daily page value, NewsArticle schema | TODO | 105 news URLs unknown to Google. Audit needed; owner-approved editorial decision on which days qualify. |
| 9.1 | 35 redirects triage | PARTIAL | 3 found + 328 internal links to redirecting URLs fixed at source. Need GSC list. |
| 9.2 | 12 404s | BLOCKED | Need GSC list. |
| 9.3 | 1 noindex | PARTIAL | Likely Obio Akpa (thin, deliberate). Confirm with GSC list. |
| 9.4 | 1 duplicate | BLOCKED | Need GSC list. |
| 9.5 | URL normalisation | PARTIAL | See 5.4. |
| 10.1 | Sitemap rules incl. truthful lastmod | DONE (pending deploy) | State/landing pages now use the newest record updated_at; profiles use updated_at. |
| 10.2 | Sitemap structure/index | DONE (pending deploy) | `/sitemap.xml` becomes a sitemap index (kept URL, so one submission) with `sitemap-pages.xml` (74), `sitemap-universities.xml` (239), `sitemap-schools.xml` (110), `sitemap-news.xml` (105) = 528, identical to the current single file. CI checks, IndexNow, audit script and smoke test updated. ai-sitemap.xml now has record-based lastmod; stop submitting it to Google at submission time (owner agreed). |
| 10.3-10.4 | robots.txt and route-class policy | PARTIAL | Matches except news/state decisions. |
| 11.1-11.4 | Mobile parity, performance, structured data, metadata | PARTIAL | JSON-LD uses CollegeOrUniversity/School; no Review/AggregateRating seen. Check H1/title uniqueness and visible-match. |
| 12 | QA checklist and smoke tests | DONE for 12.2 (PR #42 deployed 13 Dec; smoke test passes on production, school pages link only schools). 12.1 checklist items still open. |  `tools/recovery/smoke.mjs` built (status, hops, canonical, noindex, taxonomy, 404). On current production it FAILS the taxonomy check (9 of 12 links on the Abia schools page redirect), confirming the bug; it should pass after deploy. |
| 13 | Weekly report format | TODO | Script from GSC API + inspection. |
| 14.6 | Deploy sequence, single sitemap submission | TODO | PR, CI, deploy, smoke, resubmit once. No bulk requests. |

## Order of work
1. Phase 2 code: regression tests, normalisation, lastmod, counts source, rendered-HTML checks, smoke script.
2. Phase 3: per-record decisions for thin pages; news audit.
3. QA, PR, staging/preview checks, deploy, one sitemap submission, weekly monitoring.

## Note on main (13 Dec)
The owner pushed `5a1b8c5` to main after PR #41 (sitemap now lists state pages only where indexable listings exist: 27 school and 37 university state pages; sitemap.xml 526 URLs; AI sitemap errors now return 500). Merged into this branch cleanly; type-check clean. Production deployment `dpl_BmTEamSLTeyrM4yoNJRFGqxBiLM2` is that commit.

## 13 Dec: post-deploy results (PR #42, commit f93acae)
- Smoke test passes on production once the 5-minute caches expired (Abia 12 -> 3 links, none redirecting).
- Rendered-HTML sample (37 sitemap pages): unique titles and H1s, exactly one H1, meta descriptions present, JSON-LD valid, no Review/AggregateRating, server-rendered content present. Weak spot: some state pages are thin (about 140-200 words, e.g. Bauchi and Gombe universities) - guide 7.4 says index state pages selectively.

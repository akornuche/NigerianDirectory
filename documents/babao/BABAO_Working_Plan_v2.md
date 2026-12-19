---
title: "BABAO — Working Plan"
subtitle: "Rebuilding babao.ng as Nigeria's national discovery and information platform"
date: "Working version 2.0 · 19 December 2026"
---

*Decision document for the owner, product lead and web development team. This version replaces the 13 December 2026 "Brand Strategy and NigerianDirectory Re-Audit" (v1.0). It keeps what still applies, removes the brand and migration plans the owner has set aside, and adds the lessons from the NigerianDirectory project.*

# 1. Decisions taken

These are settled. Anything not on this list is open (see section 15).

| # | Decision | Effect on the plan |
|---|---|---|
| 1 | **babao.ng is the one product and the one domain.** | No parent/child brand split, no second site. |
| 2 | **"Nigeriva" and "BABAO.com" are dropped.** | Sections 7–9 of v1.0 (umbrella brand, BABAO.com verification, flagship naming) are removed. |
| 3 | **The name.** BABAO comes from "baba", a word that suggests something central and all-encompassing. | Used as BABAO's own brand story. We do not claim it is a universal translation in any Nigerian language. |
| 4 | **Keep the tools section of babao.ng.** The site is refurbished around it into a broad national directory. | The calculators and checklists stay; guides and directory are rebuilt to the standards below. |
| 5 | **Start afresh.** All data and pages in the new directory are researched, written and checked to the standard in this plan. | No bulk import from NigerianDirectory. |
| 6 | **NigerianDirectory is frozen, not migrated.** Its pages are left exactly as they are. | No redirects, no copied content, no links in either direction. Section 12. |
| 7 | **Quality over volume.** Fewer pages, each one genuinely useful and sourced. | Launch is small and complete rather than wide and thin. |

# 2. Executive summary

babao.ng is already live as a guides and tools site ("Baobab – Get Things Done in Nigeria"). The plan is to turn it into one national platform where people discover Nigerian institutions, services, places and practical information, with the existing tools kept as a core feature.

The NigerianDirectory project did not produce search traffic. Whatever the mix of causes, the project taught us what to avoid, and those lessons are now **design rules** (section 4). The main ones:

- Never publish a page because a database row exists. A page is published only when it passes a quality gate.
- Never put a number, a claim or a feature on the site that the product does not actually deliver.
- Never build from copied or lightly rewritten source text. Pages carry original, specific, sourced information.
- Never work without Search Console. Connect it and take a baseline before any change.
- Launch with a small number of sectors completed to a high standard, then add more.

No plan can guarantee search visibility. This plan removes the avoidable causes and makes progress measurable.

# 3. Where babao.ng stands today

Observed from the public site on 19 December 2026 (homepage, robots.txt and sitemap only; not a full crawl):

- Hosted on Vercel, served at `www.babao.ng` (the bare domain redirects to `www`).
- Title "Baobab – Get Things Done in Nigeria". Navigation: Guides, Calculators, Directory.
- Content themes: government, business registration, identity and civil documents, taxes, immigration, funding and loans, compliance, HR and payroll, WAEC and NECO, JAMB and admission.
- robots.txt allows crawling (blocks `/api/`, `/dashboard/`, `/admin/`, `/_next/`) and a sitemap responds.
- The homepage describes guides as "written by experts and verified against official sources". That is a claim we must be able to prove page by page, or remove (rule R3).

**To do before any change (Phase 0):** an audit of every existing page and tool: what exists, which tools work and are accurate, which guides are sourced, what Google has already indexed, and what must be fixed, kept or retired. Nothing in this document assumes the existing guides meet the standard.

# 4. Lessons from NigerianDirectory, as rules

Each rule below comes from something that actually happened.

| Rule | What happened | The rule |
|---|---|---|
| **R1. Gate, don't publish by default** | About 480 records were published. 107 school pages were thin and had to be set to noindex. Search Console showed hundreds of URLs "Crawled – currently not indexed" and "Discovered – currently not indexed" (448 and 173 in the screenshot the owner supplied). | A record is public and indexable only after it reaches the status "Reviewed" (section 8). Draft and researching records are never linked or in a sitemap. |
| **R2. Original, specific content** | Early profile text was built from Wikipedia and repeated "according to Wikipedia" on nearly every page. Of the saved Wikipedia pages we compared, thousands of paragraphs shared 8-word or longer runs with the source text. It took a rewrite of all 219 profiles to remove it. | Write from primary sources (the institution, the regulator, the ministry). Wikipedia may help find leads. It is never the basis of a page, never named in body text, and no prose is adapted from it. Every page states facts in our own words. |
| **R3. No claims the product can't back** | The site claimed "thousands of schools", "192+ schools", "1,000+ monthly visitors", community reviews and ratings that did not exist, and "verified" without a defined standard. | Every claim about scale, quality, traffic or features must be true on the day it appears and come from live data or a documented process. Counts come from the database through one shared component. |
| **R4. One entity type per listing** | Universities appeared in school listings, and totals counted both ("18+ schools" showed 3 schools and 15 universities). | A strict entity taxonomy (section 7.1) is stored in the data. Each listing query, count and card filters on it. Tests run for every state. |
| **R5. A template that never shows emptiness** | Profiles showed empty headings, repeated "Not available" fields, and a duplicated disclaimer. | A section appears only when it has substantive content. Missing facts get one short dated note where it helps the reader. |
| **R6. Quality gate, not a word-count target** | Our gate was a 600-word minimum. That rewarded length, and led to local-history padding on some pages. | The gate is a checklist (section 8.3). A short page that answers the reader's real questions beats a long generic one. |
| **R7. Measure from day one** | For a month we worked without Search Console data on which pages were indexed or why. Fixes were based on diagnosis from the outside. | Verify Search Console on day one. Take dated exports before any change. Report weekly (section 11). |
| **R8. One change, one measurement** | Many changes landed at once, and caching made it hard to tell whether a change had reached the live site. | Ship in small, labelled releases. After each, check the live site and record the result. "Done" means measured live, not merged. |
| **R9. Choose caching with the database bill in mind** | A 5-minute cache kept the production database awake all month and used 80% of the monthly compute allowance by 15 December. | Set cache lifetimes, database hosting and spend alerts at design time. Pages that rarely change are cached for hours; the database can suspend. |
| **R10. News needs sources and a schedule** | 216 October stories had no source link, four headlines were repeated, and the public archive stopped on 9 December. | If news is added, every story names and links its source, summaries are original, quiet days have fewer stories, and a missed publishing deadline raises an alert. |
| **R11. Don't spam indexing** | Repeated sitemap and indexing requests do not speed up indexing. | Submit one sitemap. Request indexing only for a handful of finished, high-priority pages. |
| **R12. Organisation-owned operations** | A personal Gmail address appeared in the privacy policy. A Google service-account key was stored in plain text in an environment. | Use a shared organisation email for public contact and account recovery, put every key in a secrets manager, and keep the domain registered in the organisation's account with two-factor authentication. |

# 5. Product and brand

## 5.1 Positioning

BABAO is a national discovery and information platform: it helps people find the Nigerian institutions, services, places and practical information they need, and gives them tools to act on it.

Proposed wording, for owner approval:

- **Descriptor:** "Nigeria's discovery and information platform."
- **Tagline:** "Explore Nigeria. Find what matters." (carried over from v1.0; approve or replace)
- **Supporting line:** "Verified information, practical guides and tools, all in one place."

Use "verified" only once the verification standard (section 8) exists and is visible on the site.

## 5.2 The name

BABAO is built on "baba", which suggests something central, trusted and all-encompassing. Present this as BABAO's own brand story. The word means different things in different languages and tones (for example, Yoruba *bàbá* is commonly explained as "father" or an older respected man), so we do not describe it as a universal Nigerian-language translation.

## 5.3 Features that make the product more than a directory

A directory page that only lists facts competes with Wikipedia and official sites. The reason for a person to use BABAO is the combination of three things, which is what the plan builds toward:

1. **Verified entity pages** with specifics other sources don't gather in one place: dated fees, admission requirements, official contacts, regulator status, with the date each fact was checked.
2. **Practical guides** that explain how to do things (register a business, apply for admission).
3. **Tools** that calculate or check (the existing calculators and checklists), linked from the pages where they help.

# 6. Information architecture

## 6.1 Launch scope: small and complete

v1.0 listed eleven sectors. Launching all of them would repeat the NigerianDirectory mistake of breadth before depth. Recommended approach:

- **Launch** with the existing guides and tools, rebuilt to the standard, plus **one or two directory sectors** taken fully through the quality gate. Education is the natural first choice because the guides (JAMB, WAEC and NECO, admission) already point to it, and we know the data and the pitfalls. This is a recommendation for owner decision (section 15).
- **Add sectors one at a time**, each only after the previous one passes its review.
- **No indexable "coming soon" pages.** Keep future sectors on a single roadmap page, or exclude stubs from indexing.

## 6.2 Sector map (future)

Education and Institutions · Business and Commerce · Healthcare · Government and Public Services · Places and Tourism · Jobs and Careers · Agriculture · Home and Local Services · Transport and Mobility · News and Reference · Events and Culture · Legal and Professional Services.

News is last in the practical order because it carries the heaviest operating burden (section 9).

## 6.3 URL principles

- One platform, one content model, predictable human-readable URLs. Sectors live under clear paths of the same site, never as separate microsites.
- One canonical URL per entity. No duplicate paths for the same institution by category.
- State and local pages exist only when they contain useful local data, not a generated list plus boilerplate. A state page with fewer than three publishable records is not indexable.
- Filtered, sorted and paginated URLs have explicit indexing rules. No unlimited crawlable combinations.

# 7. Data model

## 7.1 Entity taxonomy

Store the entity type in the data. Never infer it from a name, slug or display label.

- **Type:** `university`, `polytechnic`, `college_of_education`, `secondary_school`, `primary_school`, `other_tertiary_institution` (extend per sector).
- **Ownership or funding** stored separately: `federal`, `state`, `private`, `mission`, `public`.
- Curriculum or level stored separately again.
- Every listing query, API endpoint, featured selector and count filters on the type. A university query does the inverse.

## 7.2 Fact-level source ledger

Each important fact is linked to the evidence behind it, internally.

| Field | Evidence kept internally | Shown publicly |
|---|---|---|
| Name and aliases | Regulator or institution source; alternate spellings | Current preferred name; aliases where useful |
| Legal or operating status | Regulator record, licence or government record; date checked | Active, licensed, provisional, proposed, closed or unknown |
| Location and address | Institution contact page or government record | Only the verified level of precision |
| Ownership and funding | Regulator, ministry or official source | Controlled taxonomy |
| Programmes | Current catalogue, prospectus or regulator listing | Only current, approved programmes |
| Admission and fees | Dated official notice or fee schedule | Date or session, plus a time-sensitive warning |
| Leadership | Dated official staff or governance page | Role and "as of" date; omitted if not confirmed |
| Facilities and services | Official campus material or directly verified evidence | No generic claims shared by all pages |

Source preference: regulator, official institution, government or ministry, then credible primary reporting. Wikipedia and similar encyclopaedias can point to leads and are never relied on alone. The source ledger is stored as structured data, not free text, so it can be audited.

## 7.3 One source of truth for numbers

Every count shown anywhere (homepage, state pages, About) is computed from the same query. No hard-coded totals. State counts reconcile to the total. The words "36 states and the FCT" or "37 administrative areas (36 states plus the FCT)" are used. "37 states" is not.

# 8. Content standards

## 8.1 Publication statuses

| Status | Meaning | Indexability |
|---|---|---|
| Draft | Imported or created; research incomplete | Noindex; not in any sitemap or public list |
| Researching | Existence and key fields being checked | Noindex; not linked from public pages |
| Source-checked | Identity and location supported by acceptable evidence | Eligible only if the public page has useful, unique, sufficient information |
| Reviewed | An editor has checked facts, sources, dates, links, classification and copy | Eligible for indexing after technical QA |
| Claimed | An authorised representative has claimed the profile | Does not imply facts are verified |
| Identity verified | The requester's right to represent the institution has been confirmed | May show a defined badge; rechecked periodically |
| Needs review (stale) | Time-sensitive facts out of date or sources unreliable | Remove unsupported details; noindex until reviewed if the page no longer offers value |
| Retired | Closed, merged, renamed or removed | Redirect only to a true successor; otherwise 404 or 410 |

A record becomes public only through a status change made by a named editor, recorded with the date.

## 8.2 Page template

- A heading appears only if the section has substantive content.
- Missing facts: one short, dated note ("Not independently confirmed as of [date]") where it helps the reader. No repeated "Not available" fields.
- One concise editorial note about source-checking. Not a repeated boilerplate disclaimer.
- A visible "last reviewed" date and a correction or claim pathway.
- Sources listed at the foot of the page. Primary sources first.
- Do not list planned or unapproved programmes, and do not add generic facilities text.
- Local-area background only where it helps a student, parent or researcher reach or evaluate the institution.

## 8.3 Quality gate (a checklist, not a word count)

A page is publishable only if all of these are true:

1. Identity and classification are correct.
2. Location is as precise as the evidence supports.
3. The description is written independently and is specific to this institution.
4. The page has useful details that make it different from other profiles, not statements every profile shares.
5. The facts with most impact on a user (status, admission, fees, contact) are sourced and dated.
6. No empty headings, fabricated values, false "verified" labels or unsupported testimonials.
7. A correction or claim route exists.
8. A clear title, one main heading, internal links and a self-referencing canonical.
9. A copy check against the sources used shows no closely adapted prose.

## 8.4 Writing standard

- Write from the primary source in our own words. State facts, then cite them.
- Attribute opinions, rankings and disputed claims to whoever made them. When sources conflict, give both versions or leave the detail out.
- Current heads of institutions need a source dated within the last 12 months.
- Where we do not know something, we say so once, plainly.
- Run an overlap check against every web page used as a source before a page can reach "Reviewed".

## 8.5 Guides and tools

- Each guide names the official source for every rule, fee or deadline it states, with the date it was checked and who checked it. A guide with no source for its claims is not published.
- Fees, deadlines and requirements that change are marked time-sensitive and carry a review date. Pages past their review date are flagged for editors.
- Each tool states its assumptions, the source for its figures and the date the figures were last checked. A calculator that cannot show where its numbers come from is removed or corrected.
- Guides and tools link to relevant directory pages, and directory pages link back to guides and tools.

# 9. News and reference (later phase)

Do not launch news with the directory. If it is added later, it follows these rules:

- Each story has a named source with a working link.
- Summaries are written independently; no copied phrases or long excerpts.
- Same-event reports are grouped under one story and one clear event label.
- Disputed or official claims are attributed to the person or body making them.
- Quiet days have fewer stories. Never pad to a number.
- An editor-visible "last published" timestamp, and an alert if the expected daily digest is not live by the agreed deadline.
- Daily pages stay useful as archives, with category navigation, date navigation and source links.

# 10. Technical requirements and launch QA

## 10.1 Crawl and indexability

| Check | Pass condition |
|---|---|
| HTTP response | Every intended indexable URL returns 200 directly; no soft-404 behaviour |
| robots.txt | Accessible; does not block important paths, CSS, JavaScript or images needed to render |
| Meta robots and X-Robots-Tag | Indexable pages have no unintended `noindex`; intentional exclusions are controlled |
| Canonical | One absolute canonical per page pointing to the preferred live URL |
| Redirects | Permanent and one-hop where practical; no loops or chains; no irrelevant homepage redirects; one hostname form (`www` or non-`www`) as canonical, with the other redirecting once |
| XML sitemaps | Only canonical, indexable, 200-status URLs; accurate `lastmod`; separate sitemaps per entity type |
| Internal links | Every important page reachable by normal anchor links; no orphan profiles |
| Pagination and filters | Clear indexing rules; no unlimited crawlable combinations |
| Rendering | Important content and links are in the rendered HTML; test with URL Inspection and a live render |
| Mobile | Content and primary interactions are the same on mobile |
| Production vs staging | No staging `noindex` at launch; production not blocked by robots.txt |

## 10.2 Structured data and metadata

- Use schema.org types that match the visible content (for example `CollegeOrUniversity`, `School`, `Organization`, `Article`, `BreadcrumbList`). Structured data must match visible page content; never invent ratings, review counts, credentials or badges.
- Unique, accurate title and meta description per page that match the real scope. No templated titles claiming broader coverage than the data supports.
- Descriptive image alt text, stable image URLs and sensible compression.

## 10.3 Performance, security and operations

- Check Core Web Vitals from field data, with mobile tests on the homepage, category, state, profile and guide templates.
- Check 5xx errors, timeouts and rate limits. One successful browser request proves nothing.
- Review HTTPS, certificate validity, mixed content and security headers. Review Search Console Security Issues and Manual Actions.
- Spam-protect, monitor and securely handle every form (contact, claims, corrections).
- Set cache lifetimes by how often the data changes (R9). Put a spend and usage alert on the database and hosting accounts.
- Keep a smoke test that checks the live site after each release: sitemap URL counts, sample pages for each type and a known 404. Run it before and after every deploy.
- Regression tests: for every state plus the FCT, no entity of the wrong type appears in a listing; every card resolves to the right page without a silent redirect; every count reconciles with the database.

# 11. Search Console and measurement

1. Verify babao.ng as a **domain property** (covers `www`, non-`www` and both protocols) before any change.
2. Save a dated baseline: Page Indexing (all reasons, with example URLs), Performance (full period, by page, query, country and device), Sitemaps, Links, Manual Actions and Security Issues. Do this now for the existing Baobab site.
3. Run URL Inspection on a representative set: homepage, a guide, a tool, a directory page, a state page, a profile. Record Google's selected canonical against the declared one and the last crawl date.
4. After fixes, request indexing for a small number of finished, high-priority pages only. Use a sitemap for everything else.
5. Review the same URL cohorts weekly. Expect delays: Google's processing time varies, and a short dip or a slow start is not proof of failure or success.

## 11.1 Weekly report template

| Metric | This week | Previous week | Notes and action |
|---|---|---|---|
| Valid indexable URLs | | | |
| Indexed eligible URLs | | | |
| Crawled – currently not indexed | | | |
| Discovered – currently not indexed | | | |
| Soft 404, 404 and server errors | | | |
| Google-selected canonical mismatches | | | |
| Organic clicks and impressions | | | |
| New referring domains and lost backlinks | | | |
| Profiles reviewed, passed and held | | | |
| Guides and tools reviewed against sources | | | |
| Open P0 and P1 defects | | | |

# 12. NigerianDirectory: frozen, not migrated

**Decision:** nigeriandirectory.com.ng stays exactly as it is. The project is closed. We keep it as a record of what we learned.

- **No migration.** v1.0's redirect map and Change of Address plan (its section 10) are removed. We do not redirect NigerianDirectory URLs to babao.ng.
- **No content reuse.** Nothing from NigerianDirectory's pages, profiles or news is copied, adapted or imported into babao.ng. Every babao.ng page is researched and written again from primary sources. This is what keeps babao.ng from being a duplicate of anything.
- **No links in either direction.** The two sites do not link to each other.
- **No further work** on NigerianDirectory pages. No more indexing requests or content changes.
- **What we do carry over** is the engineering tooling and the lessons, not content: the page-quality validator, the sitemap builder rules, the smoke test and the rewrite and overlap-check scripts. These are code and process. We adapt them for babao.ng only after the owner agrees (section 15).
- **Running cost:** NigerianDirectory still uses hosting and database compute. The cache was raised to 6 hours to slow that. Decide later, based on cost, whether to keep it live, archive it or take it down. Do not take it down without a decision, because that is irreversible for any pages Google has indexed.

# 13. Roadmap and exit gates

No dates are set here. Each phase moves on only when its exit gate is met.

| Phase | Workstream | Exit gate |
|---|---|---|
| 0. Baseline | Search Console verified and exported; full audit of existing babao.ng pages, guides and tools; domain registrar and account control confirmed; hosting, database and cost alerts reviewed | Dated baseline, an inventory of every existing URL with decision (keep, fix, merge, retire), and a rollback and backup plan |
| 1. Standards and data model | Entity taxonomy, publication statuses, source ledger, quality gate, page templates, writing standard, copy-check tooling | Signed-off standards document; sample pages pass the gate |
| 2. Foundation build | Site architecture, design system, templates, publishing controls (status-based indexing), single source of truth for counts, tests | Staging approved; no weak page can be published or indexed by accident; test suite passes |
| 3. Existing content repair | Existing guides and tools checked against sources, corrected or retired; About, Privacy and Terms rewritten; false or unsupported claims removed | Every guide and tool has sources and a review date; legal pages match the real product |
| 4. Pilot sector | One sector researched and reviewed record by record | Reviewed records pass the quality gate; editor sign-off; a small sample reviewed by someone who did not write it |
| 5. Technical QA | Robots, sitemaps, canonicals, rendering, schema, performance, security | All critical checks in section 10 pass on the production candidate |
| 6. Launch | Release in one controlled step with monitoring and rollback; submit the sitemap; request indexing for a few key pages | No critical crawl or redirect defects; monitoring active |
| 7. Review and expand | Weekly comparison at 30, 60 and 90 days; add the next sector only if the previous one is healthy | Measured progress report with actions, owners and next review date |

## 13.1 Accountability

| Role | Responsibility |
|---|---|
| Platform owner | Approves brand, scope, domain and hosting budget, editorial policy and acceptance gates; holds registrar and Search Console ownership |
| Developer / technical lead | Data model, routes, templates, technical SEO, sitemaps, structured data, logs, deployment tests |
| Editor / researcher | Verifies institutions and facts, maintains source ledgers, writes original text, reviews guides |
| SEO lead / consultant | Search Console baseline, URL classification, indexing diagnostics, search performance reporting |
| Legal adviser | Privacy and Terms review, brand or trademark advice for BABAO if wanted |

# 14. Trust, legal and operations

- **About page:** states what the platform actually is and what is live. No visitor counts, no review or rating claims unless the feature exists and is populated, no "verified and regularly updated" without a defined process.
- **Privacy Policy and Terms:** one consistent description of the product, the data controller and the contact route, using an organisation email address (not a personal one). Describe analytics and advertising cookies as they really work.
- **Contact, correction and claim routes** work and are monitored.
- **Domain:** babao.ng is registered through a NiRA-accredited registrar in the organisation's account. Use a shared organisation email, two-factor authentication, renewal alerts and documented recovery access. The registrar account is never a developer's personal account.
- **Brand:** a trademark search for BABAO in Nigeria is advisable before heavy investment in the brand. It is the owner's decision (section 15).
- **Secrets:** all API keys and service-account credentials are in a secrets manager and are rotated if they have ever been stored in plain text.

# 15. Decisions the owner still needs to make

| # | Decision | Recommendation |
|---|---|---|
| 1 | Which sector or sectors launch first | Education plus the existing guides and tools |
| 2 | Whether to reuse engineering tooling (validator, sitemap builder, smoke test, overlap checker) from the NigerianDirectory codebase | Yes, as code only; no content |
| 3 | Whether to run babao.ng in the same repository, or a new one | A new repository, so the new project starts clean and the old one stays frozen |
| 4 | What happens to nigeriandirectory.com.ng and its monthly cost | Leave it live for now; revisit after the cost of running it is reviewed |
| 5 | Positioning words and tagline (section 5.1) | Approve or replace |
| 6 | Whether to commission a BABAO trademark search | Yes, before heavy brand spend |
| 7 | Who edits and reviews content, and who approves launch and rollbacks | Name the people before Phase 1 |
| 8 | When to add news | After the first sector is healthy |

# Appendix A. Findings of the 13 December re-audit that became design rules

| NigerianDirectory finding | Where it appears in this plan |
|---|---|
| Schools section contained university records; counts mixed both | R4, section 7.1, section 10.3 regression tests |
| Schools page claimed "thousands" of profiles and fields not present | R3, section 8.2 |
| About page: stale school counts, visitor claims, reviews and ratings that did not exist | R3, section 14 |
| Weak school profile template (empty sections, repeated "Not available", duplicated disclaimer, sole Wikipedia source) | R2, R5, section 8.2 |
| Wikipedia as sole source; copy risk | R2, section 7.2, section 8.4 |
| Homepage said "37 states and the FCT" | Section 7.3 |
| News archive stopped at 9 December | R10, section 9 |
| Privacy policy used a personal Gmail address; policy and cookies not aligned | R12, section 14 |

# Appendix B. Reference material

Google Search Central: Creating helpful, reliable, people-first content · Site moves and migrations · Ask Google to recrawl your URLs · URL canonicalization · General structured data guidelines · Spam policies (scaled content abuse). Nigerian Industrial Property Office: preliminary advice on trademark searches. All accessed 13 December 2026 (per v1.0); re-check before relying on them.

*The original v1.0 also cited third-party records about BABAO.com and a name-meaning analysis; those sections are removed with the decisions in section 1.*

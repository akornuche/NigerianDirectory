---
title: "babao.ng — Phase 0 Audit"
subtitle: "Existing site and code, before any change"
date: "19 December 2026"
---

*Scope: a crawl of the live site (30 URLs reached from the homepage, read-only, polite rate) and a read of the code in the `akornuche/Project-Baobab` repository (last commit 14 September 2026). No Search Console data yet, no authenticated views, no changes made.*

# 1. Headline

The site has **nine working calculators and no published guides**. It is also **telling Google that it is a different website**: every canonical tag, the sitemap and robots.txt point to `baobab.ng`, a domain that 301-redirects to `baobab.com/ng`, which is not ours. That alone can explain why babao.ng has no search presence. It is a configuration fault, fixable in a few lines, and it must be fixed before any content work.

# 2. Critical findings (P0)

| # | Finding | Evidence | Fix |
|---|---|---|---|
| P0-1 | **Every page declares `baobab.ng` as its canonical URL.** | Canonical tag on the homepage, guides, calculators; `BASE_URL = 'https://baobab.ng'` in `app/sitemap.ts`, `app/robots.ts` and `app/layout.tsx` (also Open Graph and structured-data URLs). | Replace with `https://www.babao.ng` through one environment setting, not hard-coded strings. |
| P0-2 | **The sitemap lists 15 `baobab.ng` URLs, none on babao.ng.** | `https://www.babao.ng/sitemap.xml` returns `baobab.ng` addresses. robots.txt also names `https://baobab.ng/sitemap.xml`. | Generate sitemap and robots from the same configured host. |
| P0-3 | **`baobab.ng` redirects to `https://baobab.com/ng`.** | Redirect response checked on 19 December. Canonicals pointing at it point at a redirect to another company's site. | Resolved by P0-1. Never reference this domain again. |
| P0-4 | **Admin and dashboard pages are public.** | `/admin/guides`, `/admin/directories`, `/dashboard/guides/new` return 200 to an anonymous request. There is no `middleware.ts` and no authentication check in the admin or dashboard code (`app/admin`, `app/dashboard`). They carry `index, follow`. They are blocked only by robots.txt, which is not access control. | Require authentication on the server for admin and dashboard routes. Add `noindex`. Until fixed, assume anyone can use the admin write routes; verify the API routes behind them. |
| P0-5 | **Database credentials were committed to a public repository.** | A commit titled "Redact exposed NeonDB credentials from markdown files" exists. Redacting a file does not remove the values from git history. | Rotate every credential that ever appeared in the repository (database, Meilisearch, any keys), then clean up. Treat the old ones as public. |

# 3. Site inventory

| Page type | Count found | Status | Notes |
|---|---|---|---|
| Homepage | 1 | 200, 242 words | Claims "verified against official sources" and "written by experts". Not supported by what is live. |
| Guides index | 1 (+3 filter URLs) | 200, 90 words | Says "Showing 0 verified guides"; all three categories read "No guides in this category yet". The filter URLs (`?domain=…`) duplicate the index and canonicalise to it. |
| Individual guides | 0 live | `/guides/cac-business-name`, `/guides/business-startup-checklist`, `/guides/passport-application` all 404 | The repository holds 17 markdown guides (`content/guides`) that are not published. |
| Category pages | 0 live | `/guides/government`, `/guides/business`, `/guides/education` return 404 | Linked from the page, but do not exist. |
| Calculators index | 1 | 200, 117 words | |
| Calculators | 9 | 200, 69–116 words each | CAC estimator, business start-up calculator, VAT, PAYE, passport estimator, JAMB subject checker, entity comparator, document checklist, invoice generator. Eight of the nine carry the generic homepage title; only the CAC estimator has its own. |
| Directory | 0 | `/directory` and `/directory/1`–`/4` return 404 | The navigation links to it. |
| About, Contact, Privacy, Terms | 0 | All four return 404 | Linked in the footer. No privacy policy while collecting analytics or running ads is a legal and trust gap. |
| Admin and dashboard | 3 reachable | 200, no login | See P0-4. |

**Footer:** "© 2024 Baobab Nigeria." The brand and date are out of date.

# 4. Other findings

**P1**

- **No unique titles on eight of nine tools.** Everything except the CAC estimator shows "Baobab – Get Things Done in Nigeria" instead of a title for the tool.
- **No information on the tools' accuracy.** None of the calculators shows its source or the date its figures were checked.
- **Brand and domain mix.** Code and copy still say "Baobab", "baobab.ng" and the Vercel preview address. The README lists a team Vercel address as the live URL.
- **Five dead internal navigation targets** (Directory, About, Contact, Privacy and Terms). A visitor and a crawler both hit 404s from the footer.
- **Thin pages.** Every page except the homepage is under 120 words of visible text. Tools need more than a form: an explanation, sources, worked examples, limits.
- **robots.txt disallows AI crawlers** (GPTBot, ChatGPT-User, CCBot, anthropic-ai, Claude-Web). This is a legitimate owner decision; note that it keeps content out of AI answer engines.

**P2**

- 40+ status and "completion" markdown files in the repository root (deployment reports, phase summaries). They make the code hard to navigate and are partly misleading.
- 24 one-off seed scripts for guides. Guide content should live in one reviewed content store, not in many seed scripts.

# 5. The calculators: accuracy review needed

I read the code for the PAYE and VAT calculators only. A full accuracy review of all nine is a Phase 3 task.

- **PAYE calculator:** the comment says "PAYE tax brackets (2026)", but the bands are 7%, 11%, 15%, 19%, 21% and 24%, which look like the older personal-income-tax scale, and the last two bands are both 24%. There is no consolidated relief or exemption handling and no source. Nigerian income-tax rules changed with the 2025 tax reform legislation that took effect in 2026. **Do not publish this tool until it has been checked against the current law and the tax authority's published guidance.**
- **VAT calculator:** uses 7.5%. Check against current rules and exemptions, and say when it was checked.
- **Every calculator:** show assumptions, source, date last checked and a plain statement of what the tool does not cover. A wrong tax or fee figure is worse than no tool.

# 6. Decisions for each existing asset

| Asset | Decision | Reason |
|---|---|---|
| Tools (9) | **Keep, repair, then publish** | Core of the product. Each must pass an accuracy review first (section 5). |
| Existing 17 guides in the repository | **Treat as drafts** | Unpublished, and I have not verified any of them. Each is re-checked against official sources before it goes live. |
| Homepage and navigation | **Rebuild** | Wrong brand, dead links and unsupported claims. |
| Directory | **Rebuild from scratch** | There is nothing live. Follow the plan's standards. |
| Admin and dashboard | **Lock down immediately** | P0-4. |
| Repository | **Clean up** | Remove stale status files and one-off seed scripts; remove credentials; put configuration in the environment. |
| Domain and hosting | **Confirm control** | Check that babao.ng is registered in the organisation's account and that the Vercel project is under the right team (the README mentions a team preview address). |

# 7. What the audit could not check

- Google Search Console: indexed pages, impressions, exclusion reasons, manual actions. We need the property verified and exported (next task).
- Authenticated behaviour: whether admin and dashboard actions can really write, and whether the API routes need credentials.
- Server and hosting logs.
- The accuracy of the individual guides and seven of the nine calculators.
- Core Web Vitals and mobile performance.
- Who owns the Vercel project and the database behind the site.

# 8. Recommended order of work

1. **Rotate the exposed credentials** and **lock the admin and dashboard routes** (P0-4, P0-5). These are security, not SEO.
2. **Fix the host configuration** so canonicals, sitemap, robots.txt and Open Graph all use `www.babao.ng` (P0-1 to P0-3). Add a test that fails if any page canonical differs from the site host.
3. **Take the Search Console baseline** for babao.ng.
4. **Remove or fix dead links** (directory, about, contact, privacy, terms) so nothing in the navigation 404s. Publish honest About, Contact, Privacy and Terms pages.
5. **Review each calculator** for accuracy and sources, starting with PAYE, then give each tool a unique title and explanation.
6. **Then** move to Phase 1 of the plan: standards and the data model.

Nothing in steps 1 to 4 needs new content. They remove the reasons the site cannot be indexed or trusted today.

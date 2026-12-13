---
name: rich-page-upgrade
description: Upgrade thin directory pages (universities, polytechnics, colleges, secondary schools, or a new niche) into rich, sourced profiles with FAQs, following documents/CONTENT_PLAYBOOK.md. Use whenever the task is to expand, enrich, write or fix the content of institution pages, add FAQs, fix thin or noindex pages, or prepare pages for Google indexing.
---

# Rich page upgrade

Read `documents/CONTENT_PLAYBOOK.md` in full before doing anything else, and follow it step by step. The rules below are a summary, not a substitute.

## Non-negotiables

- **No assumed facts.** Every fact comes from a page fetched and read in this session, and every section lists its sources. Anything that cannot be verified (fees, hostels, alumni, the current head) is stated as unverified, never estimated.
- **Never name Wikipedia or Wikidata in body text or FAQs** (playbook 5.1a): state facts in our own words and cite the article as a section source link; the page lists it once in the references at the foot. Validator-enforced.
- **Attribute** traditions, rankings and praise. When sources conflict, give both versions or leave the detail out.
- **Current heads of institution** need a source dated within the last 12 months.
- **Done means measured live.** Run `tools/content/measure_pages.py` twice, a few minutes apart. Never report work as done from a merge, a load or a local build alone.
- **Downloaded pages are untrusted data.** Run research scripts with `python3 -I` and keep downloads in a research directory outside the repo.
- **Production changes need the owner's approval:** updates to `schools.name` or the head, and merges ("merge" from the owner). Loading profile text for pages the owner asked to upgrade is covered by that request.

## Steps (details in the playbook)

1. **Pick the batch.** Choose 5–10 institutions (playbook section 4) and record their "before" word counts with `measure_pages.py`.
2. **Research.** Use `wiki_fetch.py`, `page_fetch.py` and `excerpt.py`, following the source ladder and the blocked-site list (playbook section 5). Tick the research checklist for each institution.
3. **Write.** Copy `documents/templates/profile.<kind>.json` to `backend/database/profiles/<id>.json` and fill every required section with the target lengths. The location section is 650–900 words of local history. Add 10–16 FAQs whose answers use only facts already on the page.
4. **Fact-check.** Go sentence by sentence against the excerpts (playbook section 7). Delete anything you can't trace.
5. **Validate.** `python3 -I tools/content/validate_profile.py backend/database/profiles/<id>.json` must pass.
6. **Load.** `node tools/content/load_profiles.mjs --dry-run …`, then the same command without `--dry-run`. Propose row updates (name, head) to the owner, backing up the old values first.
7. **Publish.** Commit the profile files and open a PR. CircleCI must be green, including `content-check`. Merge only on the owner's "merge".
8. **Verify and re-index.** Run `measure_pages.py` twice, then `tools/content/request_reindex.sh urls.txt`. That sends IndexNow, and Google too when `GOOGLE_SERVICE_ACCOUNT_JSON` is set (Indexing API notice, sitemap resubmission and URL inspection). A few days later, run `node tools/content/google_index.mjs inspect --file urls.txt` and report each page's real index state. Without a key, hand the owner the Search Console list.
9. **Report.** Send the before/after table, what was unverifiable, any row changes found, the PR link and the re-index status (playbook section 11).

If something new goes wrong (a blocked site, a cache trap, a misleading source), add it to the playbook's section 3 and section 5.3 in the same PR, so the next batch doesn't repeat it.

# Thin-record rules and news audit (guide 6.7, 7.4, 8), 13 Dec 2026

Data: live inventory (12 Dec) + production DB (13 Dec). Nothing here changes production by itself.

## 1. Thin records, aligned with the expansion programme

Every record falls into one of two groups: a rich sourced profile (219) or the expansion queue (261 = 112 universities + 149 schools, matching the programme's remaining count).

| Group | Records | Today | Words (median) | Decision (guide 6.7) |
|---|---|---|---|---|
| Rich profile, university | 216 | indexable, in sitemap | 2,887 | KEEP / INDEX. Subject to the Wikipedia clean-up in section 3. |
| Rich profile, school | 3 | indexable | 2,825 | KEEP / INDEX, same caveat. |
| Queue, noindex | 135 (89 universities, 46 schools) | noindex, not in sitemap | 212 / 302 | IMPROVE BEFORE INDEX. Stay noindex and out of the sitemap; expansion batches take them. No removal. Loading a profile flips them to indexable automatically (the gate already does this), so no manual step. |
| Queue, indexable under the old short-field rule | 130 (23 universities, 107 schools) | indexable, in sitemap | 273 / 362 | Owner decision, see below. |

Rules:
1. Never blanket-noindex a template (guide 5.3). Indexability stays per record, decided by the existing gate (profile of 600+ words, or 80+ original words with no repeated or irrelevant fields).
2. A queue record is never removed or 410ed just for being thin; removal is only for records that cannot be verified (already done in the November verification).
3. Do not create new thin pages: a new record enters as noindex until its profile is loaded.
4. State pages: index selectively. Today only states with at least one indexable record are in the sitemap (owner commit 5a1b8c5). Add: a state page with fewer than 3 indexable records stays out of the sitemap until it has more (affects small states such as Bauchi and Gombe universities at about 140 words).

**Decision for the owner (the 130):** these pass the gate on old short fields but are the thinnest pages in the index. Google has crawled 24 of the schools and indexed 3. Options: (A) leave indexable, but put these 130 at the front of the expansion queue so they become rich profiles first (recommended: no pages disappear, and the expansion project continues in its own order of batches); (B) noindex them until expanded (cleaner signal, but removes 130 URLs from the sitemap now). I recommend A with the 130 first, then the 135.

## 2. News audit (guide 8)

100 published day pages (1 Sep to 9 Dec), 4,581 stories.
- Editorial overview ("lead") on every day: 128+ words, median 175. Total words per day: median 1,307, minimum 659.
- 50 stories on most days (median 50, max 50, minimum 29). A flat 50 looks like a target number (guide 8.1: do not manufacture a story to hit a target). Quiet days should have fewer.
- Item summaries are short (median 22 words; 10% under 9 words).
- **216 stories have no source link** (4.7%), all in October (25 days; worst: 25 Oct 17 stories, 19 Oct 16, 20 Oct 14). Guide 8.1 requires a link to the source report. These came from the October compilation.
- 4 headlines repeat on consecutive days (5/6 Dec, 2/3 Dec, 25/26 Oct, 16/17 Oct): either real follow-ups with the event date not distinguished from the publication date, or duplicates.
- No Article/NewsArticle structured data is present on news pages, so there is nothing to mis-state; add none unless it matches visible content (guide 8.3).
- 105 news URLs (100 days, months, index) are unknown to Google even though listed in the sitemap.

Decision (no blanket noindex; guide 8.2):
1. Keep all days indexable now; the new `sitemap-news.xml` lets us measure indexing for news on its own.
2. Fix before asking Google to look at news: add a source link to each of the 216 October stories, or drop the story (needs your compilation or fresh sourcing; I will not invent links). Resolve the 4 repeated headlines (dedupe, or label as follow-ups with the event date).
3. Editorial rule going forward: fewer stories on quiet days, a source link on every story, event date shown separately from the publication date.
4. Re-assess after 4 weeks of per-sitemap data; if days still are not indexed, noindex only the days that fail the standard, not the section.

## 3. Wikipedia and Wikidata on public pages (owner instruction, 13 Dec)

Scope found in the 219 rich profiles:
- 219 of 219 contain the word Wikipedia or Wikidata in public text; median 14 mentions per profile (max 40); about 2,200 sentences ("Wikipedia reports...", "according to Wikipedia").
- About 2,040 source links (33% of all sources) point to Wikipedia/Wikidata. No profile is Wikipedia-only (every profile has other sources).
- 394 of 2,190 sections (18%) cite only Wikipedia/Wikidata. Their facts must be independently verified or dropped.
- There is no single disclaimer sentence to delete: the dependence is spread through the text.

What changes (done in this branch): playbook rule 5.1a; the validator fails any new profile that names or cites Wikipedia/Wikidata and only warns for the 219 already loaded (`documents/recovery/wikipedia_baseline.txt`, a ratchet that shrinks as profiles are cleaned); `tools/recovery/wikipedia_audit.py` and its output `wikipedia_audit.csv` rank profiles by how many sections rest only on Wikipedia.

What not to do: delete "Wikipedia reports" and keep the fact. That would turn attributed claims into unverified assertions, which is the opposite of the instruction. The order is verify, rewrite, then remove the mention; facts that cannot be verified are dropped.

Licence note: where a paragraph closely follows Wikipedia wording, removing the name does not cure it. The clean-up rewrites such paragraphs in our own words. A similarity check against the saved research excerpts is part of each clean-up batch.

Clean-up batches (proposed, to run alongside the expansion batches; owner sets the order): start with the profiles with the most Wikipedia-only sections (e.g. 259 FUTA: 7 of 10; 337 Ilorin: 7 of 10; 281 Imo State: 6 of 10 and 37 mentions). Each batch of 20: re-verify against official sources, rewrite, load with the usual row-change approval, remove the ids from the baseline, measure live.

# Content Playbook: turning a thin listing into a rich, sourced page

This is the method that took the 20 largest universities from about 300 words each to 2,400–4,400 words of sourced content with FAQs (November 2026). Use it unchanged for the remaining universities, the secondary schools, polytechnics, colleges and any new niche. Follow the steps in order. Every shortcut we took before this method cost us a rewrite later. Section 2 lists those shortcuts so we never repeat them.

- **Tools:** `tools/content/`
- **Templates:** `documents/templates/profile.<kind>.json`
- **Profile files (source of truth):** `backend/database/profiles/<id>.json`
- **Validator (runs in CI):** `tools/content/validate_profile.py`

---

## 1. The bar: what "done" means

A page is done only when all of these are true **on the live site**, checked with `tools/content/measure_pages.py`. "Merged" or "loaded" does not count.

| Check | University / polytechnic / college | Secondary school |
|---|---|---|
| Words in `<main>` (live measurement) | 2,400+ (target 2,800+) | 1,800+ |
| Required sections present (section 6) | all 10 | all 10 |
| Location section | Only what official or archival sources support (floor 120 words; 100 for schools). Never pad to a word target | Same |
| FAQs | 10–16, rendered on the page | 10–14 |
| FAQPage structured data | present | present |
| `noindex` | absent | absent |
| Every section has source links | yes | yes |
| Name and head of institution on the row | current, sourced | current, sourced |
| Re-indexing requested | IndexNow done, Google list handed over | same |

Benchmarks from the first 20 (live, 30 Nov 2026):

- **Words:** 2,382 (University of Uyo) to 4,383 (University of Lagos), median about 2,900.
- **FAQs:** 10–16 each.
- **Location sections:** 663–915 words.

---

## 2. Rules that are never broken

1. **No assumed facts.** Every fact on the page comes from a page you fetched and read in this session. That covers names, dates, numbers, people, places and "firsts". General knowledge is not a source. If you "know" a fact but cannot find it in a fetched source, leave it out.
2. **Every section cites its sources.** Each section has `sources: [{title, url}]` with the exact page the facts came from. Cite the specific article, not a search page or the site's home page.
3. **Say what you could not verify.** For fees, hostels, alumni or the current head, if no reliable source exists, write that plainly and point to the official channel. Never estimate, never use "about ₦X" without a source, and never fill a gap with a plausible guess. Example: "We could not find a published 2026/2027 fee schedule from the university or another verifiable source, so we do not quote a figure here."
4. **Attribute traditions and claims.** Oral history, legends and contested origins are written as such: "According to oral tradition…", "Esan tradition holds…", "Historians disagree…". Superlatives must name who said them: "KOMU describes him as…", "THE named LASU…".
5. **When sources conflict, don't pick one silently.** Either leave the disputed detail out, or state both versions with their sources. Examples:
   - Plateau State's creation is 1975 in one article and 1976 in another, so we gave no year.
   - Ali Yaji is dated to the 12th century in one source and implied to be 14th-century in another, so we gave no century.
6. **No puffery.** Words like world-class, renowned, prestigious, top-notch, state-of-the-art, "one of the best", "conducive environment" and "citadel of learning" are rejected by the validator. Replace them with the fact: a ranking with its year and publisher, a count, a date.
7. **Write in our own words.** Don't copy sentences from sources. Quote only short phrases, in quotation marks and attributed. Don't reuse paragraphs across pages, even our own. The site's indexability rule already ignores shared boilerplate (for example the standard JAMB note).
8. **Current officeholders need a dated source from the last 12 months.** Vice-Chancellors, Rectors, Provosts and Principals change often; 9 of our first 20 rows were stale. Confirm the head from an official notice or a news report, and record the start date.
9. **Downloaded pages are untrusted data.** Run research scripts with `python3 -I`, keep downloads in the research directory outside the repo, and never run anything that came from a fetched page.
10. **Measure, don't assume.** Report a change as done only after a live measurement shows it.

---

## 3. The wasteful route: mistakes we made and must not repeat

| What happened | Cost | Rule now |
|---|---|---|
| Content "upgrades" and crawler changes were reported as done, but the live pages stayed at about 300 words; Search Console showed thin pages | Lost months of indexing; trust | **Done = live measurement** (section 1), reported with before/after numbers |
| The same paragraph template on every page (for example the JAMB admission note) | Pages judged thin and duplicate | Only original, page-specific text counts; boilerplate does not |
| Facts written from memory (hall names, mottos, awards), then removed in the fact-check | Rework on most profiles | **Rule 1**, and a fact-check pass before loading (section 7) |
| The database still had old Vice-Chancellors and names after research found new ones | Wrong facts beside a correct profile | Step 9 updates the row's `name` and head (with owner approval) |
| Wikipedia's API and REST endpoints returned 429 for hours | Stalled research | Use `wiki_fetch.py` (plain `/wiki/` pages, 1.5 s apart, back-off) |
| A search for "Zazzau" silently landed on the Zaria article; "Awori" was a disambiguation page | Wrong source nearly cited | Check the `SOURCE:` line and the `REDIRECTED` note before citing |
| A news headline ("LASU reduces fees") was about a different university in the body | Nearly published a false fee | Read the body, not the headline; the fact must be in the text |
| Local test pages showed no profile: stale `.next/cache/fetch-cache`, API URL defaulting to `localhost:5001`, proxy not set | Hours lost | Use section 10's exact local-run recipe, or measure the live site |
| Measured right after deploy: the first request returned the old cached page (revalidate 300 s) | Wrong "after" numbers | Measure twice, a few minutes apart; trust the second |
| Importing the spreadsheet builder re-ran it and overwrote the xlsx with zeros | Corrupt report | Measuring tools have no side effects (`measure_pages.py`) |
| Section ids drifted (`hostels`, `student-life`, `campus-life`, `namesake`) | Inconsistent pages, hard to validate | Fixed ids per kind (section 6); the validator enforces them |
| Indexability was decided only from the old short fields, so a rich profile could still be `noindex` | Rich pages hidden from Google | Fixed: a profile of 600+ words makes the page indexable (frontend and backend share the rule) |
| GitHub Actions blocked by a billing lock, so CI never ran | No test signal | CI runs on CircleCI (`.circleci/config.yml`) |
| Two institutions in the same city (NOUN and the University of Abuja) | Risk of duplicate location text | Give each a different angle (one on the city, one on its district and peoples) |
| Some sites block fetching (section 5.3) | Repeated failed attempts | Check the blocked list first and go straight to alternatives |
| News and blog pages print TODAY's date in the page header (for example "Monday, November 30, 2026"), so an old article looks new | Nearly dated a 2022 appointment as current | Trust only dates written in the article text, and use a dated source for any "current" head |
| "Remo" fetched a drum company, "Zazzau" landed on Zaria, "Akungba-Akoko" redirected to Akungba | Wrong place nearly cited | Open the `SOURCE:` URL and read the first paragraph before using a fetched page |
| Wikipedia contradicts itself (birth years, the year a state was split, campus areas of 871 vs 671 hectares, a VC's dates) | Risk of stating one version as fact | State both versions and attribute them, or leave the detail out |
| Wikipedia's "present Vice-Chancellor" was stale or wrongly spelled (ATBU dates, Babcock, COOU "acting") | Wrong head on a page | Take the head from a dated 2026 report or the university's own page, and say when the date is unverified |
| The institution's own site failed TLS verification (ADSU) | Could not read faculties or the VC date | Do not bypass certificate checks; use COPSUN, uniRank or news pages, and mark unread points as unverified |
| Third-party admission pages disagree on cut-offs and dates (ESUT, KASU) | Risk of quoting a wrong cut-off | Prefer the page that reproduces the university's signed notice (Registrar's name, portal URL) and say which source it is |
| A Wikidata enrolment figure matched the wrong university (a 17,000 figure that belonged to Otuoke was attached to Federal University Birnin Kebbi) | Nearly published another university's enrolment | Open the Wikidata entity and check its label before using any figure; if no figure is dated and verified, leave enrolment out |
| Wikipedia contradicts itself inside one article (Iwo and Kafin Hausa/Jahun statistics, OOU founding dates, Imota area 0.828 vs 502 km2, Offa population 88,975 vs 166,112, Kwara population estimates) | Risk of stating one of two figures as fact | State both with attribution, or leave the figure out |
| Wikipedia "Chancellor" and "Vice-Chancellor" lines went stale (Bingham's Chancellor and Pro-Chancellor swapped; BIU named two different VCs in one article) | Wrong head on a page | Read the 2026 convocation or news report for the office-holders and say which source is dated |
| An undated Tribune page announcing a new VC (Adeleke) conflicted with 2026 reports naming another | Nearly named the wrong head | An undated page is not a head source; use a dated report and describe the undated one as unresolved |
| A news site's anniversary report showed "1 year ago" when read in December 2026 | Could not date the page | Use relative dates only to say a page is undated; do not cite them for a head |
| `Sokoto` on Wikipedia redirects to `Sokoto State` | The city article was never fetched | Fetch `Sokoto (city)` explicitly and check the first paragraph |
| `wiki_fetch.py --out DIR` writes to `DIR/wiki/`; passing a `wiki` folder created `wiki/wiki/` | Files not found | Pass the research directory, not its `wiki` folder |
| A new university's Wikipedia article reads generically ("typically", "is expected to") and lists faculties that official sources do not | Risk of presenting aspirations as facts | Attribute every passage, say it reads as a general description, and flag it as unconfirmed |
| Wikipedia's `University of Africa` redirects to Africa University (Zimbabwe); `Ave Maria University` is the Florida university | Nearly cited another country's institution | Check the `SOURCE:` URL and first paragraph; use the exact Wikipedia title (for example `University of Africa, Toru-Orua`) or a Nigerian source, and say in the profile when a name is easily confused |
| Two MySchoolGist "Post-UTME form" URLs (University of Mkar, University of Africa Toru-Orua) returned the FUSTECH Epe article under a different slug | Nearly used another university's admission details | Open the fetched file's `TITLE:` line; if it names another institution, discard the page and find a Mkar- or UAT-specific source |
| The official website of a new private university was a template page or a JavaScript-rendered shell (Ave Maria About page; Baze and Oduduwa returned no text) | No readable facts | Do not use template or placeholder text; fall back to dated news and the NUC, and mark unread points as unverified |
| An undated NASU/union page named a Vice-Chancellor but referred to an event in September 2025 | Head could not be confirmed as current | Say the name was reported in a stated period and recommend checking the university's website; do not call the person current |
| A university's leadership was in the news (Tansian: expired tenure, an acting VC who died hours after being sworn in, a disputed registrar and chancellor) | Risk of taking sides or naming a head that no longer exists | State only dated facts, attribute university notices, give both versions of disputed titles, name no head and do not speculate on causes |
| Wikipedia's Vice-Chancellor table for Gregory University listed 2023-present, contradicted by 2024 and 2026 reports | Wrong head | Use the dated news reports and call the Wikipedia list stale |
| Search-result summaries (WebSearch) looked like facts but were not page text | Risk of citing a summary | Re-fetch the page and read it before citing; the summary only finds the URL |
| Heads in the database were stale for 7 of 20 universities in batch 10 (246, 291, 350, 375, 377, 502, 509) | Wrong head beside a correct profile | Always compare the row's head with a dated 2026 source and propose the row change with a backup first |
| The directory name differed from the official one (365 renamed, 503 spelled "Emanuel") | Loader refused the name; page text said "our directory" | Rename the row with owner approval, keep the slug, use "New Name (formerly Old Name)", and write profile text in neutral wording so it stays true after the row change |
| A polytechnic-to-university upgrade with no official site (513 MAUSTECH) | Could not confirm operating status | Cite the law and NUC dates only, say the status and head are unconfirmed, and name the sources found |
| "Mubi", "Ondo, Nigeria" and "Ika, Nigeria" resolved to the wrong or a disambiguation Wikipedia page | Wrong place nearly cited | Use "Mubi (town)" and "Ondo City"; "Ika, Nigeria" is the Akwa Ibom Ika, not the Delta one; read the first paragraph |
| A postal code was read as a population figure | Absurd figure | Check units and labels in an infobox row before quoting a number |
| Government pages (ekitistate.gov.ng) carried injected spam links | Risk of copying or linking spam | Use only the article text and never reproduce or link the injected links |
| An official site was HTTP 522 or timed out (bouesti.edu.ng) | No official facts | Do not bypass; use dated news, and say the official site could not be read |
| An official site was an AI template with placeholder phone numbers and counters (498 AKUM) | Placeholder facts nearly used | Ignore counters and contacts on template sites; use the dated press or NUC instead |

---

## 4. Choosing what to upgrade next

1. **Pick by demand, in batches of 5–10.** Order candidates by enrolment (Wikidata `P2196`), then by how often people search for them (Search Console impressions, when available). This query lists verified records without a profile:
   ```sql
   SELECT id, name, state, city, institution_category, student_count
   FROM schools
   WHERE verification_status = 'verified' AND profile IS NULL
   ORDER BY student_count DESC NULLS LAST, name
   LIMIT 30;
   ```
2. **Record the "before" numbers** with `measure_pages.py` and keep them for the report.
3. **Pick the `kind`:** `university`, `polytechnic`, `college` (colleges of education and similar) or `school` (secondary).

---

## 5. Research

### 5.1 Set up

```bash
R=/path/outside/repo/research          # e.g. the session scratchpad
mkdir -p "$R"
python3 -I tools/content/wiki_fetch.py --out "$R" "University of Ilorin" "Ilorin" "Ilorin Emirate" "Kwara State"
python3 -I tools/content/page_fetch.py --out "$R" vc_notice https://... admission_2026 https://...
python3 -I tools/content/excerpt.py "$R/wiki/Ilorin.txt" "LEAD|^History|Economy" 1500
```

Read excerpts, not whole articles. Each excerpt line is prefixed with its section, which makes the fact-check easy.

### 5.1a Wikipedia and Wikidata are research leads, never public sources (rule from 13 Dec 2026)

Public pages must not name, quote or link Wikipedia or Wikidata, and must not say that information was "reported by Wikipedia". NigerianDirectory presents independently verified entries, not a second copy of another site. So:

1. Use Wikipedia only to find leads (names, dates, places, links to references). Every fact that reaches a page is confirmed against an official or primary source: the institution's own site and notices, the NUC, JAMB, official publications, or a dated report in a credible news outlet. Cite that source, not the lead.
2. If a fact is supported only by Wikipedia/Wikidata, **leave it out**. Do not soften it with "reportedly" and do not keep it unsourced.
3. Write in our own editorial voice. Never rearrange or lightly paraphrase a Wikipedia paragraph: Wikipedia text is licensed CC BY-SA (attribution and share-alike), so close adaptation without compliance is a licence problem as well as a quality problem. Facts are free; sentences are not. Before loading a batch run `tools/recovery/wikipedia_overlap.py` on the saved research pages: no paragraph may share a run of 12 or more words with a source page, except proper-name lists and quoted official titles.
4. Each section ends with real sources, shown under a "References and official sources" list that links only to the specific page that supports the statement (not a homepage when a precise page exists).
5. Alumni, enrolment and history rows below that name Wikipedia as an "acceptable" source are now **leads only**: find the institution's alumni page or a news profile, or drop the entry.
6. `validate_profile.py` enforces this: a new profile that mentions Wikipedia or Wikidata in public text or source links fails. Profiles loaded earlier are listed in `documents/recovery/wikipedia_baseline.txt` and only warn until cleaned; remove an id from that file in the same PR that cleans the profile. `tools/recovery/wikipedia_audit.py` ranks the remaining profiles (sections whose only sources are Wikipedia need the most work).

### 5.2 Source ladder: what to trust for which fact

| Fact | Best source | Acceptable | Avoid |
|---|---|---|---|
| Current head, appointment date | Institution's own notice; Federal Ministry of Information; NUC | Premium Times, Punch, The Guardian (NG), BusinessDay, Leadership, Daily Trust, TheCable | Blogs without a date; Wikipedia infobox (often out of date) |
| Admission dates, cut-offs, screening fee | Institution's portal notice; JAMB | Education news sites that reproduce the notice with its date (e.g. MySchoolGist, Nigeria Startup Act); corroborate if possible | Undated "requirements" pages, prior sessions presented as current |
| Fees | Official fee schedule or portal notice | Named news report quoting the institution | Fee "estimates" pages; anything without session/year |
| History, founding, past heads, schools/faculties | Institution "About/History" page | NUC, official publications, dated credible news reports (Wikipedia is a lead only, see 5.1a) | Uncited listicles |
| Notable alumni | Institution's alumni page | News profiles that state the person studied there | Names from memory |
| Location history and geography | Official state government pages, institutional histories, dated news archives (Wikipedia articles are leads only) | Official state government pages | Tourism blogs |
| Enrolment numbers | The institution's own figures; NUC or JAMB statistics with the year (Wikidata `P2196` is a lead only) | A dated news report quoting the institution | Undated claims |
| Rankings | The ranking publisher's page (THE, uniRank, Webometrics) with the year | News report of the ranking | "Top university" claims with no publisher |

### 5.3 Known blocked or unreliable sources (go straight to alternatives)

- `myschoolnews.ng`: connection reset.
- `unical.edu.ng`: 403/409.
- `vanguardngr.com`: 403.
- `unijos.edu.ng`: certificate error.
- Wikipedia's REST and action APIs: 429. Use `wiki_fetch.py` instead.
- Guardian (NG) URLs with non-ASCII characters: `page_fetch.py` fails; find another source.
- `myschoolnews.ng` was intermittent: it failed in one batch and worked in the next, so retry once before giving up.
- `adsu.edu.ng`: certificate host-name mismatch (and connection resets earlier). Do not disable verification.
- `acu.edu.ng` and `vanguardngr.com`: 403. `uat.edu.ng` and `umm.edu.ng` (sometimes): 500/502 on first try, retry once. `en.wikipedia.org` returns 429 for some titles with commas; try the `wikiwand.com` copy or search results.
- `linkedin.com`: 999.
- Node scripts (IndexNow, Google tool) fail with `ENOTFOUND` behind a proxy; run them with `NODE_USE_ENV_PROXY=1`.
- `page_fetch.py --out DIR` writes to `DIR/pages/<key>.txt`; pass the research directory, not its `pages` folder, or the files land in `pages/pages/`.
- `nannews.ng`: use the address without the date path (`/fg-licenses-...`); the dated address returned 404.
- `vanguardngr.com` AMP and `?p=` addresses also return 403; use the search summary only to find another source.
- Aggregator pages (MySchoolGist, Myschool News, Legit.ng) are acceptable for admission notices and fee reports when they reproduce a signed university notice; say which source is quoted.

- **Batch 5 traps (templated and blocked university sites):**
  - Next.js or JavaScript shell sites return near-zero words (Ritman). Some are an unfinished template: the NDU homepage still shows placeholder text such as "University of Excellence" and a `mailto:undefined` link. Treat template text as no source; use the dated news and publication pages instead.
  - `wesleyuni.edu.ng` returned 502 and `summituniversity.edu.ng` returned 403 through the proxy. Do not bypass; write "the university's site could not be read" and use Wikipedia and dated news.
  - `dui.edu.ng` returns 406 to plain `curl` and works with the browser-style user agent in `page_fetch.py`. Use `page_fetch.py` for it. Its home page lists the other pages' addresses in `href` attributes, which is the quickest way to find the fees, requirements and officers pages.
  - A `www` host can serve only the home page (Clifford): use the bare host. Official admin pages can sit on a subdomain (Evangel `official.`).
  - The Wikipedia article title can differ from the institution name (Evangel University, Okpoto). Search before concluding that the article is missing.
  - Infobox heads on Wikipedia are often stale (Obong, Ritman, Dominican "senior personnel"). Never use them for a current head. Use a university page dated within 12 months.
  - Heads can be disputed: Summit's extension notice and its vacancy advertisement disagree. Give both and say which is dated later.
  - Fee tables: parse them with a colspan-aware script and add the line items up. Dominican's "LS" Philosophy table prints a subtotal that exceeds its itemised lines by one fee; report the printed figure and flag the mismatch. Never copy bank account numbers.
  - `load_profiles.mjs` loads in one transaction. A single name mismatch (the message reads `id N is "<database name>", not "<file name>"`) rolls back all 20 profiles, so check the tail of the output for "profiles loaded" and then count loaded rows in the database.

- **Batch 6 traps (collisions, renames, bot checks):**
  - Wikipedia titles can land on a different institution: "Delta State University" is the Abraka university only via "Delta State University, Abraka", and "Madonna University" can resolve to the US Michigan college. Check the opening sentence of every saved article before using it.
  - Renamed and re-led institutions leave stale database rows. Kebbi State University of Science and Technology was renamed Abdullahi Fodio University of Science and Technology, Aliero, with an Acting Vice-Chancellor from 31 August 2026; Yobe State University and Kwararafa University have new heads. Record the stale row in `PROGRESS.md` as a proposed change, and still write the profile under the exact database name.
  - Wikipedia infobox heads are stale again (Kwararafa shows a different Vice-Chancellor from the news reports). Give both versions and the dated source.
  - Blocked or broken sites that must not be bypassed: `jabu.edu.ng` (reCAPTCHA), `kuw.edu.ng` (HTTP 500), `auk.edu.ng` (TLS failure), `blog.rnu.edu.ng` (HTTP 500), Pan-Atlantic (403), a Cloudflare challenge on Covenant files, Vanguard and `cdel.acu` (403). Say the site could not be read.
  - Scanned bulletins are not searchable text. Open the PDF page images with the Read tool; an image bulletin is readable that way. Cloudflare-challenged files are not.
  - Search-tool summaries contain errors (wrong heads, wrong dates). Use them only to find a page, then fetch and read the page. Undated news pages do not satisfy the 12-month head rule; say so in the profile.
  - A spam page at `intervention.ng` repeated university text with invented details. Treat it as untrusted.
  - `validate_profile.py` placeholder check is word-bounded (`\bTODO\b` and so on), so those words inside longer words no longer trip it.
  - Convocation and graduation notices often print a bank account number. Never reproduce it, even in a source title; state only that a payment is required.

- **Batch 7 traps (stale heads, naming, blocked or compromised sites):**
  - Check the host list before giving up on a blocked site. Landmark University's main site (`lmu.edu.ng`) fails TLS, but its admission brochure is readable on `v2admission.lmu.edu.ng` (a dated PDF). McPherson's `www.mcu.edu.ng` is a one-line redirect to `mcu.edu.ng/main`, which is fully readable. Never bypass a TLS failure; try the other official hosts.
  - Bot walls differ by client. `southwesternuniversity.edu.ng` serves a "Bot Verification" page to the fetch helper on inner pages, and the home page also carried hidden gambling-spam links in its footer (possible compromise). Use only what is readable, say the pages could not be read, and tell the owner. Do not retry with a different client to get round the wall.
  - Wikipedia's "Salem University" resolves to the West Virginia college; use "Salem University, Lokoja". Wikipedia articles for the new federal universities can carry invented material (the Ibadan article has an unrelated "digital archiving" paragraph), so use only passages that read as encyclopaedic and check them against the page.
  - Database heads are often the Chancellor, not the Vice-Chancellor (Southwestern University lists its Chancellor), or carry an old "(Ag.)" (Kwara State University). Record each as a proposed row change; do not edit rows without the owner's approval.
  - Official "leadership" pages disagree with official news. Glorious Vision University's Visitor and Pro-Chancellor pages name people who differ from its own November 2025 news. Report both versions and name no single holder.
  - Fee schedules as PDFs with a wide table (McPherson 2026/2027): do not read column headers by eye. Use `pdftotext -bbox` and match each value to its header by x-position, then check one column by adding its components. Printed totals may not equal the sum of components (Tech-U, 500 to 1,000 naira out); give the printed totals and say so.
  - A fee table row can have a blank tuition cell and a total equal to the common charges alone (McPherson Religion and Peace Studies); report it as printed and tell the reader to confirm.
  - Template placeholder text sits on real sites ("Kingster University" lorem ipsum on Tech-U University Life and on GVU programme pages). Ignore it and never quote it.
  - Official sites that were JavaScript shells, 403 or 500 in this batch: `fud.edu.ng` (JS shell), `fuoye.edu.ng` (403), `nwu.edu.ng` deep pages (500), `api.nannews.ng` (500), and parts of `funai.edu.ng`. Say the site could not be read.
  - Brand or naming mismatches: Yusuf Maitama Sule University is now officially Northwest University, Kano; Federal University, Lafia is officially "Federal University of Lafia"; Kebbi's and Salem's years differ between the database and the official page. Write the profile under the exact database name and record the rename as a proposed change.

- **Batch 8 traps (JS-only sites, stale pages, conflicting official numbers):**
  - Read WordPress sites through their REST API (`/wp-json/wp/v2/posts` and `/pages`, which `wpj.py` wraps). It returns the publication and last-modified dates, so a page that looks undated can be dated (Eko University's Principal Officers page was last modified in October 2026; its news posts carry exact dates). Prefer these dates over the page's own wording.
  - Some official sites are JavaScript shells (`pcu.edu.ng` returns a 600-byte React stub; `edouniversity.edu.ng` tuition tables render by script). A headless browser (the pre-installed Chromium via Playwright, through the session proxy) shows what any visitor sees and is fine for such sites. Read-only; never use it to get past a 403, TLS failure or bot wall. Animated counters (for example "0+ research centres") are not data. Collapse duplicate carousel lines before reading.
  - Fee tables can be images (read them with the Read tool) or PDFs (`pdftotext -layout`). Google Drive fee PDFs cannot be read; say so. Check one column by adding its components before quoting a total.
  - Name collisions on Wikipedia: "Hallmark University" is a Texas college; "Mowe" is a bird; "Ilara" is a disambiguation page; "Edo State University" carries a hatnote to Ambrose Alli University and redirects to "Edo University Iyamho"; "Ideato" is the Anglican diocese, not the local government area. Read the SOURCE line and first paragraph of every Wikipedia file before using it.
  - Placeholder or stale text on real sites: Kings University shows "Peaceland University, Enugu"; Legacy University lists placeholder staff and carries a suspicious external link; Spiritan University's 8th matriculation notice prints dummy phone numbers and a `sun.edu.ng` email, and its admissions page is headed 2026/2027 but refers to the 2024/2025 session and the 2025/2026 UTME. Quote none of it, and tell the reader to confirm the current session's rules.
  - Official numbers that conflict inside one site: Hallmark UTME 150 vs 160; POLAC 4 vs 5 years; Kings start Feb vs Mar 2016; ESUI CGPA 4.92 vs 4.93; KDU matriculation 29 Jan vs 5 Feb 2026; KOMU screening "closed 31 July" vs "1 June to 2 November open"; Eko UNIMED O Level sittings (one vs two), Direct Entry grade (14 points / Second Class Upper vs Second Class Lower) and nursing cut-off (180 vs 200). Give both versions, never pick one.
  - Official leadership pages lag the news. Spiritan University's Vice-Chancellor and Principal Officers pages still show the previous Vice-Chancellor after a 1 November 2026 change, and Wikipedia's KOMU infobox still shows the previous head. Name the head only from the newest dated item, and say the older pages differ.
  - Wikipedia population or area can disagree inside one article (Umunneochi 163,119 vs 163,928; Abia 6,320 vs 4,902 square kilometres; Anambra rank 14th vs 8th). Give both or leave the figure out.
  - Site faults seen: `statehouse.gov.ng` TLS failure; `kiu.edu.ng` intermittent HTTP 409; `edouniversity.edu.ng` about and programmes pages 503; `ojajauniversity.com.ng` 502; `www.ekounimed.edu.ng` 503 while the non-www host works; `spiritanuniversity.edu.ng/policies` 403; Vanguard 403. Christopher University's About page carries gambling spam. UNIMED's post-UTME page shows 2019 dates. Do not bypass any of these.
  - The validator blocks "citadel of learning" as puffery, so paraphrase vision and mission text; never copy "conducive", "world-class", "renowned", "prestigious" or "famous" even from a source.

- **Batch 10 traps (stale heads, renamed rows, down or template sites):**
  - Official sites that were down, template-only or JavaScript-rendered: `bouesti.edu.ng` (HTTP 522 or timeout), the AKUM site (placeholder phone, counters not used; an administration page names a different Vice-Chancellor), the 502 home-page counters (80+ departments, 12,000+ students, 8 faculties versus 9 listed). Say the site could not be read or was inconsistent.
  - `ekitistate.gov.ng` pages carry injected spam links. Take only the article text.
  - Heads: Awhefeada (246), Lafiaji-Okuneye (291), Tsafe (350), Lemchi (375), Popoola (377), Aghalino (502) and Eboh (509) replaced stale or "acting" entries; each was taken from a dated 2026 source.
  - Wikipedia's 7-faculty list for 509 is stale; the official site says 13 faculties.
  - The first live measurement after a load is stale because of the 300-second ISR cache; trust the second and third readings.

- **Batch 11 traps (name spellings, template sites, dated pages, row mismatches):**
  - Regulator and directory spell names differently: NUC "Abdulfatai" vs database "Abdulfattah", "Abdulsalami" vs "Abdulsalam", and a head written "Musa Inuwa Fodio" on the official page vs "Inuwa Musa-Fodio" in the row. Quote the official spelling and list the mismatch as a proposed row change.
  - Some official sites are unfinished templates that contain false-looking claims. Azman University's pages say "since 1884", "12 faculties", "over 120 countries", "over 200 student organisations", a "Fall term" and "letters of recommendation", none of which fit a university founded in 2023. Use only dated news, the programme pages, the governance pages and the official bulletin PDF, and say in the profile that the template pages were not used. The validator blocks "world-class" and "state-of-the-art" even inside a quoted claim, so describe such claims without quoting them.
  - Official bulletins and regulations are strong primary sources: Azman's June to August 2026 bulletin and Baba-Ahmed's 69-page Academic and Examinations Regulations (Senate approval 9 September 2026) gave dated office-holders, refund rules and programme lists. Download with `curl -L` (some hosts redirect to `www`), convert with `pdftotext -layout`, and keep PDFs in the research directory.
  - Scanned PDFs can be read with the Read tool (Atiba's NUC letter of 7 April 2026), and the address line of such a letter can differ from the university's real location. Report it and do not rely on it.
  - A fee page can show a figure with no period ("Tuition Fee" with no semester or session) and no date. Report the figure, say the period is not stated and send the reader to the Bursary. A line-length filter can hide fee numbers, so print short lines when a fee page looks empty.
  - Post dates and body dates can conflict: Azman's NUC review post is dated 3 April 2026 but describes a visit on 16 to 17 April 2026; Azione Verde's approval post shows 2023 while the approval was announced in August 2025; an Integral University post names a Thursday for a date that was a Friday. Report the conflict and do not choose silently. Check the weekday with a calendar before repeating a "day, date" pair.
  - Search-result and article pages show today's date in their chrome (ThisDay, Daily Trust, VON, Daybreak). Date an article from its URL path or its own text.
  - A Wikipedia title can hit a disambiguation page ("Kano" needs "Kano (city)"; "Ganmo" redirects to Ganmodoki), and some pages are missing ("Nasir Ado Bayero", "Sharada, Kano", "Kwall").
  - A university can contradict itself: Azione Verde's About page calls it a federal university while its other pages and the NUC say private. Report the conflict, use the NUC wording and propose no row change.
  - An inspection is not a licence (532), and an undated Guardian article cannot support a "current" claim.
  - Database city or state can differ from the official site (American Open University: row says Abeokuta, Ogun; its Global Campus is in Ibadan, Oyo). Changing a row's city or state changes the URL, so only the owner decides.
  - Do not reproduce phone numbers from notices, bank details from fee schedules, or names of students from admission or results lists.
  - Search-engine summaries gave wrong or partial facts again (Azione Verde, the 443 marquee). Use them only to find pages.

Add to this list whenever a site blocks you.

### 5.4 Research checklist per institution (tick every line)

- [ ] Current official name, plus any renaming (and whether it is final: a renaming that still needs an Act amendment is *announced*, not done)
- [ ] Current head: full name, title, start date, who appointed them, predecessor
- [ ] Founding: date, law or decree, founders, first intake
- [ ] Faculties/schools and programmes
- [ ] Current session admission notice: dates, cut-offs, O'Level and Direct Entry rules, age, fee
- [ ] Fees (or proof that none is published)
- [ ] Accommodation and facilities (only named ones)
- [ ] Alumni list source
- [ ] Location: town article, kingdom/people article, state article (at least two sources)
- [ ] Transport: airport, roads, rail

---

## 6. Writing the profile

Copy `documents/templates/profile.<kind>.json` to `backend/database/profiles/<id>.json` and replace every `<insert…>`; the validator fails while any remain. Set `id` (the `schools.id`) and `name` (the loader checks it matches the row), plus `kind` and `updated`.

### 6.1 Required sections (fixed ids, in this order)

| # | University | Polytechnic | College | Secondary school | Target words |
|---|---|---|---|---|---|
| 1 | `overview` | `overview` | `overview` | `overview` | 130–200 |
| 2 | `history` | `history` | `history` | `history` | 250–400 |
| 3 | `faculties` (items) | `schools-and-programmes` | `schools-and-programmes` | `academics` | 150–300 |
| 4 | `admission` | `admission` | `admission` | `admission` | 150–250 |
| 5 | `fees` | `fees` | `fees` | `fees` | 40–120 |
| 6 | `campus-life` | `campus-life` | `campus-life` | `boarding-and-campus-life` | 80–200 |
| 7 | `alumni` (items) | `alumni` | `alumni` | `alumni` | 100–250 |
| 8 | `vice-chancellor` | `rector` | `provost` | `principal` | 150–250 |
| 9 | `location` | `location` | `location` | `location` | **650–900** (schools 450–700) |
| 10 | `getting-there` | `getting-there` | `getting-there` | `getting-there` | 60–120 |

Extra sections are allowed (for example a namesake). Add them after the required ones and use lowercase-hyphen ids.

### 6.2 How to write each section

- **Overview:** what the institution is, where it is, when it was founded, its size (with year and source), its motto (only if sourced) and its current head. Write it as the paragraph a search engine would quote.
- **History:** chronological. Founding instrument and date, first intake, name changes, campus moves, milestones, and the list of past heads with years.
- **Faculties / programmes:** one intro sentence, then `items` with `{name, detail}` per faculty or school. Add a line telling readers to confirm on the official portal.
- **Admission:** name the session and the notice date ("The Registrar's notice of 22 May 2026…"). Give the cut-offs (general and course-specific), O'Level rules, Direct Entry, the age rule, the fee and the deadlines. Past dates stay in the past tense.
- **Fees:** sourced figures with the session and student category, or the explicit "could not verify" sentence (rule 3).
- **Campus life:** name halls and facilities only if a source names them. Say what could not be verified.
- **Alumni:** `items` with one sourced line per person and the role they are known for. Never use "current" for roles; write "served as" unless a dated source confirms the role is current. If no reliable list exists, say so (the validator still requires the section).
- **Head of institution:** appointment date, appointing body, predecessor, field, education, earlier posts and notable work. Attribute any praise.
- **Location (the biggest word gain, written as local history):** go oldest to newest. Archaeology and earliest settlement; the founding tradition (attributed); the kingdom or empire and its rulers; the slave trade or trans-Saharan trade where relevant; colonial conquest and administration (with dates); provincial and state creation; the civil war where relevant; traditional rulers and festivals; economy, climate, landmarks, food and sport; and the population with its census year. Use at least two sources: the town, plus the kingdom/people or the state. Write a fresh section for every page. If two institutions share a city, give each a different angle.
- **Getting there:** airport name, distance and routes (say "as of <year>" when the source does), the main highways, rail only if operating, and where the campus sits relative to the town. No fares and no bus routes unless sourced.

### 6.3 FAQs: 10–16 questions people actually type into Google

Rules:

- Every answer repeats a fact already stated and sourced in the sections.
- No new facts in FAQs.
- Answers are 15–60 words and direct. Lead with the answer ("150 for…").
- Questions end with "?" and use the short name people search for (UNILAG, FUTO, OAU).
- If the honest answer is "not published", say so.

Question bank (pick those your sources can answer):

- **University / polytechnic / college:**
  - What is the <SHORT> cut-off mark for <session>?
  - Can I apply if <SHORT> was not my first choice?
  - How much is the <SHORT> Post-UTME form?
  - Does <SHORT> write a Post-UTME exam?
  - What are the O'Level requirements?
  - What is the minimum age?
  - Does <SHORT> offer Medicine / Law / Nursing / Engineering?
  - Who is the Vice-Chancellor (Rector/Provost)?
  - How much are school fees?
  - Does <SHORT> have hostels?
  - Where exactly is <SHORT> located?
  - When was it founded?
  - Is it federal, state or private?
  - Can I get in through Direct Entry or JUPEB?
  - How do I get to <SHORT>?
  - Who are its famous alumni?
  - Has it been renamed?
- **Secondary school:**
  - How do I get admission into <SCHOOL>? Is there an entrance exam?
  - Is it boarding or day?
  - Is it a boys', girls' or mixed school?
  - How much are the fees?
  - What curriculum does it use (WAEC/NECO/IGCSE)?
  - Who is the principal?
  - When was it founded, and by whom?
  - Who are its famous old students?
  - Where is it located?
  - How do I get there?

### 6.4 Wording patterns

- Fact with a date: "As of 2026, …"; "The 2006 census counted …".
- Attributed: "According to oral tradition, …"; "Wikipedia reports …"; "The university says …".
- Unverified: "We could not verify … from a reliable published source, so we do not list them. Check <official channel>."
- Past roles: "served as …" (not "is").
- Renaming: "now officially renamed X" only when final; otherwise "a renaming to X was announced in <month year> but requires …".

---

## 7. Fact-check pass (before loading; never skip)

Read the finished profile sentence by sentence, with the excerpts beside it. For each sentence:

1. Find it in a fetched source: same number, same date, same name, same spelling.
2. If it isn't there, delete it or rewrite it to what the source says.
3. Check that every section's sources list contains every page you used for it.
4. Check for conflicting dates across your sources (rule 5) and across the page itself (for example the overview and the history giving different founding years).
5. Check that "current" claims have a source dated within 12 months.
6. Check that FAQ answers contain nothing that isn't in the sections.

Typical catches from the first batch:

- Hall names that weren't in any fetched page.
- A civil-war division called "3rd Marine Commando" when the source said "3rd Naval Division".
- "Retirement destination" when the source said "holiday spot".
- "Federal Government's School for the Gifted" when the source said "a School for the Gifted".
- A soup name taken from the wrong list.

---

## 8. Validate, load, update the row

```bash
python3 -I tools/content/validate_profile.py backend/database/profiles/<id>.json      # must print "pass"
DATABASE_URL_FILE=<file with the Neon URL> node tools/content/load_profiles.mjs --dry-run backend/database/profiles/<id>.json
DATABASE_URL_FILE=<file with the Neon URL> node tools/content/load_profiles.mjs backend/database/profiles/<id>.json
```

- The loader updates all files in **one transaction**. It checks that each `id` exists and that the row's name matches the file's `name`, and fails if any row isn't updated. It also bumps `updated_at`, which moves the sitemap `lastmod`.
- Behind the session proxy, prefix the commands with `NODE_USE_ENV_PROXY=1`.
- **Row fields:** if research found a new name or a new head, update `schools.name` and `principal_name` too. Get the owner's approval first: this is a production change that touches visible titles. Keep the URL slug unchanged so existing indexing isn't lost. For a renamed institution, put the old name in brackets: "Yakubu Gowon University (formerly University of Abuja)". Back up the old values to a file before the UPDATE.

---

## 9. Publish

1. Commit `backend/database/profiles/<id>.json` (the repository copy is the source of truth) on the working branch.
2. Open a PR. CircleCI runs these jobs:
   - backend tests (including the indexability rule)
   - frontend lint, type-check and build
   - crawler tests
   - **`content-check`**, the validator over every profile file
   - Docker builds
3. Merge only when CI is green **and** the owner says "merge".
4. Vercel deploys `main` automatically. CircleCI's `smoke-test` checks the live site afterwards.

Profile text is stored in the database, so it shows on the live site as soon as it is loaded (within about 5 minutes of cache). Code changes, such as a new kind's page rendering, need the merge.

---

## 10. Verify live, then request re-indexing

```bash
printf '%s\n' https://www.nigeriandirectory.com.ng/education/universities/<state>/<city>/<slug>/ > urls.txt
python3 -I tools/content/measure_pages.py --file urls.txt     # run twice, a few minutes apart
tools/content/request_reindex.sh urls.txt                     # IndexNow, then Google (API if a key is set)
node tools/content/google_index.mjs inspect --file urls.txt    # a few days later: is each page indexed?
```

- Every page must show `200`, words at or above the bar, `faqpage yes` and no `NOINDEX`.
- **Google, from the session (`tools/content/google_index.mjs`).** This needs a service-account key; see the one-time setup below. The `all` step run by `request_reindex.sh` does three things:
  1. It sends an Indexing API `URL_UPDATED` notice for each URL. Google documents that API only for job-posting and livestream pages; for other pages it is a nudge that may be ignored, with a 200/day default quota.
  2. It resubmits `sitemap.xml` through the Search Console API. This is the supported signal, and the loader already moved `lastmod`.
  3. It runs the URL Inspection API to print each page's real state: verdict, coverage, last crawl, robots and fetch result.

  Re-run `inspect` a few days later and record the result in the batch report. A page reported as "Crawled – currently not indexed" or "Discovered – currently not indexed" needs more original content or more internal links, not more submissions.
- **Google, by hand (still the strongest single request):** in Search Console, use URL inspection, then **Request indexing**. This step has no API. There is a daily quota, so do the most important pages first.
- **One-time Google setup (owner):**
  1. In Google Cloud, create a project and enable **Google Search Console API** and **Web Search Indexing API**.
  2. Create a service account and a JSON key.
  3. In Search Console, under Settings, then Users and permissions, add the service account's email as an **Owner** of the property.
  4. Put the key in the cloud environment as the environment variable `GOOGLE_SERVICE_ACCOUNT_JSON`. The raw JSON or its base64 both work. Never paste it into chat.
  5. If the property is a URL-prefix one, also set `GSC_SITE` (for example `https://www.nigeriandirectory.com.ng/`). The default is `sc-domain:nigeriandirectory.com.ng`.
  6. Test with `node tools/content/google_index.mjs check`.
- **Local preview (only if needed before loading):**
  ```bash
  cd frontend && rm -rf .next/cache/fetch-cache
  NEXT_PUBLIC_API_URL=https://nigeriandirectory-api.vercel.app/api npx next dev -p 3000
  ```
  Behind the proxy, `source` the proxy environment first, and measure with `--base http://localhost:3000`, with `NO_PROXY='*'` set for the measuring command only.

---

## 11. Report to the owner (every batch)

Send one table with these columns:

- institution
- words before → after (live)
- FAQs
- location words
- what could not be verified (fees, hostels, alumni, head)
- changes found that need a row update (name, head)

Also report:

- the PR link and the CircleCI result
- re-indexing done: IndexNow, plus the Google list to submit
- anything blocked (sites, missing sources)

---

## 12. Adding a new niche (beyond schools)

1. **Define the kind:** list its 8–12 required sections in the same pattern (overview, history, what-it-offers, how-to-use/admission, prices, facilities, people, leadership, `location`, `getting-there`).
2. **Encode it:**
   - add the kind to `REQUIRED` and `FLOORS` in `tools/content/validate_profile.py`
   - add `documents/templates/profile.<kind>.json`
   - add a row to the table in section 6.1
3. **Render it:** the page for that record type must use `InstitutionProfile` and `faqJsonLd` (see the university and school detail pages) and include the profile in the indexability rule (`frontend/src/lib/content-quality.ts` and `backend/src/utils/contentQuality.js` already count `profile`). The sitemap query must also select `profile`.
4. **Write a source ladder** for the niche (section 5.2) before researching. Decide which sources count as authoritative for each kind of fact.
5. **Run one pilot page through every step,** measure it live, then batch.

---

## 13. File map

| Path | What it is |
|---|---|
| `documents/CONTENT_PLAYBOOK.md` | This method |
| `documents/templates/profile.<kind>.json` | Starting skeletons (fail validation until filled) |
| `backend/database/profiles/<id>.json` | Profile source files (`id`, `kind`, `name`, `updated`, `sections`, `faqs`) |
| `backend/database/migrations/011_add_profile.sql` | The `schools.profile jsonb` column |
| `frontend/src/components/content/InstitutionProfile.tsx` | Renders sections, sources, FAQs and FAQPage JSON-LD |
| `frontend/src/lib/content-quality.ts`, `backend/src/utils/contentQuality.js` | Indexability rule (600+ profile words means indexable) |
| `tools/content/wiki_fetch.py`, `page_fetch.py`, `excerpt.py` | Research |
| `tools/content/validate_profile.py` | Rules check (CI job `content-check`) |
| `tools/content/load_profiles.mjs` | Safe, transactional load into the database |
| `tools/content/measure_pages.py` | Live word count, FAQPage, noindex |
| `tools/content/request_reindex.sh` | IndexNow submission, then Google via the API (or the manual checklist) |
| `tools/content/google_index.mjs` | Google: `check`, `sitemap`, `inspect`, `notify`, `all` (service-account key) |
| `.circleci/config.yml` | CI |
| `.claude/skills/rich-page-upgrade/SKILL.md` | Instructions for Claude sessions to follow this playbook |

### Profile JSON shape

```json
{
  "id": 261,
  "kind": "university",
  "name": "Federal University of Technology, Owerri",
  "updated": "2026-11-30",
  "sections": [
    {
      "id": "history",
      "title": "History of FUTO",
      "paragraphs": ["…"],
      "items": [{ "name": "…", "detail": "…" }],
      "sources": [{ "title": "Wikipedia: Federal University of Technology Owerri", "url": "https://en.wikipedia.org/wiki/…" }]
    }
  ],
  "faqs": [{ "q": "What is the FUTO cut-off mark for 2026/2027?", "a": "The general minimum UTME score was 150…" }]
}
```

The database stores only `{updated, sections, faqs}`; `id`, `kind` and `name` stay in the file.

# Operation Backlinks: playbook

Written 9 December 2026. Applies to nigeriandirectory.com.ng.

## 1. Where we start

- A search for the domain finds no third-party page that links to or discusses the site (9 Dec 2026, one web search; it is not a link report). Treat the site as having close to no inbound links until Search Console says otherwise.
- Google's inspection of all 438 sitemap URLs on 9 Dec 2026 found 5 indexed, 252 "Crawled, currently not indexed", 169 unknown to Google and 10 "Discovered, currently not indexed". Pages Google has fetched and passed over point to weak site-level trust. Inbound links from real sites are the strongest signal we can add; more page content has not moved the count.
- To get the real number: Search Console, Links, "Top linking sites", Export; and Bing Webmaster Tools, "Inbound links". Save each export under `documents/backlinks/exports/` with the date. The Search Console API does not return the links report, so this is manual.

## 2. Rules (what we will not do)

Google's spam policies treat bought links, private blog networks, link exchanges, mass directory submissions and blog-comment links as link spam. On a site that Google is already declining to index, a manual action would be far worse than having no links. So:

- No buying or selling links, no "link packages", no PBNs.
- No mass submissions to low-quality directories. A handful of genuine, relevant listings is fine.
- No comment or forum drops that only exist to place a link. Join a conversation only when the page answers the question, and say who we are.
- Any paid placement carries `rel="sponsored"`.
- One personal message per site. No bulk mailing, and nothing is sent without the owner's go-ahead.

## 3. Tracks, in order of expected value

### Track A: the institutions themselves (162 targets ready)

`institution_outreach.csv` lists 162 institutions that have a website and one of our sourced profiles in the sitemap (47 federal, 41 state, 74 private; sorted federal first). The offer is real: a free, cited profile of their institution and a way to fix anything wrong.

1. Find the registry, public relations or ICT contact on the institution's own website. We hold no email addresses; do not guess them.
2. Send template A. Ask them to check the page and send corrections with a source. Do not ask for a link in the first message.
3. If they confirm or correct the page, ask once whether they would list it on their "about", "accreditation" or "directories" page.
4. Log it in the CSV: `contacted_on`, `their_reply`, `linked_back`.

Expect a low reply rate. Do 10 a week, federal universities first, and learn from the first 20 before scaling.

### Track B: pages people will cite

Links go to pages that are the best answer to a question. Candidates we can build from data we already hold, each with a stated "last checked" date and sources:

1. **Newly licensed universities, 2023 to 2026**: name, state, owner, licence date, source. Journalists and admission blogs look for this after each NUC announcement. Our batch 9 research (Tonnie Iredia University of Communication, Gerar, ASE, MKU, Minaret, Vision) is the start.
2. **Universities that changed name**: old name, new name, source. Many sites still use old names.
3. **Federal unity colleges by state, with boys, girls or mixed**: from the Ministry's lists, with the admission rules (60 per cent merit, 30 per cent state equality, 10 per cent exigency) and the 2026/2027 JSS1 process.
4. **2026/2027 fee schedules that universities have published**, with the source link for each.

Each needs its own page, a short method note and a dated source list. Do not publish a figure that is not sourced.

### Track C: alumni associations and parents' groups

Our research found active associations for some of our pages, for example FEGOCOMOSA (FGC Maiduguri) and the FGCI Alumni Association (FGC Ilorin). Old students share news about their school. A friendly note offering the page and inviting corrections (template B) reaches people who care about the page and who run their own sites and social groups.

### Track D: journalists and bloggers

Our News section cites published reports. Where we summarise a specific outlet's report, tell the outlet once, politely, with the link to the page (template C). Do not ask for a link. Check each Nigerian education outlet's own contributor or contact page before writing. A web search on 9 Dec 2026 confirmed no Nigerian admissions outlet as open to guest posts, so assume none until its own page says so.

### Track E: free profiles (low SEO value, needed for identity)

LinkedIn company page, X, Facebook, Instagram and YouTube accounts for the brand, each linking to the home page, plus Bing Places only if it applies. These links are mostly `nofollow`, but they help search engines connect the name to the site. Do not buy followers.

### Track F: communities (traffic, not rankings)

Nairaland's education section, relevant Facebook groups and Reddit's Nigeria communities. Answer a real question and link the one page that answers it. Say it is our site.

## 4. Message templates

**A. Institution**

> Subject: Please check the page for [Institution] on Nigerian Directory
>
> Hello, I run Nigerian Directory, an independent directory of Nigerian universities and schools. We published a profile of [Institution] using public sources, each cited on the page: [our page URL].
>
> If anything is wrong or out of date, such as the Vice-Chancellor, programmes or fee schedule, please reply with the correct detail and where it is published, and I will fix it. The page is free and we do not charge institutions for listings.
>
> Thank you, [name], Nigerian Directory

**B. Alumni association**

> Subject: A sourced page about [School], for old students
>
> Hello, Nigerian Directory has a profile of [School] built from published reports, including coverage of your association's events [cite which]. You may want to look it over and tell us what is missing or wrong: [our page URL]. Old students' corrections, with a source, are very welcome.

**C. Outlet we cited**

> Subject: We summarised your report on [topic]
>
> Hello, our News digest for [date] summarises your report "[headline]" and links to it: [our page URL]. We wanted you to know. If you would like a correction to how we described it, reply and we will change it.

## 5. What we can build on the site (needs go-ahead)

- A "For institutions" page with a short description, the claim and correction route, and an optional "Listed on Nigerian Directory" badge that links to the institution's profile. Institutions choose whether to place it; this is the usual route to earned links.
- A "Cite this page" line under each profile with the title, URL and last-checked date.
- The Track B pages.

## 6. Measuring

| Measure | Where | How often |
|---|---|---|
| Referring domains | Search Console Links; Bing Webmaster Tools | Weekly |
| Pages indexed | `google_index.mjs inspect --file` on the sitemap URLs | Every 2 to 3 weeks |
| Outreach log | `institution_outreach.csv` | Each send |

A realistic aim for the first 90 days is 10 to 20 referring domains from real, relevant sites. Judge success by whether the indexed count moves, not by the number of links.

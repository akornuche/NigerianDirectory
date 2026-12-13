"""Where do public profile pages mention or cite Wikipedia/Wikidata?

    python3 -I tools/recovery/wikipedia_audit.py > documents/recovery/wikipedia_audit.csv

Per profile: sentences naming Wikipedia/Wikidata in public text, Wikipedia
source links, sections whose ONLY sources are Wikipedia/Wikidata (facts that
need independent verification first), and the same counts for non-Wikipedia
sources. Sort the output by wiki_only_sections to plan the clean-up batches.
"""
import csv, glob, json, re, sys

WIKI = re.compile(r"wikipedia|wikidata", re.I)

def texts(d):
    for sec in d.get("sections", []):
        yield from sec.get("paragraphs", [])
        for i in sec.get("items", []):
            yield i.get("name", "")
            yield i.get("detail", "")
    for f in d.get("faqs", []):
        yield f.get("q", "")
        yield f.get("a", "")

rows = []
for f in sorted(glob.glob("backend/database/profiles/*.json")):
    d = json.load(open(f))
    secs = d.get("sections", [])
    srcs = [s for sec in secs for s in sec.get("sources", [])]
    wiki_src = [s for s in srcs if WIKI.search(s.get("url", "") + s.get("title", ""))]
    sentences = sum(len(re.findall(r"[^.]*(?:wikipedia|wikidata)[^.]*\.", t, re.I)) for t in texts(d))
    wiki_only = [sec.get("id") for sec in secs if sec.get("sources") and all(WIKI.search(s.get("url", "")) for s in sec["sources"])]
    rows.append({
        "id": d.get("id"), "kind": d.get("kind"), "name": d.get("name", ""),
        "sentences_naming_wikipedia": sentences,
        "wikipedia_source_links": len(wiki_src),
        "other_source_links": len(srcs) - len(wiki_src),
        "sections_total": len(secs),
        "sections_with_only_wikipedia_sources": len(wiki_only),
        "wiki_only_section_ids": " ".join(x for x in wiki_only if x),
    })
rows.sort(key=lambda r: (-r["sections_with_only_wikipedia_sources"], -r["sentences_naming_wikipedia"]))
w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)

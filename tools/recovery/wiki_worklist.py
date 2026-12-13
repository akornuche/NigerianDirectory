"""Everything that must change in one profile before it is Wikipedia-clean.

    python3 -I tools/recovery/wiki_worklist.py ID [SAVED_WIKI_DIR ...]

Prints, per section: sentences that name Wikipedia/Wikidata, Wikipedia source
links, and (when saved wiki text is given) paragraphs whose longest run of
words shared with the saved pages is 10 or more.
"""
import glob, json, os, re, sys
K = 8
tok = lambda s: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())
WIKI = re.compile(r'wikipedia|wikidata', re.I)
d = json.load(open(f'backend/database/profiles/{sys.argv[1]}.json'))
corpus = set()
for root in sys.argv[2:]:
    for f in glob.glob(os.path.join(root, '**', '*.txt'), recursive=True):
        w = tok(open(f, errors='ignore').read())
        corpus |= {tuple(w[i:i + K]) for i in range(len(w) - K + 1)}

def runs(words):
    cov = [any(tuple(words[i:i + K]) in corpus for i in range(max(0, j - K + 1), min(j + 1, len(words) - K + 1))) for j in range(len(words))]
    best = cur = 0
    for c in cov:
        cur = cur + 1 if c else 0; best = max(best, cur)
    return best

print(f"== {d['id']} {d['name']}")
for s in d['sections']:
    print(f"\n-- {s['id']}  ({sum(len(p.split()) for p in s['paragraphs'])} words)")
    for sc in s.get('sources', []):
        print('   SRC', 'WIKI' if WIKI.search(sc['url']) else 'ok  ', sc['url'])
    for i, p in enumerate(s['paragraphs']):
        for sent in re.split(r'(?<=[.!?])\s+', p):
            if WIKI.search(sent): print(f'   [p{i}] NAMES-WIKI: {sent}')
        if corpus:
            r = runs(tok(p))
            if r >= 10: print(f'   [p{i}] RUN {r} words')
for i, f in enumerate(d.get('faqs', [])):
    t = f['q'] + ' ' + f['a']
    if WIKI.search(t): print(f'FAQ{i} NAMES-WIKI: {t}')
    elif corpus and runs(tok(f['a'])) >= 10: print(f'FAQ{i} RUN {runs(tok(f["a"]))}')

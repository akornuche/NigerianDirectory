"""How much of each profile repeats saved Wikipedia text word for word?

    python3 -I tools/recovery/wikipedia_overlap.py DIR_WITH_SAVED_WIKI_TEXT [DIR ...] > overlap.csv

Builds 8-word shingles from every .txt under the given directories (the pages
fetched during research), then for each profile paragraph and FAQ answer finds
the longest run of words that also appears in those pages. A run of 8+ words is
a repeated phrase; 12+ is close copying that must be rewritten. Only pages we
saved can be compared, so a clean result is evidence, not proof.
"""
import csv, glob, json, os, re, sys

K = 8
tok = lambda s: re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower())

def shingles(words):
    return {tuple(words[i:i + K]) for i in range(len(words) - K + 1)}

corpus = set()
for root in sys.argv[1:]:
    for f in glob.glob(os.path.join(root, '**', '*.txt'), recursive=True):
        corpus |= shingles(tok(open(f, errors='ignore').read()))

def longest_run(words):
    covered = [False] * len(words)
    for i in range(len(words) - K + 1):
        if tuple(words[i:i + K]) in corpus:
            for j in range(i, i + K):
                covered[j] = True
    best = cur = 0
    for c in covered:
        cur = cur + 1 if c else 0
        best = max(best, cur)
    return best, sum(covered)

def units(d):
    for sec in d.get('sections', []):
        for p in sec.get('paragraphs', []):
            yield p
        for it in sec.get('items', []):
            yield it.get('detail', '')
    for f in d.get('faqs', []):
        yield f.get('a', '')

w = csv.writer(sys.stdout)
w.writerow(['id', 'name', 'units', 'words', 'words_in_8gram_matches', 'pct_matched', 'longest_run', 'units_run_8plus', 'units_run_12plus', 'units_run_20plus'])
for f in sorted(glob.glob('backend/database/profiles/*.json')):
    d = json.load(open(f))
    n = tw = cov = b8 = b12 = b20 = longest = 0
    for u in units(d):
        ws = tok(u)
        if len(ws) < K:
            continue
        run, c = longest_run(ws)
        n += 1; tw += len(ws); cov += c; longest = max(longest, run)
        b8 += run >= 8; b12 += run >= 12; b20 += run >= 20
    w.writerow([d.get('id'), d.get('name', ''), n, tw, cov, round(100 * cov / max(tw, 1), 1), longest, b8, b12, b20])

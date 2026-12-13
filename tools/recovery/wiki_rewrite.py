#!/usr/bin/env python3
"""Rewrite sentences that name Wikipedia/Wikidata in profile body text and FAQs.

  extract ID [ID...]        print a worklist: every sentence or FAQ answer that names
                            Wikipedia/Wikidata, keyed so a rewrite can be applied
  apply EDITS.json          apply rewrites: {"ID": {"s": {old_sentence: new}, "f": {question: new_answer}}}
                            an empty new sentence deletes it; a FAQ whose answer is ""
                            is dropped. Each applied profile is removed from the baseline
                            only when it no longer names Wikipedia anywhere in text/FAQs.

Facts are kept and stated in our own words (playbook 5.1a); the article stays a
section source link. Run validate_profile.py afterwards.
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PROF = os.path.join(ROOT, 'backend', 'database', 'profiles')
BASE = os.path.join(ROOT, 'documents', 'recovery', 'wikipedia_baseline.txt')
WIKI = re.compile(r'wiki(pedia|data)', re.I)
# Follow-on attributions that pointed at a Wikipedia article ("The article says...").
REF = re.compile(r"\b(the (same )?article|its infobox|the infobox|(?<![\w,] )it says|it records|it adds|it notes|it describes|it lists|it gives|per the article)\b", re.I)
SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"\'‘“(₦0-9])')


def load(i):
    return json.load(open(os.path.join(PROF, f'{i}.json')))


def extract(ids):
    for i in ids:
        d = load(i)
        print(f'## {i} {d.get("name")}')
        for s in d['sections']:
            for p in s.get('paragraphs', []):
                for x in SPLIT.split(p):
                    if WIKI.search(x):
                        print(f'S[{s["id"]}] {x}')
                    elif REF.search(x):
                        print(f'R[{s["id"]}] {x}')
            for it in s.get('items', []):
                for k in ('name', 'detail'):
                    if WIKI.search(it.get(k) or ''):
                        print(f'I[{s["id"]}] {it.get(k)}')
        for f in d['faqs']:
            if WIKI.search(f['q'] + ' ' + f['a']) or REF.search(f['a']):
                print(f'F {f["q"]} => {f["a"]}')


def clean_text(t):
    t = re.sub(r'\s{2,}', ' ', t).strip()
    return t


def apply(path):
    edits = json.load(open(path))
    base = [l.strip() for l in open(BASE) if l.strip()]
    done = []
    for i, e in edits.items():
        d = load(i)
        missing = []
        for old, new in e.get('s', {}).items():
            hit = False
            for s in d['sections']:
                ps = []
                for p in s.get('paragraphs', []):
                    if old in p:
                        hit = True
                        p = clean_text(p.replace(old, new))
                    if p:
                        ps.append(p)
                s['paragraphs'] = ps
                for it in s.get('items', []):
                    for k in ('name', 'detail'):
                        if it.get(k) and old in it[k]:
                            hit = True
                            it[k] = clean_text(it[k].replace(old, new))
            if not hit:
                missing.append(old[:70])
        faqs = []
        fe = e.get('f', {})
        for f in d['faqs']:
            if f['q'] in fe:
                if fe[f['q']] == '':
                    continue
                f['a'] = fe[f['q']]
            faqs.append(f)
        unknown = set(fe) - {f['q'] for f in d['faqs']}
        d['faqs'] = faqs
        json.dump(d, open(os.path.join(PROF, f'{i}.json'), 'w'), ensure_ascii=False, indent=2)
        left = sum(len(WIKI.findall(t)) for s in d['sections'] for t in s.get('paragraphs', []) +
                   [it.get(k) or '' for it in s.get('items', []) for k in ('name', 'detail')])
        left += sum(len(WIKI.findall(f['q'] + ' ' + f['a'])) for f in d['faqs'])
        status = 'clean' if not left and not missing and not unknown else f'LEFT {left}'
        print(f'{i}: {status}', *(f'\n   missing: {m}' for m in missing), *(f'\n   unknown FAQ: {u[:60]}' for u in unknown))
        if status == 'clean':
            done.append(i)
    if os.environ.get('WIKI_NO_BASELINE'):
        return
    base = [b for b in base if b not in done]
    open(BASE, 'w').write('\n'.join(base) + '\n')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'extract':
        extract(sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == 'apply':
        apply(sys.argv[2])
    else:
        sys.exit(__doc__)

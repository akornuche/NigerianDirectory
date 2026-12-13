#!/usr/bin/env python3
"""Propose mechanical rewrites for the plain cases of Wikipedia attribution.

  wiki_auto.py OUT.json ID [ID...]

Handles only sentences whose whole job is to attribute a fact, e.g.
"Wikipedia says the town was founded in 1809." -> "The town was founded in 1809."
Sentences that weigh sources against each other (but, while, differ, stale,
conflict, out of date, infobox...) are left for a person to rewrite.
Writes an edits file for wiki_rewrite.py apply; review it before applying.
"""
import json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from wiki_rewrite import load, SPLIT, WIKI, REF

HARD = re.compile(r"\b(but|while|whereas|differ|differs|conflict|stale|out of date|older|infobox|we (could|did|have|repeat|treat|follow|do)|not (checked|verified|confirmed)|unverified|both|either|however|although|though|instead|disambiguation|no (separate )?article|list(s|ed)? (below|the following)|below|following)\b", re.I)
SRC = r"(?:wikipedia|wikidata|the (?:same )?article|the [A-Z][\w’' -]{1,40}? article|wikipedia['’]s (?:article|[\w\- ]{1,40}? article|summary|entry))"
# Verbs that take a clause ("says the town was..."). Verbs that can take a plain
# object ("records temperatures of...") qualify only with an explicit "that".
VERB = r"(?:says|adds|states|explains|writes|(?:notes|records|recounts|relates|observes) that)"
PATTERNS = [
    (re.compile(rf"^(?:{SRC}) {VERB},? (?:that,? )?(.+)$", re.I), r"\1"),
    (re.compile(rf"^(?:according to|per) {SRC},? (.+)$", re.I), r"\1"),
    (re.compile(rf"^(?:{SRC}) also {VERB},? (?:that )?(.+)$", re.I), r"\1"),
    (re.compile(rf"^(.+?),? (?:according to|per|says|notes) {SRC}([.!?])$", re.I), r"\1\2"),
    (re.compile(rf"^(.+?), (?:{SRC}) {VERB}, (.+)$", re.I), r"\1 \2"),
    (re.compile(rf"^(.+?), (?:according to|per) {SRC}, (.+)$", re.I), r"\1 \2"),
]


ARTICLE = re.compile(r"\b(the [A-Z][\w’' -]{1,40}? article|(?:the|this|that|its) article|infobox)", re.I)


def cap(t):
    return t[:1].upper() + t[1:]


def propose(x):
    if HARD.search(x):
        return None
    for rx, rep in PATTERNS:
        m = rx.match(x)
        if m:
            y = rx.sub(rep, x).strip()
            # The reporting verb is gone, so its trailing "that" clauses must go too,
            # unless another reporting verb in the sentence still governs them.
            if rx is PATTERNS[0][0] or rx is PATTERNS[2][0]:
                if re.search(r"\b(said|says|say|claims?|claimed|told|announced|stated|argued?|believed?|thought)\b", y):
                    return None
                y = re.sub(r",? and that ", lambda m: ', and ' if m.group(0).startswith(',') else ' and ', y)
                y = re.sub(r", that ", ", ", y)
            y = cap(y)
            # A second verb whose subject was the article ("..., and gives the
            # population as...") or a dangling relative clause means a person must rewrite it.
            if re.search(r"(,|,? and|\bwhich|\bwho) (also )?(gives|lists|names|calls|counts|puts|describes|records|notes|adds|says|places|traces|reports|mentions|cites|credits|dates|estimates)\b", y):
                return None
            if WIKI.search(y) or REF.search(y) or ARTICLE.search(y) or len(y.split()) < 5 or re.search(r"\bit (estimates|counts|puts|calls|lists|gives|names|says)\b", y) or re.search(r"\brecords that\b", y):
                return None
            if not re.search(r'[.!?]["”’)]?$', y):
                return None
            return y
    return None


def main(out, ids):
    edits, n, left = {}, 0, 0
    for i in ids:
        d = load(i)
        e = {'s': {}}
        texts = [p for s in d['sections'] for p in s.get('paragraphs', [])]
        for p in texts:
            for x in SPLIT.split(p):
                if WIKI.search(x) or REF.search(x) or ARTICLE.search(x):
                    y = propose(x)
                    if y:
                        e['s'][x] = y; n += 1
                    else:
                        left += 1
        for f in d['faqs']:
            if not (WIKI.search(f['a']) or REF.search(f['a'])):
                continue
            parts = SPLIT.split(f['a'])
            new, ok = [], True
            for x in parts:
                if WIKI.search(x) or REF.search(x):
                    y = propose(x)
                    if not y:
                        ok = False
                        break
                    new.append(y)
                else:
                    new.append(x)
            if ok:
                e.setdefault('f', {})[f['q']] = ' '.join(new); n += 1
            else:
                left += 1
        if e['s'] or e.get('f'):
            edits[i] = e
    json.dump(edits, open(out, 'w'), ensure_ascii=False, indent=1)
    print(f'{n} automatic rewrites proposed, {left} sentences left for hand rewriting')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])

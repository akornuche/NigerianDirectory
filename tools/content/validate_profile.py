"""Check long-form profile files before they are loaded or merged.

    python3 -I tools/content/validate_profile.py backend/database/profiles/*.json

Runs in CI (CircleCI job content-check). Exit 1 on any ERROR; WARN lines are
advice. The rules are the mechanical part of documents/CONTENT_PLAYBOOK.md:
they cannot prove a fact is true (the fact-check pass does that), but they
stop the failures we actually hit: missing sections, sections without
sources, too few FAQs, thin location history, puffery and placeholders.
"""
import json, os, re, sys
from datetime import date

# Public pages must not name or cite Wikipedia/Wikidata (owner decision, 13 Dec 2026):
# facts are verified against official sources (institution, NUC, JAMB, official notices,
# credible news archives) and written in our own voice. Wikipedia is a research lead only.
# Profiles loaded before this rule are listed in the baseline file and only WARN until
# they are re-verified and cleaned; every other profile must be clean.
WIKI = re.compile(r"wikipedia|wikidata", re.I)
BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                        'documents', 'recovery', 'wikipedia_baseline.txt')

def wikipedia_baseline():
    try:
        return {l.strip() for l in open(BASELINE) if l.strip() and not l.startswith('#')}
    except OSError:
        return set()

# Section ids each kind of page must have, in reading order. Keep in step with
# the section tables in documents/CONTENT_PLAYBOOK.md and the templates in
# documents/templates/.
REQUIRED = {
    'university':  ['overview', 'history', 'faculties', 'admission', 'fees', 'campus-life',
                    'alumni', 'vice-chancellor', 'location', 'getting-there'],
    'polytechnic': ['overview', 'history', 'schools-and-programmes', 'admission', 'fees', 'campus-life',
                    'alumni', 'rector', 'location', 'getting-there'],
    'college':     ['overview', 'history', 'schools-and-programmes', 'admission', 'fees', 'campus-life',
                    'alumni', 'provost', 'location', 'getting-there'],
    'school':      ['overview', 'history', 'academics', 'admission', 'fees', 'boarding-and-campus-life',
                    'alumni', 'principal', 'location', 'getting-there'],
}
# Minimum words: (whole profile incl. FAQs, location section, history section)
FLOORS = {
    'university':  (1500, 120, 150),
    'polytechnic': (1400, 120, 150),
    'college':     (1400, 120, 150),
    'school':      (1200, 100, 120),
}
MIN_FAQS, MAX_FAQS = 10, 20
PUFFERY = re.compile(
    r"\b(world[- ]class|renowned|prestigious|top[- ]notch|state[- ]of[- ]the[- ]art|one of the best(?![-\w])|"
    r"highly reputable|conducive (learning )?environment|citadel of learning|second to none|unparalleled|"
    r"ivory tower)\b", re.I)
PLACEHOLDER = re.compile(r"\bTODO\b|\bTBD\b|\bXXX\b|lorem ipsum|\[citation|\?\?|<insert|\{\{", re.I)
SLUG = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')


def words(text):
    return len(str(text).split())


def section_words(s):
    return words(' '.join([*s.get('paragraphs', []), *[f"{i.get('name', '')} {i.get('detail', '')}" for i in s.get('items', [])]]))


def check(path):
    errors, warns = [], []
    try:
        d = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        return [f'not valid JSON: {e}'], []
    kind = d.get('kind', 'university')
    if kind not in REQUIRED:
        errors.append(f'unknown kind {kind!r} (use one of {", ".join(REQUIRED)})')
        kind = 'university'
    if not isinstance(d.get('id'), int):
        errors.append('"id" must be the schools.id integer')
    elif not path.rsplit('/', 1)[-1].startswith(f"{d['id']}."):
        errors.append(f'file name must be {d["id"]}.json')
    try:
        if date.fromisoformat(d.get('updated', '')) > date.today():
            errors.append('"updated" is in the future')
    except ValueError:
        errors.append('"updated" must be YYYY-MM-DD')

    sections = d.get('sections') or []
    ids = [s.get('id') for s in sections]
    for need in REQUIRED[kind]:
        if need not in ids:
            errors.append(f'missing section "{need}"')
    if len(ids) != len(set(ids)):
        errors.append('duplicate section ids')
    total = 0
    for s in sections:
        sid = s.get('id', '?')
        if not SLUG.match(str(sid)):
            errors.append(f'section id {sid!r} must be a lowercase-hyphen slug')
        if not s.get('title'):
            errors.append(f'[{sid}] has no title')
        if not s.get('paragraphs') and not s.get('items'):
            errors.append(f'[{sid}] has no paragraphs or items')
        srcs = s.get('sources') or []
        if not srcs:
            errors.append(f'[{sid}] has no sources: every section must cite where its facts came from')
        for src in srcs:
            u = str(src.get('url', ''))
            if not u.startswith(('https://', 'http://')):
                errors.append(f'[{sid}] source url {u!r} is not a web address')
            elif re.search(r'google\.[a-z.]+/search|Special:Search|bing\.com/search', u):
                errors.append(f'[{sid}] source {u} is a search page; cite the page the fact is on')
            if not src.get('title'):
                warns.append(f'[{sid}] source {u} has no title')
        texts = [*s.get('paragraphs', []), *[f"{i.get('name', '')} {i.get('detail', '')}" for i in s.get('items', [])]]
        for t in texts:
            if m := PUFFERY.search(t):
                errors.append(f'[{sid}] puffery "{m.group(0)}": state the sourced fact instead')
            if m := PLACEHOLDER.search(t):
                errors.append(f'[{sid}] placeholder "{m.group(0)}"')
        w = section_words(s)
        total += w
        if w < 30:
            warns.append(f'[{sid}] only {w} words')
    floor_total, floor_loc, floor_hist = FLOORS[kind]
    loc = next((s for s in sections if s.get('id') == 'location'), None)
    if loc and section_words(loc) < floor_loc:
        errors.append(f'location section has {section_words(loc)} words; minimum {floor_loc} (write only what independent sources support; never pad)')
    hist = next((s for s in sections if s.get('id') == 'history'), None)
    if hist and section_words(hist) < floor_hist:
        errors.append(f'history section has {section_words(hist)} words; minimum {floor_hist}')

    faqs = d.get('faqs') or []
    if not MIN_FAQS <= len(faqs) <= MAX_FAQS:
        errors.append(f'{len(faqs)} FAQs; need {MIN_FAQS}-{MAX_FAQS}')
    qs = set()
    for f in faqs:
        q, a = str(f.get('q', '')).strip(), str(f.get('a', '')).strip()
        if not q.endswith('?'):
            errors.append(f'FAQ question must end with "?": {q[:60]}')
        if not a:
            errors.append(f'FAQ has no answer: {q[:60]}')
        if q.lower() in qs:
            errors.append(f'duplicate FAQ: {q[:60]}')
        qs.add(q.lower())
        if words(a) > 90:
            warns.append(f'FAQ answer over 90 words (keep answers short and direct): {q[:50]}')
        if m := PUFFERY.search(a):
            errors.append(f'FAQ puffery "{m.group(0)}": {q[:50]}')
        total += words(q) + words(a)
    if total < floor_total:
        errors.append(f'{total} words in total; minimum {floor_total} for a {kind} (target 2,500+)')
    public = []
    for sec in d.get('sections', []):
        public += sec.get('paragraphs', [])
        for it in sec.get('items', []):
            public += [it.get('name', ''), it.get('detail', '')]
        for src in sec.get('sources', []):
            public += [src.get('title', ''), src.get('url', '')]
    for f in d.get('faqs', []):
        public += [f.get('q', ''), f.get('a', '')]
    hits = sum(len(WIKI.findall(t or '')) for t in public)
    if hits:
        msg = (f'{hits} mention(s) of Wikipedia/Wikidata in public text or source links: verify against '
               'official sources, rewrite in our own words, drop what cannot be verified')
        (warns if str(d.get('id')) in wikipedia_baseline() else errors).append(msg)
    return errors, warns


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        errors, warns = check(p)
        status = 'FAIL' if errors else 'ok  '
        print(f'{status} {p}')
        for e in errors:
            print(f'   ERROR {e}')
        for w in warns:
            print(f'   WARN  {w}')
        bad += bool(errors)
    print(f'{len(paths) - bad}/{len(paths)} profiles pass')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

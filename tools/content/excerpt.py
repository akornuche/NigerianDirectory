"""Print the readable paragraphs of a fetched article, optionally by section.

    python3 -I tools/content/excerpt.py <file.txt> "<heading regex>" [max_words]

  "."                      every section, from the lead
  "LEAD|^History"          the lead and History
  "Climate|Econom|Transp"  several sections

Each line is prefixed with its [section heading], so every sentence you use
can be traced to a section of a named source. Infobox debris, short lines and
reference sections are skipped. Read excerpts, not whole articles: it keeps
research fast and makes the fact-check pass possible.
"""
import re, sys


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    path, pattern = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
    cur, n = 'LEAD', 0
    for line in open(path, encoding='utf-8'):
        l = line.strip()
        if l.startswith('#'):
            cur = l.lstrip('#').strip()
            continue
        if len(l) < 90 or l.startswith('|') or 'wt"' in l or '{{' in l or '[[File:' in l:
            continue
        if re.search(r'reference|see also|external|^notes?$|citation|bibliograph|further', cur, re.I):
            continue
        if re.search(pattern, cur, re.I):
            w = len(l.split())
            if n + w > limit:
                break
            print(f'[{cur}] {l}')
            n += w
    return 0


if __name__ == '__main__':
    sys.exit(main())

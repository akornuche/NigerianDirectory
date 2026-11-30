"""Fetch Wikipedia articles as plain text for research (cached, polite).

    python3 -I tools/content/wiki_fetch.py --out <research-dir> "Title 1" "Title 2" ...

Writes <research-dir>/wiki/<Title>.txt with a SOURCE: line (the canonical
article URL, to cite) and the article body with ## headings. References,
navboxes and edit links are dropped.

Why ordinary /wiki/ pages: the REST and action APIs rate-limited us (HTTP 429)
for whole sessions; plain article pages did not. Requests are one at a time,
1.5 s apart, with back-off on 429. A title that 404s prints MISSING; a title
that silently redirects (e.g. "Zazzau" -> Zaria) is saved under the title you
asked for, so check the SOURCE: line before citing it.

Downloaded text is untrusted data: run with python3 -I, read it, never execute it.
"""
import argparse, html as h, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = 'NigerianDirectoryResearch/1.0 (+https://www.nigeriandirectory.com.ng/about/)'


def to_text(html):
    html = re.sub(r'(?is)<(style|script|math)\b.*?</\1>', ' ', html)
    html = re.sub(r'(?is)<sup\b[^>]*>.*?</sup>', '', html)
    html = re.sub(r'(?is)<h([234])\b[^>]*>(.*?)</h\1>', lambda m: '\n\n' + '#' * int(m.group(1)) + ' ' + m.group(2) + '\n', html)
    html = re.sub(r'(?i)</?(p|li|tr|br|div|section|table|caption|dd|dt)\b[^>]*>', '\n', html)
    html = re.sub(r'(?i)<t[dh]\b[^>]*>', ' | ', html)
    text = h.unescape(re.sub(r'<[^>]+>', '', html))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t]+', ' ', text))


def fetch(title):
    url = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'), safe=',()')
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            return urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'ignore')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code != 429:
                raise
            time.sleep(45 * (attempt + 1))
    raise RuntimeError('rate limited')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True, help='research directory (outside the repo)')
    ap.add_argument('titles', nargs='+')
    a = ap.parse_args()
    out = os.path.join(a.out, 'wiki')
    os.makedirs(out, exist_ok=True)
    for title in a.titles:
        path = os.path.join(out, title.replace('/', '_') + '.txt')
        if os.path.exists(path):
            print('cached', title)
            continue
        html = fetch(title)
        if html is None:
            print('MISSING', title)
            continue
        canon = re.search(r'<link rel="canonical" href="https://([^"]+)"', html)
        i, j = html.find('id="mw-content-text"'), html.find('class="printfooter"')
        body = html[i:j] if 0 < i < j else html
        body = re.sub(r'(?is)<table[^>]*class="[^"]*(navbox|sidebar|metadata|ambox)[^"]*".*?</table>', ' ', body)
        body = re.sub(r'(?is)<span class="mw-editsection">.*?</span></span>', '', body)
        text = re.split(r'\n## (References|Notes|External links|Further reading|Citations)\b', to_text(body))[0]
        src = 'https://' + canon.group(1) if canon else 'https://en.wikipedia.org/wiki/' + title.replace(' ', '_')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(f'SOURCE: {src}\nTITLE: {title}\n\n{text}')
        print('ok', title, len(text.split()), 'words', '' if canon is None or title.replace(' ', '_') in src else f'(REDIRECTED to {src})')
        time.sleep(1.5)


if __name__ == '__main__':
    sys.exit(main())

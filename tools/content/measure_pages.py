"""Measure what search engines actually see on published pages.

    python3 -I tools/content/measure_pages.py <url> [<url> ...]
    python3 -I tools/content/measure_pages.py --file urls.txt
    python3 -I tools/content/measure_pages.py --base http://localhost:3000 --file urls.txt   # local build

For each page: HTTP status, words of readable text inside <main> (navigation,
scripts and ad slots excluded; this is the number in the page-list
spreadsheet), whether FAQPage structured data is present, and whether the page
is noindex. Use it before and after every upgrade and report both numbers.

Caching gotcha: the live site serves cached pages for up to 5 minutes
(revalidate 300) and the first request after a change can still return the old
page. Measure twice, a few minutes apart, and trust the second reading.
"""
import argparse, re, sys, urllib.error, urllib.request
from html.parser import HTMLParser
from urllib.parse import urlparse


class MainText(HTMLParser):
    SKIP = {'script', 'style', 'nav', 'svg', 'noscript', 'template', 'ins'}
    VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'area', 'col', 'embed', 'track'}

    def __init__(self):
        super().__init__()
        self.in_main = self.skip = self.words = 0
        self.stack = []

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        a = dict(attrs)
        sk = tag in self.SKIP or 'adsbygoogle' in (a.get('class') or '') or (a.get('aria-hidden') == 'true' and tag != 'span')
        self.stack.append((tag, sk))
        self.in_main += tag == 'main'
        self.skip += sk

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        while self.stack:
            t, sk = self.stack.pop()
            self.skip -= sk
            self.in_main -= t == 'main'
            if t == tag:
                break

    def handle_data(self, data):
        if self.in_main and not self.skip:
            self.words += len(re.findall(r"[A-Za-z0-9À-ɏ][\w'’.-]*", data))


def count_words(html):
    p = MainText()
    p.feed(html)
    return p.words


def measure(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (page-measure)'})
        with urllib.request.urlopen(req, timeout=120) as r:
            html = r.read().decode('utf-8', 'ignore')
            return r.status, count_words(html), 'FAQPage' in html, bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', html))
    except urllib.error.HTTPError as e:
        return e.code, 0, False, False
    except Exception as e:
        return f'ERR {type(e).__name__}', 0, False, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('urls', nargs='*')
    ap.add_argument('--file')
    ap.add_argument('--base', help='replace each URL\'s scheme+host, e.g. http://localhost:3000')
    a = ap.parse_args()
    urls = list(a.urls)
    if a.file:
        urls += [l.strip() for l in open(a.file) if l.strip() and not l.startswith('#')]
    if not urls:
        ap.error('give URLs or --file')
    total = 0
    print('status\twords\tfaqpage\tnoindex\turl')
    for u in urls:
        if a.base:
            p = urlparse(u)
            u = a.base.rstrip('/') + p.path + (('?' + p.query) if p.query else '')
        st, w, faq, noidx = measure(u)
        total += w
        print(f'{st}\t{w}\t{"yes" if faq else "NO"}\t{"NOINDEX" if noidx else "-"}\t{u}')
    print(f'total words: {total}')


if __name__ == '__main__':
    sys.exit(main())

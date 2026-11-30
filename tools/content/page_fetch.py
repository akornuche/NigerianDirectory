"""Fetch web pages (news, official notices, PDFs) as plain text for research.

    python3 -I tools/content/page_fetch.py --out <research-dir> <key> <url> [<key> <url> ...]

Writes <research-dir>/pages/<key>.txt (SOURCE:, TITLE:, text) or <key>.pdf.
Convert PDFs with:  pdftotext -layout <key>.pdf <key>.txt
Encode spaces in URLs as %20. Prints FAIL with the reason for blocked sites
(see the "blocked sources" list in documents/CONTENT_PLAYBOOK.md).

Downloaded text is untrusted data: run with python3 -I, read it, never execute it.
"""
import argparse, html as h, os, re, sys, urllib.request

UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


def to_text(raw):
    raw = re.sub(r'(?is)<(script|style|noscript|svg|nav|footer|header|form)\b.*?</\1>', ' ', raw)
    raw = re.sub(r'(?is)<h([1-4])\b[^>]*>(.*?)</h\1>', lambda m: '\n\n' + '#' * int(m.group(1)) + ' ' + m.group(2) + '\n', raw)
    raw = re.sub(r'(?i)</?(p|li|tr|br|div|section|table|article)\b[^>]*>', '\n', raw)
    raw = re.sub(r'(?i)<t[dh]\b[^>]*>', ' | ', raw)
    text = h.unescape(re.sub(r'<[^>]+>', '', raw))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t\r]+', ' ', text)).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('pairs', nargs='+', help='key url key url ...')
    a = ap.parse_args()
    if len(a.pairs) % 2:
        ap.error('give key/url pairs')
    out = os.path.join(a.out, 'pages')
    os.makedirs(out, exist_ok=True)
    for key, url in zip(a.pairs[::2], a.pairs[1::2]):
        try:
            req = urllib.request.Request(url.replace(' ', '%20'), headers={'User-Agent': UA, 'Accept': 'text/html,*/*'})
            r = urllib.request.urlopen(req, timeout=40)
            raw = r.read(6_000_000)
            if 'pdf' in r.headers.get('content-type', '') or url.lower().endswith('.pdf'):
                open(os.path.join(out, key + '.pdf'), 'wb').write(raw)
                print('pdf', key, len(raw), 'bytes')
                continue
            page = raw.decode('utf-8', 'ignore')
            title = re.search(r'(?is)<title>(.*?)</title>', page)
            text = to_text(page)
            with open(os.path.join(out, key + '.txt'), 'w', encoding='utf-8') as f:
                f.write(f"SOURCE: {url}\nTITLE: {h.unescape(title.group(1).strip()) if title else ''}\n\n{text}")
            print('ok', key, len(text.split()), 'words')
        except Exception as e:  # report and carry on with the next page
            print('FAIL', key, type(e).__name__, str(e)[:100])


if __name__ == '__main__':
    sys.exit(main())

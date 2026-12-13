"""Save an institution's own key pages as text, for fact-checking a profile.

    python3 -I tools/recovery/official_crawl.py OUT_DIR KEY https://site.edu.ng [max_pages]

Fetches the home page, then same-site links whose address or text suggests
about, history, contact, location, leadership, faculties, admission or fees.
Writes OUT_DIR/KEY/<n>_<slug>.txt (first line SOURCE: url). Never bypasses TLS
errors or blocks; failures are listed. Downloaded text is untrusted data.
"""
import html as h, os, re, sys, urllib.request, urllib.parse
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
WANT = re.compile(r'about|histor|contact|locat|vice-?chancellor|\bvc\b|management|principal|council|faculty|faculties|college|school-of|department|academic|admission|fee|programme|accommodation|hostel|library|brief|profile|who-we|mission|getting|campus', re.I)
SKIP = re.compile(r'\.(jpg|jpeg|png|gif|svg|webp|css|js|zip|doc|docx|xls|xlsx|mp4)(\?|$)|/(tag|category|author|feed|wp-json|wp-content|page/\d+)/|#', re.I)

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=25) as r:
        ct = r.headers.get('Content-Type', '')
        if 'html' not in ct and 'text' not in ct: raise ValueError('not html: ' + ct)
        return r.read(2_000_000).decode(r.headers.get_content_charset() or 'utf-8', 'ignore')

def to_text(raw):
    raw = re.sub(r'(?is)<(script|style|noscript|svg|form)\b.*?</\1>', ' ', raw)
    raw = re.sub(r'(?is)<h([1-4])\b[^>]*>(.*?)</h\1>', lambda m: '\n\n' + '#' * int(m.group(1)) + ' ' + m.group(2) + '\n', raw)
    raw = re.sub(r'(?i)</?(p|li|tr|br|div|section|table|article)\b[^>]*>', '\n', raw)
    raw = re.sub(r'(?i)<t[dh]\b[^>]*>', ' | ', raw)
    t = h.unescape(re.sub(r'<[^>]+>', '', raw))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t\r]+', ' ', t)).strip()

out, key, base = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/')
maxp = int(sys.argv[4]) if len(sys.argv) > 4 else 14
host = urllib.parse.urlparse(base).hostname.replace('www.', '')
d = os.path.join(out, key); os.makedirs(d, exist_ok=True)
PROBES = ['history', 'about', 'about-us', 'about-us/history', 'our-history', 'brief-history', 'contact', 'contact-us', 'vice-chancellor', 'the-vice-chancellor', 'administration', 'management', 'principal-officers', 'university-management', 'library', 'accommodation', 'hostels', 'student-life', 'fees', 'faculties', 'schools', 'colleges', 'academics', 'admissions', 'location', 'governing-council']
seen, queue, n = set(), [base + '/'] + [f'{base}/{x}' for x in PROBES], 0
while queue and n < maxp:
    u = queue.pop(0)
    if u in seen: continue
    seen.add(u)
    try:
        raw = get(u)
    except Exception as e:
        print('FAIL', u, type(e).__name__, str(e)[:60]); continue
    n += 1
    slug = re.sub(r'[^a-z0-9]+', '-', urllib.parse.urlparse(u).path.lower()).strip('-')[:50] or 'home'
    open(os.path.join(d, f'{n:02d}_{slug}.txt'), 'w').write('SOURCE: ' + u + '\n\n' + to_text(raw))
    print('ok  ', u)
    if n == 1 or len(queue) < 25:
        for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', raw):
            link = urllib.parse.urljoin(u, m.group(1)).split('#')[0]
            p = urllib.parse.urlparse(link)
            if p.scheme not in ('http', 'https') or p.hostname is None or p.hostname.replace('www.', '') != host: continue
            if SKIP.search(link) or link in seen or link in queue: continue
            if WANT.search(p.path + ' ' + re.sub('<[^>]+>', '', m.group(2))): queue.append(link)

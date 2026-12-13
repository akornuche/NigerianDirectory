"""Print the body of crawled pages with site-wide menu and footer lines removed.

    python3 -I tools/recovery/page_body.py DIR [file-substring ...] [--max N]
"""
import collections, glob, os, sys
args = [a for a in sys.argv[2:] if not a.startswith('--')]
mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 4000
if '--max' in sys.argv: args = [a for a in args if a != str(mx)]
files = sorted(glob.glob(os.path.join(sys.argv[1], '*.txt')))
lines = {f: [l.strip() for l in open(f, errors='ignore') if l.strip()] for f in files}
cnt = collections.Counter(l for ls in lines.values() for l in set(ls))
common = {l for l, c in cnt.items() if c >= max(2, int(len(files) * 0.5))}
for f in files:
    if args and not any(a in os.path.basename(f) for a in args): continue
    body = [l for l in lines[f] if l not in common]
    print('=====', os.path.basename(f)); out = '\n'.join(body)
    print(out[:mx])

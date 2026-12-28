#!/usr/bin/env python3
"""Check a specification page: front matter, cited claim ids exist, requirement ids unique.
Usage: python3 -I research/_tools/check_page.py <page.md> [claims.jsonl ...]"""
import json, re, sys, glob, os
page = sys.argv[1]
text = open(page, encoding='utf-8').read()
errs = []
if not re.match(r'---\ntitle: ".+"\ndescription: ".+"\nsidebar:\n  order: \d+\n---\n', text):
    errs.append('front matter is not in the required form')
known = set()
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in list(sys.argv[2:]) + glob.glob(os.path.join(root, 'deep', 'claims', '*.jsonl')):
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        line = line.strip()
        if not line:
            continue
        try:
            known.add(json.loads(line)['id'])
        except Exception as e:
            errs.append(f'{f}:{n} is not a JSON object with an id ({e})')
cited = set(re.findall(r'`((?:[SRD]-[A-Z]{2,3}-\d{3})|(?:\d{2}-\d{3}))`', text))
missing = sorted(c for c in cited if c not in known)
if missing:
    errs.append('cited claim ids that do not exist: ' + ', '.join(missing))
reqs = re.findall(r'\b((?:SEC|MOD|RPT)-(?:[A-Z]{2,3}-)?R-\d{3})\b', text)
defs = re.findall(r'^(?:\||\*\*|#+ |- \*\*)\s*\**((?:SEC|MOD|RPT)-(?:[A-Z]{2,3}-)?R-\d{3})', text, re.M)
dups = sorted({d for d in defs if defs.count(d) > 1})
if dups:
    errs.append('requirement ids defined more than once: ' + ', '.join(dups))
if '<' in re.sub(r'~~~.*?~~~', '', text, flags=re.S).replace('<br', '').replace('<!--', '') and re.search(r'<(div|span|table|td|tr|img|details)\b', text):
    errs.append('HTML found')
if re.search(r'/home/|/tmp/', text):
    errs.append('local path found')
print(f'{page}: claims cited {len(cited)}, requirement ids defined {len(set(defs))}, mentions {len(set(reqs))}')
if errs:
    print('FAIL'); [print(' -', e) for e in errs]; sys.exit(1)
print('OK')

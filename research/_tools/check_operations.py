#!/usr/bin/env python3
"""Check that every operation, route, MCP tool and event named in the ten deep dives (section 6) and in the
module pages exists in research/review/opus-operations.json, and that the catalogue page agrees with that file.
Usage: python3 -I research/_tools/check_operations.py"""
import glob, json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
docs = os.path.join(root, 'docs/src/content/docs')
rows = json.load(open(os.path.join(root, 'research/review/opus-operations.json'), encoding='utf-8'))
ops = {r['operation'] for r in rows if r['operation']}
tools = {r['tool'] for r in rows if r['tool']}
events = {e for r in rows for e in r['events']}
routes = {re.sub(r'\{[a-z]+\}', '{}', p.split(' ', 1)[1]) for r in rows if r['route'] for p in r['route'].split(', ')}
perms = {'books.read', 'books.draft', 'books.post', 'compliance.prepare', 'payments.prepare', 'admin.config',
         'feeds.sales', 'feeds.settlement', 'feeds.stock', 'feeds.payroll', 'feeds.bank', 'feeds.evidence', 'feeds.counter'}
TS = 'context|find|analyse|draft|post|comply|pay|setup|feeds'
errs, seen_t, seen_e, seen_o, seen_r = [], set(), set(), set(), set()
def read(p): return open(p, encoding='utf-8').read()
def name(tok, where):
    t = re.sub(r'\.(preview|commit|\*)$', '', tok)
    if tok in perms: return
    if tok in tools: seen_t.add(tok)
    elif tok in events: seen_e.add(tok)
    elif t in ops: seen_o.add(t)
    else: errs.append(f'{where}: {tok} is not in the list')
dives = sorted(glob.glob(docs + '/sectors/deep-dives/*.md'))
for p in dives:
    w = os.path.basename(p); s = re.search(r'^## 6\. .*?(?=^## 7\.)', read(p), re.M | re.S).group(0)
    if '/ai/operation-catalogue/' not in s: errs.append(w + ': section 6 does not link the catalogue')
    if re.search(r'proposed (additions?|projections?)', s): errs.append(w + ': still marks a tool as proposed')
    body = re.sub(r'(~~~|```).*?\1', '', s, flags=re.S)
    for m in re.finditer(r'(?<![\w./-])[a-z_]+(?:\.[a-z_]+)+(?![\w/])', body): name(m.group(0), w)
    for m in re.finditer(r'(?<![\w.])(?:prepare|submit|get|run|match|record|explain|settle|reconcile|attach|propose|accept|reject|reverse|import|link|route|log|close|allocate|attribute)_[a-z_]+', body):
        errs.append(f'{w}: bare tool name {m.group(0)}')
    for m in re.finditer(r'(?:`|GET |POST |PATCH )((?:[a-z-]+/)*[a-z-]+(?:/\{[a-z]+\})?(?:/[a-z-]+|:[a-z-]+)?)`? (?:/ `?(?:' + TS + r')\.|\| `(?:' + TS + r')\.)', body):
        r = re.sub(r'\{[a-z]+\}', '{}', m.group(1))
        if r in routes: seen_r.add(r)
        elif not r.startswith('reports/'): errs.append(f'{w}: route {m.group(1)} is not in the list')
for p in sorted(glob.glob(docs + '/modules/*.md')):
    w = os.path.basename(p)
    if w in ('open-decisions.md', 'module-contract.md'): continue
    t = read(p); sec = re.search(r'^## Operations for API and MCP$.*?(?=^## )', t, re.M | re.S).group(0)
    if '/ai/operation-catalogue/' not in sec: errs.append(w + ': operation table does not link the catalogue')
    for line in t.splitlines():
        table = line in sec and line.startswith('| `')
        cell = line.split('|')[1] if table else line
        for tok in re.findall(r'`([a-z_]+(?:\.[a-z_*]+)*)`', cell if table else ''): name(tok, w + ' table')
        for tok in re.findall(r'`([a-z_]+(?:\.[a-z_]+)+)`', line):
            if re.match(r'(?:' + TS + r')\.', tok): name(tok, w)
    listed = {r['operation'] for r in rows if r['owner_page'].startswith('/modules/' + w[:-3] + '/')}
    stems = {re.sub(r'\.(preview|commit|\*)$', '', k) for l in sec.splitlines() if l.startswith('| `') for k in re.findall(r'`([a-z_]+(?:\.[a-z_*]+)*)`', l.split('|')[1])}
    for o in sorted(listed - stems): errs.append(f'{w}: {o} is in the list and not in the operation table')
cat = read(docs + '/ai/operation-catalogue.md')
listed = set(re.findall(r'^\| `([a-z_.]+)` \| `(?:GET|POST|PATCH) ', cat, re.M))
if listed != ops: errs.append('catalogue and list differ: ' + ', '.join(sorted(listed ^ ops)))
evs = set(re.findall(r'^\| `([a-z_.]+)` \| [A-Z]', cat.split('## Events')[1].split('## General')[0], re.M))
if evs != events: errs.append('events differ: ' + ', '.join(sorted(evs ^ events)))
mcp = read(docs + '/ai/mcp-server.md')
for ts, cell in re.findall(r'^\| `(' + TS + r')` \| (.*?) \|', mcp, re.M):
    for n in re.findall(r'`([a-z_]+)`', cell):
        if n != 'reconcile_supplier_filings' and not {ts + '.' + n} & tools and n != 'whoami': errs.append(f'mcp-server: {ts}.{n} is not in the list')
print(f'operations {len(ops)}, distinct tools {len(tools)}, events {len(events)}, deep dives {len(dives)}')
print(f'named and found: tools {len(seen_t)}, events {len(seen_e)}, operations {len(seen_o)}, routes {len(seen_r)}')
for e in sorted(set(errs)): print(' -', e)
print('FAIL' if errs else 'OK'); sys.exit(1 if errs else 0)

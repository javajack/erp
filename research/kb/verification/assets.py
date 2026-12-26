import re, csv,json,ast, pathlib, collections
from pathlib import Path
K=Path('research/kb')
V=K/'verification'
P='E-ASSETS'
def tab(f):return list(csv.DictReader(open(K/'extracted/packages'/P/(f+'.tsv')),delimiter='\t'))
D=tab('defs');T=[None,None]+tab('tests');F=[x['path'] for x in tab('files')];DT=tab('doctypes')
F+=['erpnext/controllers/buying_controller.py','erpnext/hooks.py','frappe/utils/data.py','erpnext/__init__.py']
F+=["erpnext/accounts/doctype/journal_entry/journal_entry.py","erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py","erpnext/accounts/doctype/accounts_settings/accounts_settings.json","india_compliance/hooks.py","india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py"]
F+=["erpnext/stock/get_item_details.py","erpnext/stock/doctype/item/item.py","erpnext/controllers/stock_controller.py","erpnext/stock/utils.py"]
F+=["erpnext/accounts/report/utils.py","erpnext/accounts/report/financial_statements.py"]
def src(p):return 'india-compliance' if p.startswith('india_compliance') else 'frappe' if p.startswith('frappe/') else 'erpnext'
def lines(p):return (Path('sources')/src(p)/p).read_text().splitlines()
def cite(p,a,b,s='<module>'):
 t='\n'.join(lines(p)[a-1:b])
 w=re.findall(r'\b[a-zA-Z_]\w{3,65}\b',t)
 anchors=sorted(set(w),key=lambda x:(x not in s,'_' not in x,-len(x),x))[:2]
 return dict(source=src(p),path=p,symbol=s,start=a,end=b,anchors=anchors)
def refs(i,a,b):
 p=F[i]
 ds=[d for d in D if d['path']==p and int(d['start'])<=b and int(d['end'])>=a]
 if not ds:return [cite(p,a,b)]
 return [cite(p,max(a,int(d['start'])-int(d['whitelisted'])),min(b,int(d['end'])),d['symbol']) for d in ds]
R=[]
def sent(t):
 t=t.strip()
 return t if t.endswith(('.','?')) else t+'.'
def mark(t):
 return re.sub(r'(?<![\w`])([a-zA-Z_]\w*_[a-zA-Z_]\w*)(?![\w`])',r'`\1`',t)
def add(name,k,title,tr,st,ss,ts=[],err=[],f=None,le=[],sett=[],q=[],pn=[],cond=[],step=[],edge=[]):
 st=mark(sent(st));parts=re.split(r'(?<=\.) (?=[A-Z])',st)
 pat=r'\b(if|unless|when|only|without|except|before|after|until|otherwise|requires?|must|with|where|for each|skip\w*|while|during|reject\w*|refuse\w*)\b'
 def fmt(ls):return [mark(sent(x)) for x in ls]
 R.append(dict(id=f'{P}-{len(R)+1:03}',package=P,title=title,kind=k,applies_to=[name],trigger=tr,statement=st,conditions=fmt(cond) or [x for x in parts if re.search(pat,x,re.I)]+fmt(err),steps=fmt(step) or (parts if len(parts)>1 else []),formula=mark(f) if f else None,settings=fmt(sett),errors=fmt(err),ledger_effects=le,india_specific=any(x['source']=='india-compliance' for x in ss),edge_cases=fmt(edge) or [x for x in parts if re.search(r'\b(missing|zero|otherwise|empty|absent|fallback|blank|negative|unchanged|no|instead|skip\w*)\b',x,re.I)],porting_notes=fmt(pn),sources=ss,tests=[dict(source='erpnext',path=T[j]['path'],symbol=T[j]['symbol']) for j in ts],confidence='medium' if q else 'high',open_questions=fmt(q)))
KIND=dict(v='validation',c='calculation',p='posting',s='state',d='defaulting',a='automation',i='integration',r='report',m='data-model',n='naming',x='permission')
for l in (V/'assets.notes').read_text().splitlines():
 if not l:continue
 if l.startswith('#'):
  i=int(l[1:]);name=F[i].split('/')[-2].replace('_',' ').title();continue
 h,txt=l.split('|',1)
 spec,k,*title=h.split()
 ss=[];ts=[];tags=collections.defaultdict(list);le=[]
 for v in spec.split(','):
  if v.startswith('t'):ts.append(int(v[1:]));continue
  n,v=v.split(':') if ':' in v else (i,v)
  a,b=map(int,v.split('-'));ss+=refs(int(n),a,b)
 bits=txt.split('|')
 for x in bits[1:]:
  if x[0]=='>':le.append(dict(zip(['ledger','debit','credit','amount','reversal'],x[1:].split('/'))))
  else:tags[x[0]].append(x[1:])
 p=F[i];sym=ss[0]['symbol'];fn=sym.split('.')[-1]
 api=next((d for d in D if d['symbol']==sym and d['path']==p and d['whitelisted']=='1'),None)
 tr='client' if i>=63 else 'report:Fixed Asset Register' if i==62 else 'api:'+p[:-3].replace('/','.')+'.'+sym if api else fn if fn in ('validate','before_save','before_submit','on_submit','on_update','on_cancel','on_trash','after_delete','after_insert','on_update_after_submit','before_insert','onload','after_rename') else 'called-by:'+sym
 add(name,KIND[k],' '.join(title),(tags['@'] or [tr])[0],bits[0],ss,ts,tags['!'],(tags['='] or [None])[0],le,tags['$'],tags['?'],tags['~'],tags['+'],tags['*'],tags['-'])
def save():
 (K/'rules'/f'{P}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
 (K/'dispositions'/f'{P}.jsonl').write_text('')
save()

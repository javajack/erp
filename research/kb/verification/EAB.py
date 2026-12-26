from pathlib import Path
import json,csv,re
K=Path('research/kb')
P='E-ACC-BUDGET'
def tab(n):return [None,None]+list(csv.DictReader(open(K/'extracted/packages'/P/(n+'.tsv')),delimiter='\t'))
F={str(i):d['path'] for i,d in enumerate(tab('files')[2:],1)}
D=tab('defs')[2:]
T=tab('tests')
docs=tab('doctypes')[2:]
F.update(u='frappe/utils/data.py',h='erpnext/hooks.py',sys='frappe/core/doctype/system_settings/system_settings.json')
F.update({"gl":"erpnext/accounts/general_ledger.py","buy":"erpnext/controllers/buying_controller.py","mr":"erpnext/stock/doctype/material_request/material_request.py","po":"erpnext/buying/doctype/purchase_order/purchase_order.py","ac":"erpnext/accounts/doctype/accounts_settings/accounts_settings.json","dim":"erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py","fy":"erpnext/accounts/utils.py","num":"frappe/public/js/frappe/utils/number_format.js","meta":"frappe/model/meta.py","fr":"frappe/__init__.py"})
F.update({"pe":"erpnext/accounts/doctype/payment_entry/payment_entry.py","si":"erpnext/accounts/doctype/sales_invoice/sales_invoice.py","ctr":"erpnext/controllers/accounts_controller.py","te":"erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py","ex":"erpnext/setup/utils.py","ji":"frappe/utils/jinja.py","pa":"erpnext/accounts/party.py","patch":"erpnext/patches.txt"})
F.update({"prod":"erpnext/utilities/product.py","erp":"erpnext/__init__.py","item":"erpnext/stock/doctype/item/item.py","utils":"erpnext/public/js/utils.js","ps":"erpnext/accounts/doctype/process_subscription/process_subscription.py"})
F.update({"pi":"erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py"})
F.update({"ar":"erpnext/accounts/report/accounts_receivable/accounts_receivable.py","gen":"erpnext/accounts/report/general_ledger/general_ledger.py","ahs":"erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts_accounts_receivable.html","ghs":"erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.html"})
F.update({"fs":"erpnext/accounts/report/financial_statements.py","cat":"erpnext/accounts/doctype/account_category/account_category.py","op":"frappe/database/operator_map.py","safe":"frappe/utils/safe_exec.py","mo":"frappe/modules/utils.py","com":"erpnext/setup/doctype/company/company.py","rep0":"erpnext/accounts/report/balance_sheet/balance_sheet.py","rep1":"erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py","rep2":"erpnext/accounts/report/cash_flow/cash_flow.py","rep3":"erpnext/accounts/report/custom_financial_statement/custom_financial_statement.py"})
F.update({"ru":"erpnext/accounts/report/utils.py","mig":"erpnext/patches/v16_0/update_account_categories_for_existing_accounts.py"})
def src(p):return 'frappe' if p.startswith('frappe/') else 'erpnext'
def file(p):return Path('sources')/src(p)/p
def cite(p,a,b,s='<module>'):
 seg='\n'.join(file(p).read_text().splitlines()[a-1:b])
 toks=re.findall(r'\b[A-Za-z_][a-zA-Z0-9_]{3,}\b',seg)
 anchors=sorted(set(toks),key=lambda x:(x.count('_')>0,len(x),x),reverse=True)[:3]
 return dict(source=src(p),path=p,symbol=s,start=a,end=b,anchors=anchors)
rules=[]
def add(cs,k,title,dt,tr,st,**kw):
 r=dict(id=f'{P}-{len(rules)+1:03}',package=P,title=title,kind=k,applies_to=dt.split('/'),trigger=tr,statement=st,conditions=[],steps=[],formula=None,settings=[],errors=[],ledger_effects=[],india_specific=False,edge_cases=[],porting_notes=[],sources=cs,tests=[],confidence='high',open_questions=[])
 r.update(kw)
 rules.append(r)
M={}
for d in docs:
 p=d['path']
 n=d['name']
 x=json.loads(file(p).read_text())
 f=next(i for i,v in F.items() if v.endswith('/'+Path(p).stem+'.py'))
 F['j'+f]=p
 M[f]=n
 ls=file(p).read_text().splitlines()
 base=cite(F[f],1,min(18,len(file(F[f]).read_text().splitlines())))
 def spans(lst):
  out=[]
  for a,b in lst:
   if out and b-out[-1][0]<145:out[-1][1]=b
   else:out.append([a,b])
  return [base]+[cite(p,a,b) for a,b in out]
 top=[(i,i) for i,l in enumerate(ls,1) if re.match('^ "(autoname|allow_rename|is_submittable|issingle|istable|track_changes|sort_field|sort_order|name|naming_rule|title_field)"',l)]
 a=next(i for i,l in enumerate(ls,1) if '"permissions":' in l)
 b=next(i for i,l in enumerate(ls,1) if i>=a and (l.startswith(' ]') or '"permissions": []' in l))
 info=n+' is '+('a child table' if x.get('istable') else 'a singleton' if x.get('issingle') else 'a standalone document')+(' with submission enabled.' if x.get('is_submittable') else ' without submission.')
 if x.get('autoname'):info+=' The naming specification is `'+x['autoname']+'`.'
 elif x.get('naming_rule'):info+=' A controller supplies the name.'
 if x.get('allow_rename'):info+=' The definition permits renaming.'
 if x.get('track_changes'):info+=' Change tracking is enabled.'
 info+=' The default sort uses creation time in '+('ascending' if x.get('sort_order')=='ASC' else 'descending')+' order.'
 if x.get('title_field'):info+=' The title uses `'+x['title_field']+'`.'
 if not x['permissions']:info+=' The child declares no independent role grants.'
 for g in x['permissions']:
  info+=' '+g['role']+' receives '+', '.join(k for k,v in g.items() if v and k not in ('role','permlevel'))+' rights'+(' at level '+str(g['permlevel']) if g.get('permlevel') else '')+'.'
 add(spans(sorted(top+[(a,b)])),'permission',n+' identity and grants',n,'metadata',info)
 group=[];ranges=[];names=[]
 def flush():
  if group:add(spans(ranges),'data-model',n+' fields from '+names[0],n,'metadata',' '.join(group),conditions=[s for s in group if ' when ' in s])
 for t in x['fields']:
  key=t['fieldname']
  if ('Break' in t['fieldtype'] and not t.get('depends_on')) or t['fieldtype']=='Heading':continue
  i=next(i for i,l in enumerate(ls,1) if '"fieldname": "'+key+'"' in l)
  a=max(j for j,l in enumerate(ls,1) if j<i and l.strip()=='{')
  b=next(j for j,l in enumerate(ls,1) if j>i and l.strip() in ('}', '},'))
  if len(group)>=6:flush();group=[];ranges=[];names=[]
  ranges.append((a,b));names.append(key)
  z=n+' uses '+('required' if t.get('reqd') else 'optional')+' '+t['fieldtype']+' field `'+key+'`'
  opts=t.get('options')
  if opts and t['fieldtype']!='HTML':z+=(' with choices '+', '.join('`'+v+'`' if v else 'blank' for v in opts.split('\n')) if t['fieldtype']=='Select' else ' with option `'+opts+'`')
  z+='.'
  for flag,phrase in dict(read_only='read-only',hidden='hidden',no_copy='excluded from copies',unique='unique',allow_on_submit='editable after submission',set_only_once='settable only once',allow_bulk_edit='enabled for bulk editing').items():
   if t.get(flag):z+=' It is '+phrase+'.'
  for k,pre in [('default','defaults to'),('precision','has precision'),('fetch_from','fetches from')]:
   if k in t:z+=' It '+pre+' `'+str(t[k])+'`'+(' only if empty' if k=='fetch_from' and t.get('fetch_if_empty') else '')+'.'
  for k,pre in [('depends_on','visible'),('mandatory_depends_on','required'),('read_only_depends_on','read-only')]:
   if k in t:
    expr=t[k].split('eval:')[-1].strip().rstrip(';').replace('doc.','').replace('===','=').replace('==','=').replace('&&','and').replace('||','or').replace('frappe.boot.','').replace('!==','!=')
    expr={'calculation_formula':'the source is Calculated Amount or Custom API, or it is Account Data with advanced filtering enabled' if k=='depends_on' else 'the source is neither Blank Line, Column Break nor Section Break','column_break_asfe':'the source is neither Blank Line, Column Break nor Section Break','cost':'pricing is Fixed Rate or Monthly Rate','sb_1':'the party is a Customer or Supplier'}.get(key,expr)
    z+=' It is '+pre+' when '+expr+'.'
  group.append(z)
 flush()
M.update({'20':M['21'],'22':M['21'],'52':'Budget','25':M['24'],'40':M['39']})
for i,j in zip(range(53,67),[2,4,6,12,12,16,21,24,29,35,35,37,39,44]):M[str(i)]=M[str(j)]
def spec(line):
 global f,tr,dt
 if line.startswith('@'):
  f,tr,*rest=line[1:].split(' ',2);dt=rest[0] if rest else M[f];return
 head,guard,st,*args=line.split('|')
 ref,k,title=head.split(' ',2)
 cs=[]
 for part in ref.split(','):
  i,r=part.split(':') if ':' in part else (f,part)
  a,b=map(int,r.split('-'));p=F[i]
  sub=[d for d in D if d['path']==p and int(d['start'])<=b and int(d['end'])>=a]
  if sub:
   for d in sub:
    l=max(a,int(d['start']));h=min(b,int(d['end']))
    if h>=l:cs.append(cite(p,l,h,d['symbol']))
   if a<int(sub[0]['start']):cs[-len(sub)]=cite(p,a,cs[-len(sub)]['end'],sub[0]['symbol'])
  else:cs.append(cite(p,a,b))
 kw={}
 trigger=tr
 for q in args:
  if not q:continue
  m,v=q[0],q[1:]
  if m=='=':kw['formula']=v
  elif m=='@':trigger=v
  elif m=='#':kw['tests']=[dict(source='erpnext',path=T[int(j)]['path'],symbol=T[int(j)]['symbol']) for j in v.split(',')]
  else:kw.setdefault({'!':'errors','?':'open_questions','*':'settings','+':'steps','-':'edge_cases','~':'porting_notes'}[m],[]).append(v)
 if trigger in ('api','call'):trigger=('api:'+F[f][:-3].replace('/','.')+'.' if trigger=='api' else 'called-by:')+cs[0]['symbol']
 add(cs,dict(v='validation',c='calculation',s='state',a='automation',p='permission',r='report',d='defaulting',n='naming',i='integration',m='data-model',l='posting')[k],title,dt,trigger,(guard+' ' if guard else '')+st,conditions=[guard] if guard else [],**kw)
for line in (K/'verification/EAB.spec').read_text().splitlines():
 if line.strip():spec(line)
def save():
 (K/'rules'/(P+'.jsonl')).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rules))
 (K/'dispositions'/(P+'.jsonl')).write_text('')
 print(len(rules))
save()

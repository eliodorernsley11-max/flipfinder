import json,re,sys
l=json.load(open('../leads.json'))
def key(a):
    a=(a or '').lower()
    for f,t in [('street','st'),('avenue','ave'),('road','rd'),('drive','dr')]: a=a.replace(f,t)
    m=re.search(r'\b(\d{5})\b',a)
    return re.sub(r'[^a-z0-9]','',a.split(',')[0])+'|'+(m.group(1) if m else '')
lk={key(x['address']) for x in l}
kw=re.compile(r'as[- ]is|cash only|cash offers?|investor|fixer|handyman|tlc|needs? (?:work|repair|updating|renovation)|rehab|renovation|wholesale|motivated|flip|disrepair|estate|probate|distress|foreclos|sweat',re.I)
out=[]
for fn in sys.argv[1:]:
  for r in json.load(open(fn)):
    if r['code']!='200' or r.get('gone_phrase') or r.get('nowholesale'): continue
    p=r.get('price')
    if not p or p>85000: continue
    if key(r.get('name')) in lk: continue
    ab=r.get('about') or ''
    k=sorted(set(x.lower() for x in kw.findall(ab)))
    v=r.get('avg')
    print(r['url'],'|',r.get('name'),'|',p,v,(round(.7*v-p) if v else None),r.get('status'),r.get('beds'),r.get('baths'),r.get('sqft'),r.get('posted'),k)
    out.append(r)
json.dump(out,open('cand.json','w'))

import json,subprocess,re,concurrent.futures as cf,collections
d=json.load(open('ohio-leads.json'))
a=[x for x in d if x['status']=='Active']
def chk(x):
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',x['url']],capture_output=True,text=True,errors='ignore')
    o=r.stdout;c=o.rsplit('\n',1)[-1]
    st=set(re.findall(r'"homeStatus":"(\w+)"',o))|set(re.findall(r'"listingStatus":"(\w+)"',o))|set(re.findall(r'schema.org/(\w*(?:InStock|OutOfStock|SoldOut|Discontinued))',o))
    m=re.findall(r'(?i)(this home is (?:pending|no longer[^<."]*|off market)|currently (?:pending|off market)|no longer for sale|status[^<]{0,3}:\s*(?:pending|sold|contingent)[^<]{0,20})',o)
    return x['address'],x['url'],c,len(o),sorted(st),m[:2]
with cf.ThreadPoolExecutor(12) as ex: res=list(ex.map(chk,a))
json.dump(res,open('_chk3.json','w'))
print(collections.Counter((r[2],tuple(r[4])) for r in res))
for r in res:
    if r[2] in('404','410','000') or any(s not in('FOR_SALE','ForSale','InStock','Active') for s in r[4]) or r[5]: print(r[0],r[2],r[4],r[5],r[1][:40])

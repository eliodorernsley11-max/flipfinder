import json,subprocess,concurrent.futures as cf
l=json.load(open('ohio-leads.json'))
a=[x for x in l if x['status']=='Active']
K=['pending','sold','off market','no longer available','under contract','contingent','off-market','listing not available','no longer on the market']
def chk(x):
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',x['url']],capture_output=True,text=True,errors='ignore')
    o=r.stdout;c=o.rsplit('\n',1)[-1];return x['address'],c,len(o),[k for k in K if k in o.lower()]
with cf.ThreadPoolExecutor(16) as ex: res=list(ex.map(chk,a))
json.dump(res,open('_rc2.json','w'))
for r in res:
    if r[1] in('404','410','ERR','000'): print(r)
import collections;print(collections.Counter(r[1] for r in res))

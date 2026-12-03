import json,subprocess,re,concurrent.futures as cf
d=json.load(open('ohio-leads.json'))
a=[x for x in d if x['status']=='Active']
def chk(x):
    try:
        r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',x['url']],capture_output=True,text=True,errors='ignore')
        o=r.stdout;code=o.rsplit('\n',1)[-1];t=o.lower()
        flags=[k for k in ['pending','sold','off market','no longer available','under contract','contingent','not found'] if k in t]
        return x['address'],code,len(o),flags
    except Exception as e: return x['address'],'ERR',0,[]
with cf.ThreadPoolExecutor(12) as ex: res=list(ex.map(chk,a))
json.dump(res,open('_chk_res.json','w'))
import collections
print(collections.Counter(r[1] for r in res))
for r in res:
    if r[1]!='200' or r[3]: print(r)

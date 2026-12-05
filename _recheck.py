import json,subprocess,concurrent.futures as cf
l=json.load(open('leads.json'))
a=[x for x in l if x['status']=='Active']
K=['pending','sold','off market','no longer available','under contract','contingent','not found','off-market','listing not available']
def chk(x):
    try:
        r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',x['url']],capture_output=True,text=True,errors='ignore')
        o=r.stdout;c=o.rsplit('\n',1)[-1];t=o.lower()
        return x['address'],c,len(o),[k for k in K if k in t]
    except Exception as e: return x['address'],'ERR',0,[]
with cf.ThreadPoolExecutor(16) as ex: res=list(ex.map(chk,a))
json.dump(res,open('_recheck.json','w'))
print(len(a))
for r in res:
    if r[1]!='200' or r[3]: print(r)

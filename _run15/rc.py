import json,re,concurrent.futures as cf,os
from fetch import parse,get
import html
L=json.load(open('../leads.json'))
act=[x for x in L if x['status']=='Active']
def chk(x):
    u=x['url']
    if 'usdaproperties.com/property/' in u:
        u2=u.replace('://www.','://')
        try:
            if os.path.exists('det'):pass
            h,c=get(u2,cache=False)
            r=parse(u2) if False else None
        except Exception as e: return x['address'],'ERR',None
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S);t=html.unescape(re.sub(r'<[^>]*>',' ',t));t=re.sub(r'\s+',' ',t)
        m=re.search(r'Listing Status: ([A-Za-z ]{3,30}?) (?:County|Source|Tax)',t)
        return x['address'],c,(m.group(1) if m else None)+('|GONE' if re.search('no longer on the market',t,re.I) else '') if m else ('GONE' if re.search('no longer on the market',t,re.I) else None)
    h,c=get(u,cache=False)
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S);t=html.unescape(re.sub(r'<[^>]*>',' ',t));t=re.sub(r'\s+',' ',t)
    k=[w for w in ['pending','sold','under contract','contingent','no longer available','deleted by','flagged','expired','off market','has been removed','not found','this posting'] if w in t.lower()]
    return x['address'],c,'|'.join(k)
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(chk,act))
json.dump(res,open('rc.json','w'))
import collections
print(collections.Counter((r[1],r[2]) for r in res if 'usdaproperties' in next(x['url'] for x in act if x['address']==r[0])))
for r in res:
    u=next(x['url'] for x in act if x['address']==r[0])
    if 'usdaproperties' not in u: print(r,u[:70])

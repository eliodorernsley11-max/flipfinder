import json,re,concurrent.futures as cf
from fetch import get
L=json.load(open('../leads.json'))
act=[x for x in L if x['status']=='Active' and 'usdaproperties' not in x['url']]
P=re.compile(r'(status["\':\s=>]{1,12}(pending|sold|contingent|under contract|off market|closed|inactive|expired|withdrawn|cancel)|(listing|home|property) (is|has been|was) (sold|pending|no longer|off)|no longer (available|for sale|on the market|active)|sold on|date sold|sale pending|OutOfStock|SoldOut|"Sold"|>Pending<|>Sold<|>Under Contract<|>Contingent<)',re.I)
def chk(x):
    h,c=get(x['url'],cache=False)
    m=[g.group(0)[:50] for g in P.finditer(h)][:3]
    return x['address'],c,len(h),m
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(chk,act))
json.dump(res,open('rc2.json','w'))
for r in res:
    if r[3] or r[1] not in('200','202'): print(r)

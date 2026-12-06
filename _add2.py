import json,re,datetime,zoneinfo
d=json.load(open('ohio-leads.json'))
V="No value estimate on listing"
def L(a,u,p,b,ba,sq,t,note,m): return dict(address=a,url=u,price=p,value=None,valueSource=V,beds=b,baths=ba,sqft=sq,type=t,note=note+" No value estimate; spread not calculated; verify comps and assignment terms.",spread=None,status="Active",foundDate="2026-12-06",metro=m)
new=[
L("401 Wabana St, Pittsburgh, PA 15214","https://www.coldwellbankerhomes.com/pittsburgh/401-wabana-st/pid_73147811/",34900,4,None,None,"MLS – needs total rehab, cash offers, sold as-is","Observatory Hill; needs total rehab, cash offers sold as-is, price recently reduced (repair guess $50k+). MLS 1770479.","Pittsburgh"),
L("932 Excelsior St, Pittsburgh, PA 15210","https://www.tarasa.com/property-search/detail/56/1771930/932-excelsior-st-pittsburgh-pa-15210/",41900,2,1,1000,"MLS – sold as-is, needs everything","Allentown; listing says needs everything; agent is owner; price cut 30%. Built 1900 (repair guess $50k+). MLS 1771930.","Pittsburgh"),
L("4537 Vinewood St, Detroit, MI 48208","https://www.danberry.com/residential/mim/61043194/4537-vinewood-street-detroit-mi-48208",30000,3,2,1492,"MLS – investor special, cash as-is","Cash as-is; offer acceptance subject to probate and Detroit Land Bank approval. Listing text says fully rehabbed yet also as-is, so verify condition. Built 1911. MLS 61043194.","Detroit"),
]
ex={re.sub(r'[^a-z0-9]','',x['address'].split(',')[0].lower()) for x in d}
add=[n for n in new if re.sub(r'[^a-z0-9]','',n['address'].split(',')[0].lower()) not in ex]
d+=add
json.dump(d,open('ohio-leads.json','w'),indent=1)
h=open('ohio.html').read()
h2=re.sub(r'const FALLBACK=\[.*?\];',lambda m:'const FALLBACK='+json.dumps(d)+';',h,count=1,flags=re.S)
ts=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).strftime('%b %-d, %Y, %-I:%M %p')+' ET'
h2=re.sub(r'Last updated: [^·<]*?ET',lambda m:'Last updated: '+ts,h2,count=1)
open('ohio.html','w').write(h2)
print(len(add),ts)

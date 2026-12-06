
import json,re,datetime
d=json.load(open('leads.json'))
def mk(a,u,p,v,vs,b,ba,s,t,n,sp):
    return dict(address=a,url=u,price=p,value=v,valueSource=vs,beds=b,baths=ba,sqft=s,type=t,note=n,foundDate="2026-12-06",spread=sp,status="Active")
new=[mk("5476 Highway 638, Manchester, KY 40962","https://usdaproperties.com/property/ky/40962/3111862794/",31999,None,None,3,1,1940,"MLS – investor special, strictly as-is, cash only","Two-story on 1.05 ac, needs full renovation; well/septic. No value estimate on listing, spread not calculated; verify comps.",None),
mk("305 NW 3rd St, Casey, IL 62420","https://www.coldwellbanker.com/il/casey/305-nw-3rd-st/lid-P00800000HKPKQZ2tUDZiNzq7mJIg1QojqffHEmY",34000,None,None,3,1,1132,"MLS – investor opportunity, full rehab, cash/rehab financing","Ranch with detached garage and workshop; needs full rehab. MLS 12807289 updated 2026-12-01. No value estimate, spread not calculated; verify comps.",None),
mk("1806 Trawick Rd, Sandersville, GA 31082","https://usdaproperties.com/property/ga/31082/6408420322/",75000,110199,"Avg of Quantarium, Collateral Analytics, Cotality (usdaproperties.com); estimates $86k–$150.7k",4,2,1224,"MLS – investor special, as-is, cash buyers only","4BR/2BA on ~1 ac, significant repairs. Listed 2026-09-18. Estimates vary widely; verify comps. Repair guess $30k.",-27861)]
have={x['address'].lower() for x in d}
add=[n for n in new if n['address'].lower() not in have]
d+=add
json.dump(d,open('leads.json','w'),indent=1)
h=open('leads.html').read()
h=re.sub(r'const FALLBACK=.*?;\n',lambda m:'const FALLBACK='+json.dumps(d)+';\n',h,count=1,flags=re.S)
import zoneinfo
t=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).strftime('%b %-d, %Y, %-I:%M %p ET')
h=re.sub(r'Last updated: [^·<]*',lambda m:'Last updated: '+t+' ',h,count=1)
open('leads.html','w').write(h)
print(len(add),t)

import json,re,datetime,zoneinfo,sys
d=json.load(open('ohio-leads.json'))
gone=set(json.loads(open('_gone4.json').read()))
ng=0
for x in d:
    if x['status']=='Active' and x['url'] in gone: x['status']='Gone \u2013 off market';ng+=1
V="Avg of AVMs (usdaproperties.com)"
def L(a,u,p,v,b,ba,sq,t,note,sp,m): return dict(address=a,url=u,price=p,value=v,valueSource=V,beds=b,baths=ba,sqft=sq,type=t,note=note,spread=sp,status="Active",foundDate="2026-12-07",metro=m)
new=[
L("2532 Beatrice St, Springfield, OH 45503","https://usdaproperties.com/property/oh/45503/3944649674/",50000,148095,3,1.0,1406,"MLS \u2013 sold as-is, POA sale","Clark Co., ~25 mi from Dayton. Listed 2026-10-08. Home will not be cleaned out, sells AS IS; listing notes auditor appraisal $137,170 but appraised at $50,000; offer subject to confirmation of P.O.A. Repair guess $35k.",18667,"Dayton"),
L("203 W Longfellow Ave, Pontiac, MI 48340","https://usdaproperties.com/property/mi/48340/4643778565/",60000,123152,2,1.0,799,"MLS \u2013 needs rehab, sold as-is","Oakland Co. Listed 2026-10-22, 51% below avg estimate. Needs rehab, sold AS-IS. Listed by National Realty Centers. Repair guess $25k.",1206,"Detroit"),
L("446 S Powell Ave, Columbus, OH 43204","https://usdaproperties.com/property/oh/43204/4551739514/",90900,150171,3,1.0,1098,"MLS \u2013 investor/rehabber special, sold as-is","Hilltop-area Cape Cod, full basement, 1-car garage; pitched to investors, rehabbers and flippers; sold as-is. Price cut from $144,900 (listed 2026-04-24). Listed by Trelora Realty. Repair guess $25k.",-10780,"Columbus"),
]
n=lambda a:re.sub(r'[^a-z0-9]','',a.split(',')[0].lower())
ex={n(x['address']) for x in d}
add=[x for x in new if n(x['address']) not in ex]
d+=add
json.dump(d,open('ohio-leads.json','w'),indent=1)
h=open('ohio.html').read()
h2,c1=re.subn(r'const FALLBACK=\[.*?\];',lambda m:'const FALLBACK='+json.dumps(d)+';',h,count=1,flags=re.S)
ts=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).strftime('%b %-d, %Y, %-I:%M %p')+' ET'
h2,c2=re.subn(r'Last updated: [^\u00b7<]*?ET',lambda m:'Last updated: '+ts,h2,count=1)
open('ohio.html','w').write(h2)
print(len(add),ng,c1,c2,ts)

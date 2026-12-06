import json,re,datetime,zoneinfo
d=json.load(open('ohio-leads.json'))
V="No value estimate on listing"
def L(a,u,p,b,ba,sq,t,note,m): return dict(address=a,url=u,price=p,value=None,valueSource=V,beds=b,baths=ba,sqft=sq,type=t,note=note+" No value estimate; spread not calculated; verify comps and assignment terms.",spread=None,status="Active",foundDate="2026-12-06",metro=m)
new=[
L("3389 Martin Luther King Jr Dr, Cleveland, OH 44104","https://jesseallisonteam.com/listing/5239360/3389-martin-luther-king-jr-drive-cleveland-oh-44104/",47000,3,1,2100,"MLS – cash/hard money only, as-is","Cash or hard money only, sold as-is, vacant colonial built 1920; needs complete renovation (repair guess $50k+). MLS 5239360, ~107 days on market.","Cleveland"),
L("1725 Wickford Rd, Cleveland, OH 44112","https://kieferrealtygroup.com/listing/yesmls/5255326/Cleveland/1725-Wickford-Road/",49900,3,1,None,"MLS – needs rehab, as-is","Needs rehab, as-is, seller makes no repairs; built 1920, detached garage, full basement (repair guess $40k+). MLS 5255326.","Cleveland"),
L("162 Lorenz Ave, Dayton, OH 45417","https://woehrmyerteam.com/home-search/listings/3567157481940818925-162-Lorenz-Avenue",80000,3,1,1344,"MLS – investor special, as-is","Investor special sold as-is, needs renovation (repair guess $35k+). Built 1920. MLS 967359; listed Aug 25, 2026.","Dayton"),
L("1019 Tecumseh St, Toledo, OH 43607","https://reckerteam.com/home-search/listings/4042427008104593819-1019-Tecumseh-Street",30000,3,2,1897,"MLS – cash only, needs renovation","Sold cash only, seller makes no repairs; needs renovation (repair guess $35k+). Built 1919. MLS 10013289; listed Sep 11, 2026.","Toledo"),
L("1312 Ellis Ave, Toledo, OH 43605","https://www.howardhanna.com/property/1312-ellis-avenue-toledo-oh-43605-390002800761",36500,3,1,1374,"MLS – gutted, cash only","Fully gutted, new roof in place, cash only (repair guess $45k+ to finish). Built 1917. MLS 10011593.","Toledo"),
L("989 Celina Ave, Akron, OH 44307","https://buyingclevelandhomes.com/listing/5242475/989-celina-avenue-akron-oh-44307/",60000,4,1,1844,"MLS – unfinished rehab, cash only, as-is","Investor-started renovation unfinished: walls done, electrical updated, new windows, materials stay; cash offers only, as-is (repair guess $25k). MLS 5242475.","Akron"),
L("415 Huffman St, Fort Wayne, IN 46808","https://www.reindiana.com/homes-for-sale/415-Huffman-Street-Fort-Wayne-IN-46808-440459464",89900,3,1,2064,"MLS – as-is cash offers only, tenant-occupied","As-is cash only; month-to-month tenant at $850/mo (24h notice to show). Listing agent estimates $30-40k repairs and ARV $145-160k (seller-side opinion, not verified). Built 1925. MLS 202642418.","Fort Wayne"),
]
ex={re.sub(r'[^a-z0-9]','',x['address'].split(',')[0].lower()) for x in d}
add=[n for n in new if re.sub(r'[^a-z0-9]','',n['address'].split(',')[0].lower()) not in ex]
d+=add
json.dump(d,open('ohio-leads.json','w'),indent=1) if False else None
raw=open('ohio-leads.json').read()
json.dump(d,open('ohio-leads.json','w'),indent=json.loads(json.dumps(1)) if raw.startswith('[\n ') and not raw.startswith('[\n  ') else (2 if raw.startswith('[\n  ') else None))
h=open('ohio.html').read()
h2=re.sub(r'const FALLBACK=\[.*?\];',lambda m:'const FALLBACK='+json.dumps(d)+';',h,count=1,flags=re.S)
now=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York'))
ts=now.strftime('%b %-d, %Y, %-I:%M %p')+' ET'
h2=re.sub(r'Last updated: [^·<]*?ET',lambda m:'Last updated: '+ts,h2,count=1)
open('ohio.html','w').write(h2)
print(len(add),ts)

import json,re,datetime,zoneinfo
d=json.load(open('leads.json'))
d.append(dict(address="11589 Nevada St, Weaubleau, MO 65774",url="https://joyce.remax-midstates.com/realestate/details/78728839/11589-nevada-street-weaubleau-mo-65774",price=39900,value=None,valueSource=None,beds=3,baths=1,sqft=1199,type="MLS – cash only, as-is auction property",note="1920 home on 0.27 ac, needs significant repair, no interior access. MLS 26048412, 131 days on site. Auction wording, so confirm assignability. No value estimate on listing, spread not calculated; verify comps.",foundDate="2026-12-06",spread=None,status="Active"))
json.dump(d,open('leads.json','w'),indent=1)
h=open('leads.html').read()
h=re.sub(r'const FALLBACK=.*?;</script>','const FALLBACK='+json.dumps(d).replace('\\','\\\\')+';</script>',h,count=1,flags=re.S)
t=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).strftime('%b %-d, %Y, %-I:%M %p')
h=re.sub(r'Last updated: [^·]*·','Last updated: '+t+' ET ·',h,count=1)
open('leads.html','w').write(h)

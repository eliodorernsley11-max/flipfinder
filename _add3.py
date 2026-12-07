import json,re,datetime,zoneinfo
d=json.load(open('leads.json'))
V="No value estimate on listing"
def L(a,u,p,b,ba,sq,t,note): return dict(address=a,url=u,price=p,value=None,valueSource=None,beds=b,baths=ba,sqft=sq,type=t,note=note+" No value estimate on listing, spread not calculated; verify comps and assignment terms.",foundDate="2026-12-07",spread=None,status="Active")
new=[
L("11321 Mount Overlook Ave, Cleveland, OH 44104","https://kaufmanrealty.com/listings/246853651/11321+Mount+Overlook+Avenue%2C+Cleveland%2C+OH+44104/",35000,3,2,None,"MLS – cash only, as-is, complete rehab","Complete rehab colonial built 1915, sold as-is where-is, cash only (repair guess $50k+). MLS 5242582; page shows Active but listing last modified Sep 8, 2026, so confirm still available."),
L("5715 Hege Ave, Cleveland, OH 44105","https://www.visionsalesteam.com/listings/5715-hege-avenue/44105/5254742",47000,3,2,650,"MLS – investor special, as-is","Investor special Cape Cod, needs remodeling, sold as-is, seller makes no repairs (repair guess $35k+). MLS 5254742."),
L("4072 E 106th St, Cleveland, OH 44105","https://jesseallisonteam.com/listing/5254808/4072-e-106th-street-cleveland-oh-44105/",50000,2,1,1826,"MLS – as-is, needs repairs","Needs repairs throughout, sold as-is, seller makes no repairs; new furnace (repair guess $30k+). Built 1910. MLS 5254808, 56 days on market."),
L("4425 Clarewood Ave, Dayton, OH 45431","https://www.tami-holmes.com/property-search/detail/387/974191/4425-clarewood-ave-dayton-oh-45431/",49900,2,1,768,"MLS – cash only, auction-style, no interior access","Cash sale only, no contingencies, drive-by only, boarded; needs cosmetics and cleanout (repair guess $20k). Auction wording with buyer premium, so confirm assignability. MLS 974191, listed ~Dec 3."),
L("551 Cedarhurst Ave, Dayton, OH 45402","https://daytonrelo.com/listings/1197573707",49900,2,1,1188,"MLS – cash only, auction-style, no interior access","Cash sale only, no contingencies, drive-by only; needs cosmetics, cleaning, a few windows (repair guess $20k). Auction wording, confirm assignability. MLS 1197573707, listed Dec 4, 2026."),
L("221 Norman Ave, Dayton, OH 45405","https://daytonrelo.com/listings/1197563666",49900,3,1,1345,"MLS – cash only, auction-style, no interior access","Cash sale only, proof of funds, no contingencies, drive-by only; needs large cleanout (repair guess $20k). Auction buyer premium, confirm assignability. MLS 1197563666, listed Dec 4, 2026."),
]
n=lambda a:re.sub(r'[^a-z0-9]','',a.split(',')[0].lower().replace('avenue','ave'))
ex={n(x['address']) for x in d}
add=[x for x in new if n(x['address']) not in ex]
d+=add
json.dump(d,open('leads.json','w'),indent=1)
h=open('leads.html').read()
h=re.sub(r'const FALLBACK=.*?;</script>',lambda m:'const FALLBACK='+json.dumps(d).replace('\\','\\\\')+';</script>',h,count=1,flags=re.S)
t=datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).strftime('%b %-d, %Y, %-I:%M %p')
h=re.sub(r'Last updated: [^·]*·','Last updated: '+t+' ET ·',h,count=1)
open('leads.html','w').write(h)
print(len(add),t)

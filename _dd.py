import json,re,sys
d=json.load(open('ohio-leads.json'))
def n(s): return re.sub(r'[^a-z0-9]','',s.lower().split(',')[0].replace('street','st').replace('avenue','ave').replace('drive','dr').replace('road','rd').replace('boulevard','blvd'))
S={n(x['address']) for x in d}
for a in sys.argv[1:]: print(a, 'DUP' if n(a) in S else 'new')

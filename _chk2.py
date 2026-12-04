import json,subprocess,re,concurrent.futures as cf
d=json.load(open('ohio-leads.json'))
r=json.load(open('_chk_res.json'))
ok={a for a,c,n,f in r if c=='200'}
a=[x for x in d if x['status']=='Active' and x['address'] in ok]
pat=re.compile(r'(Active Under Contract|Active|Pending|Contingent|Under Contract|Sold|Off Market|Withdrawn|Closed|Coming Soon|Temporarily Off|Expired|Cancel+ed)\b',re.I)
def chk(x):
    o=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',x['url']],capture_output=True,text=True,errors='ignore').stdout
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',o,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t);t=re.sub(r'\s+',' ',t)
    # meta/json status
    js=re.findall(r'(?:"(?:listingStatus|status|mlsStatus|propertyStatus|availability)"\s*:\s*"([^"]+)")',o)[:4]
    i=t.find(x['address'].split(',')[0].split()[0])
    seg=t[max(0,i):i+700] if i>=0 else t[:700]
    return x['address'],js,pat.findall(seg)[:4]
with cf.ThreadPoolExecutor(10) as ex:
    for res in ex.map(chk,a): print(res)

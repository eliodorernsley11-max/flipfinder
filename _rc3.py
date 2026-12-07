import json,subprocess,re,concurrent.futures as cf
l=json.load(open('leads.json'))
a=[x for x in l if x['status']=='Active'][-40:]
P=re.compile(r'(status[^a-z]{0,6}(pending|sold|contingent|under contract|off market|closed|withdrawn|cancel\w*|expired)|this (home|property|listing) (is|has been|was) (no longer|sold|pending)|no longer (available|for sale|on the market)|currently listed as (pending|sold|off)|\bmls status[^a-z]{0,6}(pending|sold|closed)|date sold)',re.I)
def chk(x):
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',x['url']],capture_output=True,text=True,errors='ignore')
    o=r.stdout;c=o.rsplit('\n',1)[-1]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',o,flags=re.S);t=re.sub(r'<[^>]*>',' ',t)
    return x['address'],c,[m.group(0) for m in P.finditer(t)][:3]
with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(chk,a): print(r)

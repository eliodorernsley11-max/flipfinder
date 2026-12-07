import subprocess,re,json,concurrent.futures as cf,sys
d=json.load(open('ohio-leads.json'))
urls=sys.argv[1:] or [x['url'] for x in d if x['status']=='Active' and 'usdaproperties' in x['url']]
def f(u):
    o=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36','-w','\n%{http_code}',u],capture_output=True,text=True,errors='ignore').stdout
    c=o.rsplit('\n',1)[-1]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',o,flags=re.S);t=re.sub(r'<[^>]*>',' ',t);t=re.sub(r'\s+',' ',t)
    st=(re.search(r'Listing Status: ([A-Za-z ]{3,30}?) (County|Source|Tax)',t) or [0,''])[1]
    gone=bool(re.search(r'no longer on the market',t,re.I)) or bool(re.search(r'pending|sold|closed|contract|contingent|withdrawn|expired|cancel',st,re.I)) or bool(re.search(r'(Contingent|Pending|Sold) .{0,30}Listed 20',t))
    return u,c,st,gone,len(t)
with cf.ThreadPoolExecutor(12) as ex: res=list(ex.map(f,urls))
print(json.dumps(res))

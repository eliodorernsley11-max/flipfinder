import subprocess,re,sys,json,concurrent.futures as cf
def f(u):
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36','-w','\n%{http_code}',u],capture_output=True,text=True,errors='ignore')
    o=r.stdout;c=o.rsplit('\n',1)[-1]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',o,flags=re.S);t=re.sub(r'<[^>]*>',' ',t);t=re.sub(r'&[a-z#0-9]+;',' ',t);t=re.sub(r'\s+',' ',t)
    g=lambda p:(re.search(p,t,re.I) or [None,None])[1]
    about=g(r'About This Property(.{0,700}?)Show more')
    return dict(u=u,code=c,price=g(r'Asking price \$([\d,]+)'),avg=g(r'Avg\. estimated value \$([\d,]+)'),status=g(r'Listing Status: ([A-Za-z ]{3,30}) County'),flag=bool(re.search(r'(Contingent|Pending|Sold) .{0,30}Listed 20',t)),bb=g(r'(\d+ Bedrooms? [\d.]+ Bathrooms? [\d,]+ Sq Ft)'),listed=g(r'Listed (20\d\d-\d\d-\d\d)'),about=about)
with cf.ThreadPoolExecutor(10) as ex:
    print(json.dumps(list(ex.map(f,sys.argv[1:]))))

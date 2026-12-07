import subprocess,re,sys,json
P=re.compile(r'.{0,70}(pending|sold|contingent|under contract|wholesal|assign|cash only|cash or|as-is|as is|below the average|Avg\. estimated value|Asking price|Listed 20).{0,110}',re.I)
for u in sys.argv[1:]:
    r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36','-w','\n%{http_code}',u],capture_output=True,text=True,errors='ignore')
    o=r.stdout;c=o.rsplit('\n',1)[-1]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',o,flags=re.S);t=re.sub(r'<[^>]*>',' ',t);t=re.sub(r'\s+',' ',t)
    print('##',u,c,len(t))
    for m in list(P.finditer(t))[:9]: print('  ',m.group(0))

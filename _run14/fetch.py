import json,re,html,subprocess,concurrent.futures as cf,time,os,hashlib
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
os.makedirs('det',exist_ok=True)
def get(u,cache=True):
    fn='det/'+hashlib.md5(u.encode()).hexdigest()+'.html'
    if cache and os.path.exists(fn) and os.path.getsize(fn)>20000:
        return open(fn,errors='ignore').read(),'200'
    o,code='',''
    for a in range(3):
        r=subprocess.run(['curl','-sL','-m','30','-A',UA,'-H','Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','-H','Accept-Language: en-US,en;q=0.9','-w','\n%{http_code}',u],capture_output=True,text=True,errors='ignore')
        o=r.stdout; code=o.rsplit('\n',1)[-1]
        if code in ('200','404','410') and 'Attention Required' not in o:
            if code=='200': open(fn,'w').write(o)
            return o,code
        time.sleep(3+3*a)
    return o,code
def parse(u):
    h,code=get(u)
    ld=None
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
        try:
            j=json.loads(m)
            if isinstance(j,dict) and j.get('@type')=='RealEstateListing': ld=j
        except Exception: pass
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]*>',' ',t)); t=re.sub(r'\s+',' ',t)
    g=lambda p:(re.search(p,t,re.I) or [None,None])[1]
    about=g(r'About This Property(.{0,3000}?)(?:Show more|Price analysis|Property Details)')
    out=dict(url=u,code=code)
    if ld:
        out['name']=ld.get('name'); out['posted']=(ld.get('datePosted') or '')[:10]
        out['price']=ld['offers'].get('price'); out['avail']=ld['offers'].get('availability')
        ab=ld.get('about',{})
        out['beds']=ab.get('numberOfBedrooms'); out['baths']=ab.get('numberOfBathroomsTotal'); out['sqft']=(ab.get('floorSize') or {}).get('value')
        out['ptype']=ab.get('@type')
    avg=g(r'Avg\. estimated value \$([\d,]+)')
    out['avg']=int(avg.replace(',','')) if avg else None
    out['ests']=re.findall(r'(Quantarium|Collateral Analytics|Cotality)(?:™)? \$([\d,]+)',t)[:3]
    out['status']=g(r'Listing Status: ([A-Za-z ]{3,30}?) (?:County|Source|Tax)')
    out['auction']=g(r'Auction: (\w+)')
    out['about']=about
    out['gone_phrase']=bool(re.search(r'no longer on the market',t,re.I))
    out['nowholesale']=bool(re.search(r'no wholesal|no assignment|not assignable|assignments? (?:are )?not (?:allowed|permitted)',t,re.I))
    return out
if __name__=='__main__':
    s=json.load(open('sitemap_diff.json'))['all']
    urls=[u for u,m in s.items() if m>='2026-12-05']
    res=[]
    with cf.ThreadPoolExecutor(6) as ex:
        for r in ex.map(parse,urls):
            res.append(r)
    json.dump(res,open('recent_scan.json','w'),indent=1)
    print('done',len(res),sum(1 for r in res if r['code']=='200'))

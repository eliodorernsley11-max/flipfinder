import json,sys,concurrent.futures as cf
from fetch import parse
n=json.load(open('newu.json'))
st=sys.argv[1].split(',')
urls=[u for u in n if u.split('/')[4] in st]
out=sys.argv[2]
res=[]
with cf.ThreadPoolExecutor(8) as ex:
    for i,r in enumerate(ex.map(parse,urls)):
        res.append(r)
        if i%200==0: json.dump(res,open(out,'w'))
json.dump(res,open(out,'w'));print('done',len(res),sum(r['code']=='200' for r in res))

import sys,json,time;sys.argv=['x','code'];sys.path.insert(0,'code')
from edgecover import *
G=[];N=[];BAD=[]
for r in ('A1','A2','A3','B1','B2','B3'):
    c=1 if r[0]=='A' else 0
    for l in open('runs/ec.%s.txt'%r):
        try:d=json.loads(l)
        except:continue
        if isinstance(d.get('neg'),list):N+=[(*b,) for b in d['neg']]
        if 'negb' in d:N+=[tuple(b[:4]) for b in d['negb']]
        if 'ok' in d:G+=[(*b,d['y'],c) for b in d['ok']]
        if isinstance(d.get('bad'),list):BAD.append((*d['bad'],c))
t=time.time();n=0
for c in (0,1):
    b=np.array([v[:6] for v in BAD if v[6]==c])
    for a in range(0,len(b),64):
        ok,_=prove(*b[a:a+64].T,.974,900,c);assert ok.all();G+=[(*v,.974,c) for v in b[a:a+64].tolist()]
G=[tuple(float(x) for x in g) for g in G];N=sorted(set(tuple(float(x) for x in g) for g in N))
print(len(G),len(BAD),len(N),time.time()-t,{y:sum(g[6]==y for g in G) for y in set(g[6] for g in G)});A=np.array(G);print(A.min(0),A.max(0));json.dump({"good":G,"neg":N},open('runs/edge.json','w'))

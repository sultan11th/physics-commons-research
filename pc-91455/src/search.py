"""search for the certificate boxes (which resolution and which b nodes work). not part of the proof: verify.py rechecks every box.
usage, from inside out/: python3 -I src/search.py OUT.json PROCESSES e1:e2:dz:mode ...   mode 0: all b>=0, mode s: strip box
the certificate was made with .03:.1:.05:0 .1:.36:.03:0 .36:.44:.015:0 .44:1.5:.02:s 1.5:3:.02:0 3:12:.04:0 12:150:.04:0"""
import importlib.util
sp = importlib.util.spec_from_file_location('v', 'verify.py'); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v); globals().update({k: x for k, x in vars(v).items() if not k.startswith('__')})
from multiprocessing import Pool
FT = floor_table()
def attempt(a):
    e1,e2,mode=a
    if e1<.1: cfg=[dict(N=1440,NTH=70),dict(N=1440,NTH=110,NM=500)]
    elif e1<12: cfg=[dict(N=720,NTH=60),dict(N=720,NTH=90,Nt=600),dict(N=1440,NTH=100,Nt=800),dict(N=1440,NTH=140,NM=500,Nt=1200)]
    elif e1<40: cfg=[dict(N=720,NTH=100,NM=400,Nt=900),dict(N=1440,NTH=130,NM=600,Nt=1500)]
    else: cfg=[dict(N=1440,NTH=160,NM=800,Nt=2400),dict(N=1440,NTH=250,NM=1000,Nt=3000),dict(N=1440,NTH=300,NM=1500,Nt=3500)]
    if .5<e1<1.2: cfg=cfg[2:]
    Af=floor(FT,e1);last=None
    for c in cfg:
        t=time.time();B=Prover(e1,e2,**c);r=prove(B,Af,0. if mode=='0' else 1.4);r.update(e2=e2,cfg=c,mode=mode,t=round(time.time()-t,2))
        if r['ok']:break
        last=r
    if r['ok'] and mode=='s':
        for c in (dict(N=720,NTH=80,nw=16),dict(N=720,NTH=120,nw=20),dict(N=1440,NTH=140,nw=24)):
            t=time.time();c2=dict(c);nw=c2.pop('nw');q=strip(Strip(e1,e2,NM=250,Nt=300,**c2),1.4,nw);r['strip']=dict(ok=bool(q[0]),w=float(q[1]) if q[0] else str(q[1:]),cfg=c,t=round(time.time()-t,2))
            if q[0]:break
        r['ok']=bool(q[0])
    r={k:(float(v) if isinstance(v,np.floating) else v) for k,v in r.items()};return r
def job(a):
    e1,e2,mode,d=a
    try: r=attempt((e1,e2,mode))
    except AssertionError as x: r=dict(ok=False,why='assert '+str(x),e=e1,e2=e2,mode=mode,t=0)
    if r['ok'] or d==0: res=[r]
    else: m=float('%.6g'%sqrt(e1*e2));res=job((e1,m,mode,d-1))+job((m,e2,mode,d-1))
    return res
def segs(L):
    out=[]
    for a,b,dz,mode in L:
        n=int(np.ceil(log(b/a)/dz-1e-9));q=[float('%.6g'%(a*(b/a)**(i/n))) for i in range(n+1)];q[0]=a;q[-1]=b;out+=[(x,y,mode,2) for x,y in zip(q,q[1:])]
    return out
if __name__=="__main__":
    name=sys.argv[1];L=[(float(a),float(b),float(c),d) for a,b,c,d in (x.split(':') for x in sys.argv[3:])];L=segs(L);t=time.time()
    with Pool(int(sys.argv[2])) as p:R=[r for q in p.imap(job,L,chunksize=1) for r in q]
    json.dump(R,open(name,'w'),default=float);bad=[r for r in R if not r['ok']]
    print(name,'boxes',len(R),'bad',len(bad),'cpu',sum(r['t']+r.get('strip',{}).get('t',0) for r in R),'wall',round(time.time()-t,1))
    for r in bad[:15]: print({k:v for k,v in r.items() if k not in('b','cfg')})

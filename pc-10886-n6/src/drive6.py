# Adaptive driver for the two intervals next to 1/2.
import sys; sys.path.insert(0,'work')
from fit5 import *
from multiprocessing import Pool
import math
GAP=[('1.41205','1.41315'),3]
TILES={'E0':('.5','.50002',2.56,.98,11),'E1':('.5','.5002',2.56,.95,11),'E2':('.5','.501',2.56,.90,11),'D3':('.51811','.51820',1.7693,.682,13),'D2':('.51811','.51820',1.7693,.682,15),'C1':('.5','.501',2.56,.86,9),'C2':('.502','.505',2.62,.75,9),'C3':('.505','.51',2.71,.70,9),'D0':('.51811','.51820',1.7693,.682,11),'D1':('.51811','.51820',1.7693,.6815,11),'A0':('.5','.505',2.62,.68,9),'A1':('.505','.51',2.71,.68,9),'A2':('.51','.515',2.80,.68,9),'A3':('.515','.5182',2.853,.68,11),
       'B2':('.5182','.5205',2.885,.675,11),'C0':('.5','.502',2.56,.80,9),
       'B0':('.5182','.53',2.906,.65,9),'B1':('.53','.5405',3.058,.65,9)}
def smax(f):
    c=2+math.cos(f); return math.log((c-math.sqrt(c*c-1))/core.RS)
def clip(c):
    s0,s1,f0,f1=c; m=math.ceil(smax(f1)*64+.02)/64; s1=min(s1,m)
    return None if s1<=s0 else (s0,s1,f0,f1)
F1=1.578125
START=[(-1.25,-.5,0,.5),(-1.25,-.5,.5,F1),(-.5,.5,0,.25),(-.5,.5,.25,.5),(-.5,0,.5,1.),(-.5,0,1.,F1),(0,.5,.5,.75),(0,.5,.75,1.),(0,.25,1.,1.375),(0,.25,1.375,F1),(.25,.5,1.,1.375),(.25,.5,1.375,F1)]
if len(sys.argv)>4: START=eval(sys.argv[4])
_F={}
def work(j):
    tl,c,L=j; x0,x1,Gh,t,_=TILES[tl]; k=(tl,L)
    if k not in _F: _F.clear(); _F[k]=Fitter(L,x0,x1,gap=GAP if tl[0]=='D' else None,step=.06)
    t0=time.time()
    try: o=_F[k].cell(c,t,Gh,maxit=12,ng=(3,3),Ab=3e3)
    except Exception as e: o=dict(ok=False,why='exc '+repr(e)[:200])
    o.update(tile=tl,L=L,cell=c,time=time.time()-t0); return o
F3=[0,.53125,1.0625,F1]; F6=[0,.25,.5,.75,1.,1.28125,F1]
EST=[(a,b,F3[i],F3[i+1]) for a,b in ((-2.,-1.625),(-1.625,-1.25),(-1.25,-.875)) for i in range(3)]+[(a,b,F6[i],F6[i+1]) for a,b in ((-.875,-.5),(-.5,-.25),(-.25,.0625),(0,.25),(.25,.5)) for i in range(6)]
EX0=[(-2.625,-2.,0,.75),(-3.25,-2.625,0,.75),(-3.25,-2.625,.75,F1),(-4.,-3.25,0,.75),(-4.,-3.25,.75,F1)]
if __name__=='__main__':
    names=sys.argv[1].split(','); np_=int(sys.argv[2]); out=open(sys.argv[3],'a')
    with Pool(np_) as P:
        pend=[]
        def sub(tl,c,L):
            c=clip(c)
            if c: pend.append(((tl,c,L),P.apply_async(work,((tl,c,L),))))
        for n in names:
            cov=set()
            for l in open(sys.argv[3]):
                o=json.loads(l)
                if o['tile']==n: a,b,p,q=[int(round(v*64)) for v in o['cell']]; cov|={(i,k) for i in range(a,b) for k in range(p,q)}
            def new(c):
                c=clip(c)
                if not c: return False
                a,b,p,q=[int(round(v*64)) for v in c]; return any((i,k) not in cov for i in range(a,b) for k in range(p,q))
            for c in filter(new,EST+(EX0 if n=='E0' else [])): sub(n,c,TILES[n][4])
        while pend:
            time.sleep(.5)
            for it in list(pend):
                (tl,c,L),r=it
                if not r.ready(): continue
                pend.remove(it); o=r.get(); print(tl,c,L,o['ok'],o.get('why',''),o.get('mu',''),round(o['time']),'pending',len(pend),flush=True)
                if o['ok']: o['mu']=float(o['mu']); out.write(json.dumps(o)+'\n'); out.flush(); continue
                s0,s1,f0,f1=c; big=max(s1-s0,f1-f0)
                if o.get('why','').startswith('exc'): continue
                if L==9: sub(tl,c,11)
                elif L==11 and tl[0]=='E' and big<=.3 and big>.13: sub(tl,c,13)
                elif L==11 and big<=.13: sub(tl,c,13)
                elif L==13 and big<=.07: sub(tl,c,15)
                else:
                    q=lambda v: round(v*64)/64
                    if s1-s0>f1-f0: m=q((s0+s1)/2); sub(tl,(s0,m,f0,f1),L); sub(tl,(m,s1,f0,f1),L)
                    else: m=q((f0+f1)/2); sub(tl,(s0,s1,f0,m),L); sub(tl,(s0,s1,m,f1),L)
    print('ALL DONE')

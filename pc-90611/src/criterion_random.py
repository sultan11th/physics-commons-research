import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from criterion_lp import solve
random.seed(int(sys.argv[2]));n=int(sys.argv[3]);dens=float(sys.argv[4]);t0=time.time();T=float(sys.argv[5])
worst=0;k=0
while time.time()-t0<T:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99,random.random()]) for e in itertools.combinations(range(n),2) if random.random()<dens}
    nb=random.randint(2,n-1);B=random.sample(range(1,n),nb)
    try: r=solve(n,P,B)
    except Exception as ex: print('err',ex);continue
    if r[1] is None: print('status',r[0]);continue
    k+=1
    if r[1]>1e-7:
        worst=max(worst,r[1]);print('SLACK',r[1],n,B,P,r[2],flush=True)
print('done',n,k,'worst',worst)

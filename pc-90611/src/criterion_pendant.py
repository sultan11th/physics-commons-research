import sys,random,itertools,time
sys.path.insert(0,sys.argv[1])
from criterion_lp import solve
random.seed(int(sys.argv[2]));ni=int(sys.argv[3]);nl=int(sys.argv[4]);dens=float(sys.argv[5]);t0=time.time();k=0;bad=0;n=ni+nl;w=0
while time.time()-t0<50:
    P={e:random.choice([.01,.1,.3,.5,.7,.9,.99]) for e in itertools.combinations(range(ni),2) if random.random()<dens}
    B=list(range(ni,n)); at=random.sample(range(1,ni),nl) if nl<ni else [random.randrange(1,ni) for _ in B]
    for a,b in zip(at,B): P[(a,b)]=random.choice([.1,.5,.9,1.])
    r=solve(n,P,B);k+=1
    if r[0]: print('st',r[0])
    elif r[1]>1e-6:
        bad+=1;w=max(w,r[1])
        if bad<4:print('INF',r[1],r[2],P,flush=True)
print(ni,nl,'tests',k,'infeasible',bad,w,'vars',r[2])

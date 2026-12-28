"""Tests verify.py enclosures against 50-digit mpmath. usage: python3 -I enclosure_test.py DIR_OF_VERIFY SEED"""
import sys; sys.path.insert(0,sys.argv[1]); import numpy as np, mpmath as mp, verify as V
mp.mp.dps=50; np.seterr(all="ignore"); R=np.random.default_rng(int(sys.argv[2])); bad=0; cnt=0
def inside(iv,k,v):
    global bad,cnt; cnt+=1; bad+=not (mp.mpf(float(iv.lo[k]))<=v<=mp.mpf(float(iv.hi[k])))
# elementary operations, also at extreme sizes
n=300
for rep in range(4):
    ex=(3,100,150,8)[rep]
    mk=lambda:(lambda c,w:V.I(c-w,c+w))(R.choice([-1,1],n)*10**R.uniform(-ex,ex,n),10**R.uniform(-ex-3,0,n))
    a,b=mk(),mk(); pt=lambda t:[mp.mpf(float(l))+(mp.mpf(float(h))-mp.mpf(float(l)))*mp.mpf(float(z)) for l,h,z in zip(t.lo,t.hi,R.random(n))]
    pa,pb=pt(a),pt(b); s,d,m,q,sq=a+b,a-b,a*b,a/b,a.sqr()
    for k in range(n):
        inside(s,k,pa[k]+pb[k]); inside(d,k,pa[k]-pb[k]); inside(m,k,pa[k]*pb[k]); inside(sq,k,pa[k]**2)
        inside(q,k,pa[k]/pb[k])
F=[mk() for _ in range(9)]; G=[mk() for _ in range(9)]; pF=[pt(t) for t in F]; pG=[pt(t) for t in G]
c=V.conv((np.array([t.lo for t in F]),np.array([t.hi for t in F])),(np.array([t.lo for t in G]),np.array([t.hi for t in G])),8,1,7)
for k in range(n): inside(c,k,sum(pF[j][k]*pG[8-j][k] for j in range(1,8)))
for t in np.linspace(0,1,101): cnt+=1; bad+=not (V.expup(np.array([t]))[0]>=mp.exp(mp.mpf(float(t))))
print("operations: %d tests, %d failures"%(cnt,bad)); b0=bad; cnt=0
# trajectories: 50-digit Taylor solution from the series at q=0 with order 40
def traj(r,qs):
    k=r+1/r; N=40; a=[k]; y=[r]; v=[r]; g=[1/r]; E=[(r*r+1)/k/5]
    for j in range(1,N):
        a.append(g[j-1]*2/5/j); w=E[j-1]-v[j-1]
        y.append((a[j]-y[j-1]+w/r**2+sum(v[i]*g[j-i] for i in range(1,j))/r)/(j+1-1/r**2)); v.append(y[j]+w)
        g.append(-sum(v[i]*g[j-i] for i in range(1,j+1))/r)
        E.append((sum(y[i]*y[j-i] for i in range(j+1))/5-sum(E[i]*a[j-i] for i in range(j)))/a[0])
    q=mp.mpf(1)/32; A=sum(c*q**i for i,c in enumerate(a)); X=q*sum(c*q**i for i,c in enumerate(y)); out=[]
    def f(q,A,X):
        G=q/((X+(X*X+q*q)/(5*A))/(1+q)); return 2*G/5,A-X-G
    def ts(q,A,X,h,M=24):
        a=[A];x=[X];C=[];p=[];g=[]
        for k in range(M):
            s=sum(x[i]*x[k-i] for i in range(k+1))+(q*q if k==0 else 2*q if k==1 else 1 if k==2 else 0)
            C.append((s/5-sum(C[i]*a[k-i] for i in range(k)))/A); p.append((x[k]+C[k]-(p[k-1] if k else 0))/(1+q))
            g.append(((q if k==0 else 1 if k==1 else 0)-sum(g[i]*p[k-i] for i in range(k)))/p[0])
            a.append(2*g[k]/5/(k+1)); x.append((a[k]-x[k]-g[k])/(k+1))
        return sum(c*h**i for i,c in enumerate(a)),sum(c*h**i for i,c in enumerate(x))
    for qe in qs:
        qe=mp.mpf(float(qe))
        while q<qe:
            p=(X+(X*X+q*q)/(5*A))/(1+q); h=min(qe-q,q/6,p*p*(1+q)/q/12,mp.mpf(1)/16); A,X=ts(q,A,X,h); q+=h
        out.append((A,X))
    return out
for r,w in ((1.0005,4e-4),(1.3,1e-3),(3.1,1e-3),(5.0,1e-3),(5.26676,1e-7),(5.5,1e-3),(20.,1e-2)):
    rr=r+w*R.uniform(-1,1); T,ok,_,_=V.start(np.array([r-w]),np.array([r+w]),0.0625,12); rec=[(T.q[0],T.box())]; tr=[]
    V.run(np.array([r-w]),np.array([r+w]),q0=0.0625,N=12,th=0.2,trace=tr); rec+=[(t[0].q[0],t[0].box()) for t in tr[4::12]]
    for (q,(a,x)),(A,X) in zip(rec,traj(mp.mpf(float(rr)),[t[0] for t in rec])): inside(a,0,A); inside(x,0,X)
# ratio of differences at q=17/2 for two pairs inside the window, against the certified interval of verify.py
rK=5.2662; import math; K=5.45663667719; rK=(K+math.sqrt(K*K-4))/2
for d1,d2 in ((-9e-8,8e-8),(1e-8,1.1e-8)):
    (A1,X1),=traj(mp.mpf(rK)+mp.mpf(d1),[8.5]); (A2,X2),=traj(mp.mpf(rK)+mp.mpf(d2),[8.5]); t=(A2-A1)/(X2-X1); cnt+=1
    bad+=not (mp.mpf("-0.487")<t<mp.mpf("-0.442") and X2>X1 and min(A1,A2)>mp.mpf("31.704")); print("ratio at 17/2:",mp.nstr(t,12),"a:",mp.nstr(A1,8),"x:",mp.nstr(X1,8))
print("trajectory enclosures: %d tests, %d failures"%(cnt,bad-b0)); sys.exit(bad>0)

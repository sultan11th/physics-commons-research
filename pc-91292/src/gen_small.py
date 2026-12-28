# Linear program for 0 < t <= t0 (floating point search, not part of the proof). usage: gen_small.py OUT.json goal lpmethod t0 degree
import numpy as np, sys, json
from numpy.polynomial import legendre as L, polynomial as P
from scipy.optimize import linprog
def lap(p): return P.polymul([1,-2,1],P.polyder(P.polymul([1,0,-1],P.polyder(p))))
x=np.linspace(-9,9,1201); z=np.tanh(x); t0=float(sys.argv[4]); NG=int(sys.argv[5]); NH=NG-1
C0=[];C1=[];C2=[];sc=[]
for n in list(range(2,NG+1,2))+list(range(1,NH+1,2)):
    g=L.leg2poly([0]*n+[1]); L1=lap(g);L2=lap(L1)
    if n%2==0: C0.append(P.polyval(z,L1));C1.append(P.polyval(z,L2)/2);C2.append(P.polyval(z,lap(L2))/6);sc.append(1/(n*(n+1)))
    else: C0.append(2*P.polyval(z,g));C1.append(P.polyval(z,L1));C2.append(P.polyval(z,L2)/2);sc.append(1.)
sc=np.array(sc); C0,C1,C2=[np.array(c).T*sc for c in (C0,C1,C2)]; N=len(sc); o=np.ones((len(x),1)); k=100.
ng=NG//2; Zh=C2.copy();Zh[:,:ng]=0; Zg=C2.copy();Zg[:,ng:]=0; z0=0*o
# remainder: S >= (1/2) sup Lap^2 h and S >= (1/2) sup (Lap^3 G/2 + Lap^2 h), one sided. Columns hold Lap^3 G/6 and Lap^2 h/2
A=np.vstack([np.hstack([C0,z0,o]),np.hstack([C0+t0*C1,t0**2*k*o,o]),np.hstack([Zh/k,-o,z0]),np.hstack([(1.5*Zg+Zh)/k,-o,z0])])
b=np.r_[x**2,x**2,np.zeros(2*len(x))]
goal=float(sys.argv[2])
best=None
for lim in (3,100):
    q=linprog(np.r_[np.zeros(N+1),-1],A_ub=A,b_ub=b,bounds=[(-lim,lim)]*N+[(0,None)]+[(None,goal)],method=sys.argv[3],options=dict(time_limit=15))
    print(lim,q.status,q.x is not None and (q.x[-1],q.x[N:N+1]*k),flush=True)
    if q.x is not None and (best is None or q.x[-1]>best.x[-1]): best=q
r=best
a=r.x[:N]*sc; print('goal',goal,'S',r.x[N:N+1]*k)
json.dump(dict(t0='1/%d'%round(1/t0),den=10**12,G={str(n):int(round(a[i]*10**12)) for i,n in enumerate(range(2,NG+1,2))},H={str(n):int(round(a[ng+i]*10**12)) for i,n in enumerate(range(1,NH+1,2))}),open(sys.argv[1],'w'))

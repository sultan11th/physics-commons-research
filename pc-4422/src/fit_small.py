# Run inside out/src. Reads ../runs/ed_*.txt
# Fit of the boson formula to N=6..10 only. Prints the parameters frozen in verify.py
import numpy as np
from scipy.optimize import least_squares
def get(N,name='lit'):
    R={}
    for l in open(f'../runs/ed_{name}_{N}.txt'):
        t=l.split();_,Q,D,n=map(int,t[:4]);E=[float(x) for x in t[6:t.index('|')]]
        for (q,d) in {(Q,D),(D,Q)}: R[q,d,(5*n+Q*D)%(5*N)]=E
    return R
P2=2*np.pi
def E(p,N,q,d,a,b):
    e,vR,vL,c,rho,G,K,a1,a2,a3,a4,a5,a6,g1=p
    j=q+d-2*rho*N;u=q-d;hL=u*u/20+b
    x=P2/N*(vR*(j*j/20+a)+vL*hL-c*(vR+vL)/24)
    x+=P2/N**2*(G*(j**3/20+3*j*a)+K*j*(hL-1/24)+g1*j)
    x+=P2/N**3*(a1*j**4/100+a2*j*j/10*hL+a3*hL*hL+a4*j*j/10+a5*hL+a6)
    return e*N+x
def data(Ns,name,rho,Emax,desc=True,rng=9):
    rows=[]
    for N in Ns:
        R=get(N,name);E0=min(v[0] for v in R.values());c0=int(round(rho*N));vR,vL=.98,.475;G={}
        for q in range(c0-rng,c0+rng+1):
            for d in range(c0-rng,c0+rng+1):
                for a in range(3):
                    for b in range(4):
                        e=P2*(vR*((q+d-2*rho*N)**2/20+a)+vL*((q-d)**2/20+b))
                        G.setdefault((q%5,d%5,(q*d+5*a-5*b)%(5*N)),[]).append((e,q,d,a,b))
        for k,L in G.items():
            L.sort()
            if k in R and k[1]>=k[0] and L[0][0]<Emax and L[1][0]>L[0][0]+0.6 and (L[0][3],L[0][4])in((0,0),(1,0),(0,1)):
                if desc or L[0][3]+L[0][4]==0: rows.append((N,)+L[0][1:]+(R[k][0],))
    return np.array(rows)
def fit(rows,free,p0):
    A=rows.T;p=p0.copy()
    f=lambda x:(lambda pp:A[0]*(E(pp,*A[:5])-A[5]))(np.r_[[x[free.index(i)] if i in free else p0[i] for i in range(14)]])
    r=least_squares(f,p0[free],x_scale='jac',max_nfev=2000);p[free]=r.x
    return p,r.fun
p0=np.array([.45,.98,.475,1.,.198,-1.,.6]+[0.]*7)
p,r=fit(data([6,7,8,9,10],'lit',.198,2.5),list(range(14)),p0)
print([float('%.7g'%x) for x in p]);print('levels',len(r),'rms',np.sqrt(np.mean(r**2)))

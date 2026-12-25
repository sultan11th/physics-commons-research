#!/usr/bin/env python3
"""Numerical scan (not a proof). Family 2: is the locality threshold in eta given by max_rho V(b, eta, rho) = 0 ?
For each b the linear program for q (all one-sided conditions of a pure state with in-plane Bloch vector r) is solved on a
grid of r, then refined. Slack < 0 means nonlocal. Usage: python3 -I window_scan.py [processes]"""
import sys, itertools
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linprog, minimize, minimize_scalar, brentq
ang=[2*np.pi*k/3 for k in (1,2,3)]
N=np.array([[np.cos(a),np.sin(a),0.] for a in ang])   # third axis = out of plane
def biases(f,b): return np.array([b,b,b]) if f==1 else np.array([-b,b,-b])
strat=list(itertools.product((1,-1),repeat=3))
def posT(tr,det):  # trace of positive part of 2x2 hermitian
    d=np.sqrt(max(tr*tr/4-det,0)); return max(tr/2+d,0)+max(tr/2-d,0)
def sqrtrho(r):
    R=np.linalg.norm(r); 
    p,m=np.sqrt((1+R)/2),np.sqrt((1-R)/2)
    return (p+m)/2,((p-m)/2*r/R if R>1e-14 else 0*r)
def sandwich(s,g):  # S G S with S=s0+s.sig, G=g0+g.sig
    s0,sv=s; g0,gv=g; sg=sv@gv; s2=sv@sv
    return (g0*(s0*s0+s2)+2*s0*sg, 2*s0*g0*sv+(s0*s0-s2)*gv+2*sg*sv)
def enc(A):  # max tr L, L<=A_x: 2*max_l min_x (a0-|a-l|); solved as SOCP by smooth descent on convex fn in plane
    a0=np.array([a[0] for a in A]); av=np.array([a[1] for a in A])
    # candidates: single point, pair, triple (additively weighted enclosing circle)
    best=None
    F=lambda l: np.max(np.linalg.norm(av-l,axis=1)-a0)
    c=[]
    for i in range(3): c.append(av[i])
    for i in range(3):
        for j in range(i):
            d=np.linalg.norm(av[i]-av[j])
            if d>1e-14:
                t=(d+a0[i]-a0[j]); t=t/2  # dist from i
                if 0<=t<=d: c.append(av[i]+(av[j]-av[i])*t/d)
    # Apollonius: |l-a_i|=R+a0_i
    u=av[1]-av[0]; w=av[2]-av[0]
    M=2*np.array([[u@u,u@w],[u@w,w@w]])
    if abs(np.linalg.det(M))>1e-14:
        # l=a_0+x u+y w ; 2 l.u = |u|^2 -( (R+a1)^2-(R+a0)^2 )
        k0=np.array([u@u-a0[1]**2+a0[0]**2, w@w-a0[2]**2+a0[0]**2]); k1=-2*np.array([a0[1]-a0[0],a0[2]-a0[0]])
        x0=np.linalg.solve(M,k0); x1=np.linalg.solve(M,k1)
        p=x0[0]*u+x0[1]*w; q=x1[0]*u+x1[1]*w
        ro=np.roots([q@q-1,2*p@q-2*a0[0],p@p-a0[0]**2])
        for R in ro:
            if abs(R.imag)<1e-9: c.append(av[0]+p+q*R.real)
    return -2*min(F(l) for l in c)
def slack(bv,eta,r,full=False):
    s=sqrtrho(r); det=(1-r@r)/4
    M=lambda x,a:((1+a*bv[x])/2, a*eta*N[x]/2)
    mu=bv+eta*N@r
    A=[];B=[]
    def add(row,rhs): A.append(row);B.append(rhs)
    for x in range(3):
        for y in range(x):
            for a in (1,-1):
                for c in (1,-1):
                    g=(M(x,a)[0]+M(y,c)[0]-1, M(x,a)[1]+M(y,c)[1])
                    tr=g[0]+g[1]@r; d=det*(g[0]**2-g[1]@g[1])
                    row=[-1.*(l[x]==a and l[y]==c) for l in strat]; add(row+[1.],-posT(tr,d))
    for i,l in enumerate(strat):
        ms=[M(x,l[x]) for x in range(3)]
        g=(sum(m[0] for m in ms)-2,sum(m[1] for m in ms))
        e=np.zeros(9); e[i]=-1;e[8]=1; add(e,-posT(g[0]+g[1]@r,det*(g[0]**2-g[1]@g[1])))
        e=np.zeros(9); e[i]=1;e[8]=1; add(e,enc([sandwich(s,m) for m in ms]))
    Ae=[[1.]*8+[0]]+[[float(l[x]) for l in strat]+[0] for x in range(3)]
    R=linprog([0]*8+[-1],A_ub=np.array(A),b_ub=B,A_eq=Ae,b_eq=[1,*mu],bounds=[(0,1)]*8+[(None,None)],method='highs')
    return (R.x[8],R) if full else R.x[8]
s3=3**.5
def V(b,e,p):
    t=(3*b-1)/2; T=t-e*p
    return e*(np.sqrt(4-3*p*p)+np.sqrt(3*(1-p*p)))/4+(T+np.sqrt(T*T+(1-p*p)*(e*e-t*t)))/2-1
def mx(b,e):
    p=np.linspace(-.999,.999,2001); v=V(b,e,p); i=v.argmax()
    r=minimize_scalar(lambda x:-V(b,e,x),bounds=(p[max(i-1,0)],p[min(i+1,2000)]),method='bounded',options=dict(xatol=1e-12)); return -r.fun,r.x
def job(a):
    b,kind=a; bv=biases(2,b); s3=3**.5
    top=min(s3-np.sqrt(1+2*b*b),1-b,np.sqrt(3-2*b*b)-1)
    if mx(b,top)[0]>0: th=brentq(lambda e:mx(b,e)[0],top-.02,top); e=th-2e-5 if kind else th+2e-5
    else: th=None; e=top
    out=[]
    for R in np.linspace(0,.995,17):
        for ph in np.linspace(-90,90,25): # reflection symmetry about n2
            t=np.radians(240+ph)
            for s in (1,-1): out.append((slack(bv,e,s*R*np.array([np.cos(t),np.sin(t),0])),s*R,t))
    out.sort(); best=(9,)
    for s,R,t in out[:3]:
        m=minimize(lambda v:slack(bv,e,min(max(v[0],-.9999),.9999)*np.array([np.cos(v[1]),np.sin(v[1]),0])),[R,t],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-12,maxfev=250))
        best=min(best,(m.fun,m.x[0],np.degrees(m.x[1])))
    return b,th,top,kind,out[0][0],best
if __name__=='__main__':
    print('b, V threshold in eta (None if V<=0 up to the pair boundary), pair boundary, eta tested relative to threshold (offset 2e-5), grid slack, refined slack and state')
    P=lambda b:min(s3-np.sqrt(1+2*b*b),1-b)
    print('sign changes of max_rho V on the pair boundary (states along n_2, this inequality only): b = %.6f and %.6f'%(brentq(lambda b:mx(b,P(b))[0],.42,.44),brentq(lambda b:mx(b,P(b))[0],2*s3-3,.48)),flush=True)
    jobs=[(b,k) for b in(.05,.15,.25,.35,.40,.42,.4275,.475,.5,.6,.8) for k in(1,)]+[(b,k) for b in(.43,.44,.45,.46,.4641,.466,.468) for k in(1,0)]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 8) as p:
        for x in p.imap(job,jobs): print(x[0],x[1] and round(x[1],6),round(x[2],6),'below' if x[3] else 'above','%.2e'%x[4],'%.2e r=%.3f ang=%.1f'%x[5],flush=True)

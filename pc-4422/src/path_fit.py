# Run inside out/src. Reads ../runs/ed_*.txt
# Boson tower fit at N=8 for centred coefficients (gamma,1,t,0,1-t). usage: path_fit.py cT rho_start
import sys,warnings,numpy as np
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
def get(N,name='lit'):
    R={}
    for l in open(f'../runs/ed_{name}_{N}.txt'):
        t=l.split();_,Q,D,n=map(int,t[:4]);E=[float(x) for x in t[6:t.index('|')]]
        for (q,d) in {(Q,D),(D,Q)}: R[q,d,(5*n+Q*D)%(5*N)]=E
    return R
part=[1,1,2,3,5,7,11,15]
def states(N,q0,vR,vL,Emax,rng=9,lmax=6):
    S=[];c=int(round(q0))
    for q in range(c-rng,c+rng+1):
        for d in range(c-rng,c+rng+1):
            j=q+d-2*q0;u=q-d
            for a in range(lmax):
                for b in range(lmax):
                    e=2*np.pi*(vR*(j*j/20+a)+vL*(u*u/20+b))
                    if e<Emax: S+= [(e,q,d,a,b,(q*d+5*a-5*b)%(5*N))]*(part[a]*part[b])
    return S
def assign(R,N,p,Emax):
    vR,vL,q0,c=p[:4];S=states(N,q0,vR,vL,Emax-c);G={}
    for s in S: G.setdefault((s[1]%5,s[2]%5,s[5]),[]).append(s)
    out=[];miss=0
    for k,L in G.items():
        L.sort();o=R.get(k,[])
        for i,s in enumerate(L):
            if i<len(o): out.append((s,o[i]))
            else: miss+=1
    extra=sum(1 for k,o in R.items() for i,e in enumerate(o) if e<Emax*0.8 and i>=len(G.get(k,[])))
    return out,miss,extra
def model(p,s,N,ncorr):
    vR,vL,q0,c=p[:4];_,q,d,a,b,_=s;j=q+d-2*q0;u=q-d;hR=j*j/20+a;hL=u*u/20+b
    e=2*np.pi*(vR*hR+vL*hL)+c
    if ncorr: e+=(p[4]*j**3/20+p[5]*j*a+p[6]*j*hL)/N
    return e
def run(N,name,q0,Emax=6,ncorr=1,vR=.75,vL=.4):
    R0=get(N,name);E0=min(v[0] for v in R0.values());R={k:[N*(e-E0) for e in v] for k,v in R0.items()}
    p=np.array([vR,vL,q0,0.]+[0.]*3)
    for it in range(25):
        o,miss,ex=assign(R,N,p,Emax)
        n=7 if ncorr and it>5 else 4
        fun=lambda x:[model(np.r_[x,p[n:]],s,N,n==7)-e for s,e in o]
        r=least_squares(fun,p[:n],loss='soft_l1',f_scale=0.3);pn=p.copy();pn[:n]=r.x
        if np.allclose(pn,p,atol=1e-7) and it>7: break
        p=pn
    res=np.array(fun(p[:n]));return p,o,miss,ex,res,E0,R
name=sys.argv[1];out=[]
for s in np.arange(float(sys.argv[2])-.05,float(sys.argv[2])+.051,.025):
    for vL in (.8,.6,.45):
        try: p,o,miss,ex,res,E0,R=run(8,name,s*8,4.0,1,vR=.9,vL=vL)
        except Exception: continue
        if len(o)<20: continue
        out.append((np.sqrt(np.mean(res**2))+.3*(miss+ex),p,len(o),miss,ex,abs(res).max()))
b=min(out,key=lambda x:x[0]);print(name,'%.3f'%b[0],'vR %.3f vL %.3f rho %.4f corr'%(b[1][0],b[1][1],b[1][2]/8),np.round(b[1][4:],2),'n',b[2],'miss',b[3],'extra',b[4],'max %.3f'%b[5],flush=True)

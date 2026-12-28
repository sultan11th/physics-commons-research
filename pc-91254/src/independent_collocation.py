"""High-order collocation for Delta(L), Delta'(L). usage: scan.py nper L1 L2 ..."""
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
from multiprocessing import Pool
gx,gw=leggauss(48); X=(gx+1)/2; PH=np.pi*X**3; PW=2*(gw/2)*np.pi*3*X**2   # phi in (0,pi), doubled
B2=(2*np.sin(PH/2))**2; WB=PW*B2**2/(4*np.pi)
g=lambda s:2/(s+np.sqrt(s*s+4))**2
q=lambda s:2*g(s)/np.sqrt(s*s+4)
def p(s):
    s=abs(s);t=np.sqrt(s*s+4);return 2*g(s)*(2+s/t)/t**2
def kern(s,lam):          # p + sum w b^4/d^4 (e^{lam d}-1), and lam-derivative
    s=np.abs(s).ravel();k=np.empty_like(s);dk=np.empty_like(s)
    for a in range(0,len(s),20000):
        d2=s[a:a+20000,None]**2+B2; d=np.sqrt(d2); f=WB/d2**2; e=np.exp(lam*d)
        k[a:a+20000]=(f*np.expm1(lam*d)).sum(1); dk[a:a+20000]=(f*d*e).sum(1)
    return k+p(s),dk
def panels(L):
    h=min(.5,L/4);e=[0];w=h
    while e[-1]+w<L/2*0.75: e.append(e[-1]+w); w=w if len(e)<3 else 1.6*w
    e=np.array(e+[L/2]); return np.concatenate([e,L-e[-2::-1]])
def setup(L,n):
    e=panels(L);z,w=leggauss(n);P=len(e)-1
    bw=np.array([1/np.prod([z[i]-z[j] for j in range(n) if j!=i]) for i in range(n)])
    x=np.concatenate([(a+b)/2+(b-a)/2*z for a,b in zip(e,e[1:])]);W=np.concatenate([(b-a)/2*w for a,b in zip(e,e[1:])])
    I=[];S=[];C=[];zz,ww=leggauss(14)
    for i,xi in enumerate(x):
        for k in range(P):
            a,b=e[k],e[k+1];h=b-a;dist=max(a-xi,xi-b,0)
            if dist>=1.5*h and dist>1: 
                continue
            c=min(max(xi,a),b);pts={a,b,c};r=max(.3,dist/2)
            while r<h: pts|={t for t in(c-r,c+r) if a<t<b}; r*=2
            pts=sorted(pts);y=np.concatenate([(u+v)/2+(v-u)/2*zz for u,v in zip(pts,pts[1:])]);wy=np.concatenate([(v-u)/2*ww for u,v in zip(pts,pts[1:])])
            t=(y-(a+b)/2)*2/h;D=t[:,None]-z;D[D==0]=1e-300;l=bw/D;l/=l.sum(1)[:,None]
            I.append((i,k,len(S) and S[-1][1] or 0,len(y)));S.append((0,(S[-1][1] if S else 0)+len(y)));C.append((y-xi,wy[:,None]*l))
    s=np.concatenate([c[0] for c in C]);return e,x,W,I,s,[c[1] for c in C]
def build(st,n,fun):
    e,x,W,I,s,C=st;N=len(x);far=fun(np.subtract.outer(x,x));near=fun(s);out=[]
    for F,G in zip(far,near):
        K=F.reshape(N,N)*W
        for (i,k,o,m),c in zip(I,C): K[i,k*n:(k+1)*n]=G[o:o+m]@c
        out.append(K)
    return out
def run(a):
    L,n=a;st=setup(L,n);x,W=st[1],st[2];N=len(x)
    K0=build(st,n,lambda s:(p(s),))[0]
    u=np.linalg.solve(np.eye(N)-K0,q(L-x));E=g(L)+W@(q(x)*u);u0=q(L)+W@(p(x)*u)
    lam=3*np.pi**2*E*E/8;v=np.sin(np.pi*x/L)+.1
    for it in range(12):
        K,dK=build(st,n,lambda s:kern(s,lam))
        ev,vec=np.linalg.eig(K);j=np.argmax(ev.real);rho=ev[j].real;v=vec[:,j].real;v*=np.sign(v.sum())
        el,wl=np.linalg.eig(K.T);y=wl[:,np.argmax(el.real)].real;dr=(y@dK@v)/(y@v)
        # Newton on log rho, good for large lam
        step=-np.log(rho)*rho/dr;lam+=step
        if abs(step)<1e-13*lam:break
    v/=np.sqrt(W@(v*v));V0=W@(kern(x,lam)[0]*v);M=(W*v)@dK@v
    ls=8/3/(2*E);le=np.pi*np.sqrt(2/3/lam)
    dls=ls*u0*u0/E;dle=le*V0*V0/(2*lam*M)
    return L,2*E,lam,le-ls,dle-dls,dls,N
if __name__=="__main__":
    n=int(sys.argv[1]);Ls=[float(t) for t in sys.argv[2:]]
    with Pool(5) as P:
        for r in P.imap(run,[(L,n) for L in Ls]): print("L=%8.3f T=%.10f gam=%.10e D=%+.9f D'=%+.4e ls'=%.6f N=%d"%r,flush=True)

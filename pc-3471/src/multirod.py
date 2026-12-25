# Numerical test of the single-horizon sign theorem on rod lists that are not the L(n,1) lens.
# Usage: python3 -I multirod.py SEED SECONDS
# Rods 0..N, endpoints z_1..z_N (index 0..N-1), horizon index c. Start: static solution. Then a random walk on {F_1 symmetric}.
import numpy as np, sys, time
np.seterr(all='ignore')
C=np.diag([-1.,1.,-1.])
def comp(m,n):             # shortest integer row (r,s) with r*n-s*m=1
    return min(((r,t) for r in range(-9,10) for t in range(-9,10) if r*n-t*m==1),key=lambda y:abs(y[0])+abs(y[1]))
class Rods:
    def __init__(s,vecs,c,N):
        s.vecs,s.c,s.N=vecs,c,N; s.np=(N-1)+2*(N+1)+2
        s.L=[None]*(N+1)
        for a in range(N+1):
            if a==c: continue
            m,n=(0,1) if a==0 else (1,0) if a==N else vecs[a]
            Li=np.array([[1,0,0],[0,*((0,1) if a==N else comp(m,n))],[0,m,n]],float); s.L[a]=(np.linalg.inv(Li),Li)
    def P(s,x,k):              # x (B,np), k (K,) -> list of (B,K,3,3) P_j and inverses
        B,N,c=len(x),s.N,s.c; o=np.zeros(B,x.dtype); e=o+1
        z=np.concatenate([o[:,None],np.cumsum(x[:,:N-1],axis=1)],axis=1); i=N-1
        zero=(o,o); col={}
        col[0,0]=(x[:,i],x[:,i+1]); i+=2; col[N-1,N]=(x[:,i],x[:,i+1]); i+=2
        for a in range(1,N): col[a-1,a]=zero; col[a,a]=(x[:,i],x[:,i+1]); i+=2
        o1,o2=x[:,i],x[:,i+1]
        LH=np.moveaxis(np.array([[-o1,-o2,e],[e,o,o],[o,e,o]]),2,0)[:,None]; LHi=np.moveaxis(np.array([[o,e,o],[o,o,e],[e,o1,o2]]),2,0)[:,None]
        def X(j,a,inv):
            L,Li=(LH,LHi) if a==c else s.L[a]
            M=np.zeros((B,len(k),3,3),np.result_type(x,k)); f=2*(k[None,:]-z[:,j:j+1])
            M[...,0,0]=M[...,1,1]=-1
            g=1/f if inv else 1; M[...,2,2]=1/f if inv else f
            M[...,0,2]=col[j,a][0][:,None]*g; M[...,1,2]=col[j,a][1][:,None]*g
            return L@M@Li
        return [X(j,j,1)@X(j,j+1,0) for j in range(N)],[X(j,j+1,1)@X(j,j,0) for j in range(N)],z
    def F1(s,x,k):
        P,_,_=s.P(x,k); M=P[0]
        for p in P[1:]: M=M@p
        return -C@np.swapaxes(M,-1,-2)
    KS=np.array([-3.1,-1.3,-.4,.37,1.23,2.9,5.7,9.7])
    def res(s,x):
        G=s.F1(x,s.KS+.311*np.pi/3); Y=G-np.swapaxes(G,-1,-2)
        return np.stack([Y[...,0,1],Y[...,0,2],Y[...,1,2]],-1).reshape(len(x),-1)
    def jac(s,x): return s.res(x[None]+1e-30j*np.eye(s.np)).imag.T/1e-30
    def newton(s,x,mask=None,it=40):
        for _ in range(it):
            r=s.res(x[None])[0]
            if not np.isfinite(r).all(): return None
            if np.abs(r).max()<1e-11: return x
            J=s.jac(x)
            if mask is not None: J=J*mask
            dx=-np.linalg.lstsq(J,r,rcond=1e-10)[0]; x=x+dx*min(1,.3/(1e-300+np.abs(dx).max()))
        return None
    def w(s,x,k):              # list over rods of w_a(k), k (K,)
        P,I,z=s.P(x[None],k); o1,o2=x[-2:]; out=[]
        for a in range(s.N+1):
            row=np.array([1,o1,o2]) if a==s.c else s.L[a][1][2]
            l=np.broadcast_to(row,(1,len(k),1,3)).astype(float); r=l
            for j in range(a-1,-1,-1): l=l@I[j]
            for j in range(a,s.N): r=r@P[j]
            out.append(-(l@C@np.swapaxes(r,-1,-2))[0,:,0,0])
        return out
    def check(s,x):
        """(margin of the residue signs, mass coefficient, smallest signed w on all rods)"""
        z=np.concatenate([[0.],np.cumsum(x[:s.N-1])]); e=1e-7; mar=[]; mn=np.inf
        up=s.w(x,z-e); lo=s.w(x,z+e)
        for a in range(s.N+1):
            sg=-1 if a==s.c else 1
            if a>0: mar.append(sg*lo[a][a-1]*e)
            if a<s.N: mar.append(sg*up[a][a]*e)
        G=s.F1(x[None],np.array([1e5,-1e5]))[0,:,0,0]; m=(G[0]-G[1])/2*1e5
        S=z[-1]
        for a in range(s.N+1):
            t=np.linspace(.001,.999,300)
            ks=z[0]-S*t/(1-t)**2 if a==0 else z[-1]+S*t/(1-t)**2 if a==s.N else z[a-1]+(z[a]-z[a-1])*t
            scale=1+np.abs(ks); mn=min(mn,((-1 if a==s.c else 1)*s.w(x,ks)[a]*scale).min())
        return min(mar),m,mn
CASES=[({2:(2,1)},1,3),({2:(1,1),3:(2,1)},1,4),({1:(1,1),3:(2,1)},2,4),({1:(1,2),2:(1,1),4:(3,1)},3,5),({2:(0,1),3:(1,-1)},1,4),({1:(1,2),2:(1,1)},3,4)]
def main(seed,secs):
    rng=np.random.default_rng(seed); t0=time.time(); bad=0
    for ci,(vecs,c,N) in enumerate(CASES):
        R=Rods(vecs,c,N); adm=viol=0; worst=np.inf; tlim=t0+secs*(ci+1)/len(CASES); starts=0
        stat=np.zeros(R.np); stat[:N-1]=1
        for i in range(N-1,R.np-2,2): stat[i+1]=1       # static ansatz: only second components of the columns move
        stat[N-1+4+2*(c-1)+1]=0                         # no twist on the horizon
        while time.time()<tlim:
            x=np.zeros(R.np); x[:N-1]=np.exp(.6*rng.normal(size=N-1)); m=stat.copy(); m[:N-1]=0
            x+=m*rng.normal(size=R.np)*3; x=R.newton(x,m)
            if x is None: continue
            mar,ms,mn=R.check(x)
            if mar<1e-3 or ms<=0: continue
            starts+=1
            for st in range(60):
                if time.time()>tlim: break
                J=R.jac(x); U,S,V=np.linalg.svd(J); nul=V[np.sum(S>1e-8*S[0]):]
                y=x+(rng.normal(size=len(nul))@nul)*rng.choice([.05,.15,.4]); y=R.newton(y)
                if y is None or (y[:N-1]<.02).any() or np.abs(y).max()>50: continue
                mar,ms,mn=R.check(y)
                if mar<1e-4: continue
                if ms<=0: continue
                x=y; adm+=1; worst=min(worst,mn); viol+=mn<=0
        bad+=viol
        print('rods',N+1,'horizon',c+1,'axis vectors',vecs,'static starts',starts,'admissible rotating points',adm,'sign violations',viol,'smallest (1+|k|)*signed w %.3g'%worst,flush=True)
    return bad
if __name__=='__main__': sys.exit(1 if main(int(sys.argv[1]),float(sys.argv[2])) else 0)

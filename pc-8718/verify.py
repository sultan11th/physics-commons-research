"""Checks for: isotropic nonlocal boxes cannot be distilled in the quantum range, for any number of copies.
Run as  python3 -I verify.py  from this folder. Needs numpy and the file certificate.npz.
No search is run here. The certificate lists test functions, every bound is re-evaluated from them."""
import sys,os,time,itertools
import numpy as np
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); S2=np.sqrt(2.0); VMAX=0.7072; VE=0.51; R0=0.08
# ---------------------------------------------------------------- grid and tangent bounds
ZL=6.0
H0=0.01; RATIO=1.35
def nodes(kind):
    """P(-1) on the positive side: 0, a geometric part, then steps of H0 up to 1/2"""
    d=1e-8 if kind=='edge' else 2e-3
    k=int(np.ceil(np.log(0.03/d)/np.log(RATIO)))
    a=[0.0,d]+list(d*(0.03/d)**(np.arange(k+1)/k))
    m=int(round(0.47/H0)); a+=[0.5-H0*i for i in range(m-1,12,-1)]; a+=[0.5-H0*i/2 for i in range(24,12,-1)]; a+=[0.5-H0*i/4 for i in range(24,-1,-1)]
    return np.array(a)
def grid(kind):
    a=nodes(kind); n=len(a)-1                   # index n is m=0
    lo=np.concatenate([a,1-a[:-1][::-1]])       # P(-1), m decreasing from 1 to -1
    hi=np.concatenate([1-a,a[:-1][::-1]])       # P(+1)
    return lo,hi,n
def decode(v,ty,kz,ks,kt):
    """ty 0 forward, 1 reverse. returns sign,p,q,s,t with (p-1)(q-1)>=v^2 after rounding"""
    lz=np.where(ty==0,ZL*(kz-127.5)/127.5,-np.log(v)*(kz-127.5)/128.0)
    z=np.exp(lz); sg=np.where(ty==0,1.0,-1.0); pad=1+4e-15
    e=v*z*pad; f=v/z*pad
    p=1+sg*(e+4e-16*(1+e)); q=1+sg*(f+4e-16*(1+f))
    s=np.where(ks%128==127,1.0,np.exp(-4.5*(127-ks%128)/127.0))*np.where(ks>=128,-1.0,1.0)
    t=np.where(kt==127,1.0,np.exp(-4.5*(127-kt)/127.0))*np.sign(s)*sg
    return sg,p,q,s,t
class Cells:
    def __init__(self,kind):
        lo,hi,n=grid(kind); self.lo,self.hi,self.n=lo,hi,n; N=len(lo); self.N=N; M=N-1
        self.m=hi-lo
        pos=np.arange(M)<n
        d=np.where(pos,lo[1:]-lo[:-1],hi[:-1]-hi[1:])   # half width in m of cell i = [node i+1, node i]
        self.h=d; self.pos=pos; self.cm=(lo[1:]+lo[:-1])/2; self.cp=(hi[1:]+hi[:-1])/2
        I,J=np.meshgrid(np.arange(M),np.arange(M),indexing='ij')
        k=(I<=J)&(I+J<=M-1)&(self.h[I]>0)&(self.h[J]>0); self.I,self.J=I[k],J[k]
    def corners(self,v,ty,kz,ks,kt):
        """upper bounds at the four corners of the bilinear majorant of E on each cell (interval arithmetic)"""
        IA,JA=self.I,self.J; lo,hi=self.lo,self.hi
        sg,p,q,s,t=decode(v,np.minimum(ty,1),kz,ks,kt)
        hc=ty<2; out=np.full((4,len(IA)),9.0); a,b=IA[hc],JA[hc]
        def PR(z,i):      # node probabilities: the one at most 1/2 is exact, the other is 1 minus it, rounded
            w=np.where(z[i]>0.5,1.2e-16,0.0); return I(z[i]-w,z[i]+w)
        def side(i,r,x):
            r,x=I(r),I(x); pm=0.5*(PR(lo,i)+PR(lo,i+1)); pp=0.5*(PR(hi,i)+PR(hi,i+1))
            h=I(np.where(self.pos[i],1.0,0.0))*(I(lo[i+1])-I(lo[i]))+I(np.where(self.pos[i],0.0,1.0))*(I(hi[i])-I(hi[i+1]))
            one=x.l==1.0; mone=x.l==-1.0           # (1-1)^r=0
            f=lambda y,z:I(np.where(z,0.0,y.l),np.where(z,0.0,y.h))
            u=f(ipow(I(np.where(mone,1.0,1.0))+I(np.where(mone,0.0,x.l)),r),mone); w=f(ipow(I(np.ones_like(x.l))-I(np.where(one,0.0,x.l)),r),one)
            X=pp*u+pm*w; A=ipow(X,1/r); sl=A*(u-w)*h*0.5/(r*X); return A+sl,A-sl
        A,B=side(a,p[hc],s[hc]),side(b,q[hc],t[hc]); st=I(s[hc])*I(t[hc])
        M=lambda i:PR(hi,i)-PR(lo,i)
        bad=(ty[hc]==1)&((A[0].l<0)|(A[1].l<0)|(B[0].l<0)|(B[1].l<0)|(p[hc]<=0)|(q[hc]<=0))
        for k,(x,y) in enumerate(((0,0),(0,1),(1,0),(1,1))):
            c=((A[x]*B[y]-1.0-M(a+x)*I(s[hc])-M(b+y)*I(t[hc]))/st).h
            out[k,hc]=np.where(bad|~np.isfinite(c),9.0,c)
            i,j=IA+x,JA+y; D=np.where(hi[i]>=lo[i],2*(lo[j]-lo[i]),2*(hi[i]-hi[j])); D=np.abs(D)*4e-16*np.array([-1,1])[:,None]+D
            out[k]=np.where(ty==2,1-D[0]+8e-16,np.where(ty==3,1+D[1]+8e-16,out[k]))
        return out
    def assemble(self,c):
        N=self.N; U=np.full((N,N),-9.0); I,J=self.I,self.J
        for k,(a,b) in enumerate(((0,0),(0,1),(1,0),(1,1))): np.maximum.at(U,(I+a,J+b),c[k])
        U=np.maximum(U,U.T); U=np.maximum(U,U[::-1,::-1]); return U
def classes(N,n,mode,m,r0=0.08):
    """cell classes 0 end+,1 outer+,2 inner+,3 inner-,4 outer-,5 end-; node class = set of adjacent cell classes"""
    cc=[]
    for i in range(N-1):
        mid=(m[i]+m[i+1])/2
        if m[i]==m[i+1] or i in(1,N-3): c=None
        elif i==0: c=0
        elif i==N-2: c=5
        elif abs(mid)<r0: c=2 if mid>0 else 3
        else: c=1 if mid>0 else 4
        cc.append(c)
    nc=[]
    for i in range(N): nc.append(tuple(sorted({cc[k] for k in(i-1,i) if 0<=k<N-1 and cc[k] is not None})))
    return nc
def excluded_box(c,mode):
    """c=(m0,m1,n0,n1) cell classes. inner box, or a box covered by the edge lemma"""
    if all(x in(2,3) for x in c): return True
    if mode!='edge': return False
    sg=[1 if x<3 else -1 for x in c]
    for xs in(0,1):
        for ys in(0,1):
            H=lambda x,y:-1 if x&y else 1
            sm,sn=sg[xs],sg[2+ys]
            if H(xs,ys)*sm*sn==1 and H(xs,1-ys)*sm*sg[2+1-ys]==1 and H(1-xs,ys)*sg[1-xs]*sn==1 and (c[xs] in(0,5) or c[2+ys] in(0,5)): return True
    return False
def allowed_table(ncl,mode):
    """for node classes A,B,C,D: is some adjacent box not excluded"""
    L=sorted(set(ncl)); tab={}
    ex={c:excluded_box(c,mode) for c in itertools.product(range(6),repeat=4)}
    for q in itertools.product(range(len(L)),repeat=4):
        tab[q]=any(not ex[c] for c in itertools.product(*[L[i] for i in q]))
    return L,tab
class Cycle:
    def __init__(self,cells,mode):
        ncl=classes(cells.N,cells.n,mode,cells.m); self.L,self.tab=allowed_table(ncl,mode)
        self.idx=[np.array([i for i in range(cells.N) if ncl[i]==l]) for l in self.L]
    def run(self,U,where=False):
        R=U[:,::-1]                       # U(m1,-n1)
        K=len(self.L); best=-9; bw=None
        M0=[(U[ix][:,:,None]+U[ix][:,None,:]).max(0) for ix in self.idx]
        M1=[(U[ix][:,:,None]+R[ix][:,None,:]).max(0) for ix in self.idx]
        for c in range(K):
            for d in range(K):
                s=np.ix_(self.idx[c],self.idx[d])
                a0=[M[s] for M in M0]; a1=[M[s] for M in M1]
                for a in range(K):
                    bs=[b for b in range(K) if self.tab[(a,b,c,d)]]
                    if not bs: continue
                    for b in bs:
                        x=(a0[a]+a1[b]).max()
                        if x>best: best=x; bw=(a,b,c,d)
        if not where: return best
        a,b,c,d=bw; s=np.ix_(self.idx[c],self.idx[d]); W=M0[a][s]+M1[b][s]; k=np.unravel_index(W.argmax(),W.shape)
        j,l=self.idx[c][k[0]],self.idx[d][k[1]]
        i=self.idx[a][(U[self.idx[a],j]+U[self.idx[a],l]).argmax()]; i2=self.idx[b][(U[self.idx[b],j]+R[self.idx[b],l]).argmax()]
        return best,(i,i2,j,l)
# ---------------------------------------------------------------- intervals
class I:
    """vectorised interval, every operation widened by a few units in the last place"""
    __slots__=('l','h')
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
def W(l,h):
    e=8.9e-16; return I(l-e*np.abs(l)-1e-300,h+e*np.abs(h)+1e-300)
def J(x): return x if isinstance(x,I) else I(x)
def _add(a,b): a,b=J(a),J(b); return W(a.l+b.l,a.h+b.h)
def _sub(a,b): a,b=J(a),J(b); return W(a.l-b.h,a.h-b.l)
def _mul(a,b):
    a,b=J(a),J(b); x,y,z,w=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
    return W(np.minimum(np.minimum(x,y),np.minimum(z,w)),np.maximum(np.maximum(x,y),np.maximum(z,w)))
def _div(a,b):
    b=J(b); assert np.all((b.l>0)|(b.h<0)); return _mul(a,W(1/b.h,1/b.l))
I.__add__=I.__radd__=_add; I.__sub__=_sub; I.__rsub__=lambda a,b:_sub(b,a); I.__mul__=I.__rmul__=_mul; I.__truediv__=_div; I.__rtruediv__=lambda a,b:_div(b,a)
I.__neg__=lambda a:I(-a.h,-a.l); I.__array_ufunc__=None
def iexp(a): a=J(a); x,y=np.exp(a.l),np.exp(a.h); return I(x*(1-2e-15),y*(1+2e-15))
def ilog(a): a=J(a); assert np.all(a.l>0); x,y=np.log(a.l),np.log(a.h); return I(x-2e-15*(1+abs(x)),y+2e-15*(1+abs(y)))
def ipow(a,b): return iexp(J(b)*ilog(a))
def isqrt(a): a=J(a); assert np.all(a.l>=0); return I(np.sqrt(a.l)*(1-1e-15),np.sqrt(a.h)*(1+1e-15))
# ---------------------------------------------------------------- series at the isotropic point
def powser(X,e):
    """coefficients of X(r)^e, X list of 9 intervals, X[0]>0"""
    X0=X[0]; A=[ipow(X0,e)]; inv=1/J(X0)
    for k in range(1,len(X)):
        s=0*J(X[1])
        for j in range(1,k+1): s=s+(e*j-(k-j))*X[j]*A[k-j]
        A.append(s*inv/float(k))
    return A
def norm_series(p,s,mu,xi,K=8):
    """Taylor coefficients in r at the point r=xi of ||1+r s a||_p with mean r mu"""
    X=[]; cp=[];cm=[]; b=I(np.ones_like(J(s).l))
    up=1+J(xi)*s; um=1-J(xi)*s; lu,lm=ilog(up),ilog(um); sk=I(np.ones_like(J(s).l))
    for k in range(K+1):
        cp.append(b*sk*iexp((p-k)*lu)); cm.append(b*sk*iexp((p-k)*lm)*(1.0 if k%2==0 else -1.0))
        b=b*(p-k)/float(k+1); sk=sk*s
    for k in range(K+1):
        x=(1+J(xi)*mu)*cp[k]+(1-J(xi)*mu)*cm[k]
        if k: x=x+mu*(cp[k-1]-cm[k-1])
        X.append(0.5*x)
    return powser(X,1/J(p))
def series0(p,s,mu,K=6):
    """same at r=0, even coefficients only are nonzero"""
    X=[I(np.ones_like(J(s).l))]; b=X[0]; sk=X[0]; B=[b]; S=[sk]
    for k in range(K): b=b*(p-k)/float(k+1); sk=sk*s; B.append(b); S.append(sk)
    Z=I(np.zeros_like(J(s).l))
    for k in range(1,K+1): X.append(B[k]*S[k]+mu*B[k-1]*S[k-1] if k%2==0 else Z)
    return powser(X,1/J(p))
def n4_closed(v,mu,nu,sg,z,sig):
    """coefficient of r^2 in E-bound - v, (z,sig) floats, v,mu,nu intervals"""
    w=isqrt(I(z)); iw=1/w
    lin=mu*(sg*v*w-iw)+nu*(v*iw-I(sg)*w)
    return mu*nu-0.5*v*(mu*mu+nu*nu)+v*(1-v*v)*(I(z)+1/I(z))*(I(sig)*I(sig))/12.0-v*I(sig)*lin/3.0
def n6(v,mu,nu,sg,z,sig):
    w=isqrt(I(z)); s=I(sig)/w; t=I(sig*sg)*w; p=1+I(sg*z)*v; q=1+I(sg)*v/I(z)
    A=series0(p,s,mu); B=series0(q,t,nu)
    return (A[6]+B[6]+A[4]*B[2]+A[2]*B[4])/(I(sig*sg)*I(sig)), (A[4]+B[4]+A[2]*B[2])/(I(sig*sg)*I(sig))
def r8(v,mu,nu,sg,z,sig,R,M=24):
    """enclosure of the order-8 Taylor coefficient over xi in [0,R], hull of M pieces"""
    w=isqrt(I(z)); s=I(sig)/w; t=I(sig*sg)*w; p=1+I(sg*z)*v; q=1+I(sg)*v/I(z); hi=np.full(len(sig),-np.inf)
    for i in range(M):
        xi=I(np.full_like(sig,R*i/M*(1-1e-15)),np.full_like(sig,R*(i+1)/M*(1+1e-15))); a=norm_series(p,s,mu,xi); b=norm_series(q,t,nu,xi)
        x=0*a[0]
        for k in range(9): x=x+a[k]*b[8-k]
        hi=np.maximum(hi,(x/(I(sig*sg)*I(sig))).h)
    return hi

# ---------------------------------------------------------------- near region
RN=R0*S2*(1+1e-9)
def trig(lo,hi):
    """enclosures of cos and sin on [lo,hi] inside [-pi/4-0.01,pi/4+0.01]"""
    c0,c1=np.cos(lo),np.cos(hi); top=np.where((lo<=0)&(hi>=0),1.0,np.maximum(c0,c1))
    return I(np.minimum(c0,c1)-1e-15,top+1e-15),I(np.sin(lo)-1e-15,np.sin(hi)+1e-15)
def near_block(b):
    """b: v0,v1,kappa, arrays ty,z,sig on equal phi blocks. returns the largest upper bound (must be <0)"""
    v0,v1,kap,ty,z,sig=b; n=len(ty); sg=np.where(ty==0,1.0,-1.0)
    if np.any(z<=0) or np.any(sig==0) or np.any((ty==1)&((z*v1>=1)|(v1/z>=1))): return 9.0
    if np.any(RN*abs(sig)*np.maximum(np.sqrt(z),1/np.sqrt(z))>=0.9): return 9.0
    ed=np.linspace(-np.pi/4-1e-9,np.pi/4+1e-9,n+1)
    V=I(np.full(n,v0),np.full(n,v1)); mu,nu=trig(ed[:-1],ed[1:])
    a6=n6(V,mu,nu,sg,z,sig)[0].h; a8=r8(V,mu,nu,sg,z,sig,RN)
    rho=RN*RN*(1+1e-9); add=np.maximum(0,rho*np.maximum(a6,0)+rho*rho*np.maximum(a8,0))
    # sharper: maximum over rho in [0,rho] of a6*x+a8*x^2 is at most max(0,(a6+a8*rho))*rho for a8>=0
    add=np.where(a8>=0,np.maximum(0,a6+a8*rho)*rho,add)*(1+1e-12)
    mp=20; mv=max(1,int(np.ceil((v1-v0)/2e-4))); worst=-9.0
    P=np.linspace(ed[:-1],ed[1:],mp+1); mu,nu=trig(P[:-1].ravel(),P[1:].ravel()); r=lambda x:np.tile(x,mp)
    ve=np.linspace(v0,v1,mv+1)
    for i in range(mv):
        V=I(np.full(n*mp,ve[i]),np.full(n*mp,ve[i+1])); f=n4_closed(V,mu,nu,r(sg),r(z),r(sig))-kap*(mu*nu-W(1/(2*S2),1/(2*S2)))
        worst=max(worst,(f.h+r(add)).max())
    return worst
# ---------------------------------------------------------------- edge lemma
WE=4.29; UT=9.0
def edge_check(v0,v1,h=0.01,W0=WE):
    """smallest lower bound of z(u,w)=u^2+w^2-2vuw-(al^2+be^2+2v al be), and of u/v-be, w/v-al"""
    L=np.sqrt(np.log(2.0))*(1+1e-15); k=int(np.ceil((UT-W0)/h)); w=np.linspace(W0,UT,k+1); u=np.arange(0.0,UT+h,h)
    U0,W1=np.meshgrid(u[:-1],w[:-1]); U1,W2=np.meshgrid(u[1:],w[1:])
    keep=(U0<=W2)&(W1<2*v1*U1+L+1e-12); u=I(U0[keep],U1[keep]); w=I(W1[keep],W2[keep]); V=I(np.full(u.l.shape,v0),np.full(u.l.shape,v1))
    g=1/(1-V*V)
    def ext(x,y):                       # beta from (u,w): v*u + sqrt(-ln(1-exp(-g (w-vu)^2))/g)
        d=y-V*x; assert np.all(d.l>0); e=iexp(-(g*(d*d))); assert np.all(e.h<1); return V*x+isqrt(I(0*e.l,(-ilog(1-e)/g).h))
    be=ext(u,w); al=ext(w,u)
    # monotone form: use upper ends of alpha, beta
    be=I(0*be.h,be.h); al=I(0*al.h,al.h)
    q=(w-V*u)*(w-V*u)+(1-V*V)*(u*u)
    z=q-(al*al+be*be+2*V*al*be)
    return z.l.min(),(u/V-be).l.min(),(w/V-al).l.min(),len(u.l)
# ---------------------------------------------------------------- middle region
_C={}
def middle_part(a):
    kind,cuts,Wt=a
    if kind not in _C: C=Cells(kind); _C[kind]=(C,Cycle(C,kind))
    C,cy=_C[kind]; worst=9.0; Wt=[x.astype(np.int64) for x in Wt]
    for v1,v2 in zip(cuts[:-1],cuts[1:]):
        U=C.assemble(C.corners(v2,*Wt)); worst=min(worst,4*v1-cy.run(U))
    return worst
# ---------------------------------------------------------------- random adaptive wirings
def random_side(n,rng):
    """one party, fixed input: list of transcripts, each a dict box -> (input, output). Order and inputs adapt to outputs"""
    out=[]
    def go(left,d):
        if not left: out.append(d); return
        b=left[rng.integers(len(left))]; x=int(rng.integers(2))
        for a in(0,1): go([c for c in left if c!=b],{**d,b:(x,a)})
    go(list(range(n)),{}); return out
def joint(U,Vv,v,n):
    P=np.ones((len(U),len(Vv)))
    for i,u in enumerate(U):
        for j,w in enumerate(Vv):
            for b in range(n): P[i,j]*=(1+v*(-1)**(u[b][1]^w[b][1]^(u[b][0]&w[b][0])))/4
    return P
def wiring_test(rng,trials):
    """returns worst relative violation of the two inequalities over random wirings and random functions, and output laws"""
    worst=-9.0; laws=[]; norm=0.0
    for _ in range(trials):
        n=int(rng.integers(1,5)); v=rng.uniform(.5,.7071); A=random_side(n,rng); B=random_side(n,rng); P=joint(A,B,v,n)
        norm=max(norm,abs(P.sum()-1)); pa,pb=P.sum(1),P.sum(0)
        for _ in range(6):
            f=np.exp(rng.normal(size=len(pa))*rng.uniform(0,3)); g=np.exp(rng.normal(size=len(pb))*rng.uniform(0,3))
            nm=lambda h,w,r:(w@h**r)**(1/r)
            e=v*np.exp(rng.uniform(-2,2)); w=nm(f,pa,1+e)*nm(g,pb,1+v*v/e); worst=max(worst,(f@P@g)/w-1)
            e=v**(1+rng.uniform(-.95,.95)); w=nm(f,pa,1-e)*nm(g,pb,1-v*v/e); worst=max(worst,1-(f@P@g)/w)
        a=rng.choice([1,-1],len(pa)); b=rng.choice([1,-1],len(pb)); laws.append((v,a@pa,b@pb,a@P@b))
    return worst,norm,laws
def interp(C,U,m,n):
    i=min(max(int(np.searchsorted(-C.m,-m,side='right'))-1,0),C.N-2); j=min(max(int(np.searchsorted(-C.m,-n,side='right'))-1,0),C.N-2)
    a=(C.m[i]-m)/(C.m[i]-C.m[i+1]); b=(C.m[j]-n)/(C.m[j]-C.m[j+1])
    return (1-a)*(1-b)*U[i,j]+(1-a)*b*U[i,j+1]+a*(1-b)*U[i+1,j]+a*b*U[i+1,j+1]
def contiguous(L,lo,hi): return L[0][0]<=lo and L[-1][1]>=hi and all(x[1]==y[0] and x[0]<x[1] for x,y in zip(L[:-1],L[1:]))
def main():
    procs=int(sys.argv[1]) if len(sys.argv)>1 else 1; t0=time.time(); ok={}
    Z=dict(np.load(os.path.join(HERE,'certificate.npz'))); pool=Pool(procs) if procs>1 else None; pm=pool.map if pool else lambda f,x:list(map(f,x))
    def say(k,good,msg): ok[k]=bool(good); print('CLAIM %d: %s %s'%(k,'PASS' if good else 'FAIL',msg),flush=True)
    rng=np.random.default_rng(8718)
    w,nrm,laws=wiring_test(rng,1500)
    say(1,w<1e-11 and nrm<1e-12,'both hypercontractive inequalities survive 1500 random adaptive wirings of 1 to 4 boxes with unequal local orders (worst relative violation %.1e). The proof is in proof.md'%w)
    ev=[(.5+.002*i,.5+.002*(i+1)) for i in range(5)]; ev[-1]=(ev[-1][0],VE); ev=[(a,b) for a,b in zip([.5]+[x[1] for x in ev[:-1]],[x[1] for x in ev])]
    E=[edge_check(*x) for x in ev]; d0=nodes('edge')[1]
    say(2,min(min(e[:3]) for e in E)>0 and contiguous(ev,.5,VE) and np.exp(-WE**2)>d0*(1+1e-9),'edge lemma on v in [0.5,0.51], events of probability at most %.0e: smallest margin %.3f over %d cells'%(d0,min(e[0] for e in E),sum(e[3] for e in E)))
    nb=[(a,b,k,w[0],w[1],w[2]) for (a,b,k),w in zip(Z['nv'],Z['nw'])]; r=pm(near_block,nb)
    say(3,max(r)<0 and min(x[2] for x in nb)>0 and contiguous([x[:2] for x in nb],.5,1/S2+1e-9),'near the isotropic point (all biases at most %.2f): %d blocks of v, largest upper bound of (E-bound - target)/r^2 is %.4f'%(R0,len(nb),max(r)))
    K=len(Z['edge']); jobs=[('edge' if Z['edge'][i] else 'bulk',Z['c%d'%i],Z['w%d'%i]) for i in range(K)]; mid=pm(middle_part,jobs)
    cells=[(a,b) for j in jobs for a,b in zip(j[1][:-1],j[1][1:])]
    grids=all((j[0]!='edge') or j[1][-1]<=VE for j in jobs)
    say(4,min(mid)>1e-12 and contiguous(cells,.5,1/S2+1e-9) and grids,'middle region: %d cells of v, S <= 4v with smallest slack %.2e'%(len(cells),min(mid)))
    # soundness of the majorant: real wirings and high precision values stay below it
    bad=0; gap=[9.0,9.0]; tight=0; cache={}
    for v,m,n,e in laws:
        k=next(i for i,(a,b) in enumerate(cells) if a<=v<=b); 
        if k not in cache:
            q=0
            for j in jobs:
                if k<q+len(j[1])-1: break
                q+=len(j[1])-1
            C=Cells(j[0]); cache[k]=(C,C.assemble(C.corners(cells[k][1],*[x.astype(np.int64) for x in j[2]])))
        C,U=cache[k]; const=int(max(abs(m),abs(n))>1-1e-12)       # one output is constant: then E=mn attains 1-|m-n| or 1-|m+n|
        for sn in(1,-1): g=interp(C,U,m,sn*n)-sn*e; bad+=g<-1e-12; gap[const]=min(gap[const],g); tight+=const*int(g<1e-12)
    say(5,all(ok.values()) and bad==0,'S <= 4v on [1/2,1/sqrt2] for every number of boxes: the three regions cover all biases and all v. Majorant above all %d sampled wirings (tolerance 1e-12). Smallest gap %.1e when neither output is constant. With a constant output the positivity bound is attained, so the gap is 0 up to rounding (smallest %.1e, %d such cases)'%(len(laws),gap[0],gap[1],tight))
    # negative controls
    c1=edge_check(.5,.502,W0=3.2)[0]<0
    j=jobs[1]; T=j[2].astype(np.int64).copy(); T[0]=np.where(T[0]==1,2,T[0]); c2=middle_part((j[0],j[1][:2],T))<0
    b=list(nb[0]); b[2]=0.0; c3=near_block(tuple(b))>0
    T=jobs[1][2]; c4=middle_part(('edge',np.array([.49,.5025]),T))<0
    print('CONTROL edge lemma with a region that is too large fails:',c1); print('CONTROL middle region without the reverse tests fails:',c2)
    print('CONTROL near region with a wrong coefficient fails:',c3); print('CONTROL one v cell that is too wide fails:',c4)
    good=all(ok.values()) and c1 and c2 and c3 and c4 and len(ok)==5
    print('ALL PASS' if good else 'NOT ALL PASS','time %.0f s, numpy %s'%(time.time()-t0,np.__version__)); sys.exit(0 if good else 1)
if __name__=='__main__': main()

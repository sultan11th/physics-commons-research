# Checker for the continuum limit of H = sum_i [P_3 + P_4 + (3+sqrt5) P_2] on the Tambara-Yamagami Z_5 chain.
# Run: python3 -I verify.py   (numpy and scipy). Everything small is recomputed here. Energies of large rings are read from runs/, six states in states/ are contracted here.
import sys,os,itertools,time
from fractions import Fraction as Fr
from collections import defaultdict
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.optimize import least_squares
HERE=os.path.dirname(os.path.abspath(__file__));RUNS=os.path.join(HERE,'runs')
G=3+5**.5;w=np.exp(2j*np.pi/5);P2=2*np.pi;T0=time.time()
LIT=(0.,0.,G,1.,1.);FM=(-G,-1.,0.,0.,-1.)
RESULT={}
def say(*a): print(*a,flush=True)
def claim(n,ok,text): RESULT[n]=RESULT.get(n,True) and bool(ok);say('  [%s] claim %d: %s'%('ok' if ok else 'FAILED',n,text))
def coef(f): return np.array([sum(f[j]*w**(-j*m) for j in range(5))/5 for m in range(5)])

# ---------- exact diagonalisation, written independently of src/ed.cpp ----------
def dense(f,N,D):                          # full matrix in the p basis
    c=coef(f);S=5**N;pw=5**np.arange(N);dig=(np.arange(S)[:,None]//pw)%5
    H=np.zeros((S,S),complex);H[np.arange(S),np.arange(S)]=np.array(f)[dig].sum(1)+N*c[0]
    for i in range(N):
        for m in range(1,5):
            t=dig.copy();k=(i+1)%N;t[:,i]=(t[:,i]+m)%5;t[:,k]=(t[:,k]-m)%5
            H[t@pw,np.arange(S)]+=c[m]*(w**(D*m) if i==N-1 else 1)
    return H,dig
class Ring:
    def __init__(s,f,N,Q):
        s.f,s.N,s.Q,s.c=np.array(f),N,Q,coef(f);pw=5**np.arange(N)
        a=np.arange(5**(N-1));d=(a[:,None]//pw[:N-1])%5;d=np.c_[d,(Q-d.sum(1))%5];x=d@pw
        best=x.copy();j=np.zeros(len(x),int);S=np.zeros(len(x),int);cur=d.copy();acc=np.zeros(len(x),int);per=np.full(len(x),N)
        for r in range(1,N):               # cur = T^{-r} x : digits shifted down by r. x = T^r cur
            acc=acc+cur[:,0];cur=np.roll(cur,-1,axis=1);y=cur@pw
            per=np.where((y==x)&(per==N),r,per)
            u=y<best;best=np.where(u,y,best);j=np.where(u,r,j);S=np.where(u,acc,S)
        o=np.argsort(x);s.x=x[o];s.best=best[o];s.j=j[o];s.S=S[o]%5
        rep=best==x;s.reps=np.sort(x[rep]);oo=np.argsort(x[rep]);s.dr=d[rep][oo];s.per=per[rep][oo]
        s.hop=[]
        for i in range(N):
            k=(i+1)%N
            for m in range(1,5):
                t=s.dr.copy();t[:,i]=(t[:,i]+m)%5;t[:,k]=(t[:,k]-m)%5;z=np.searchsorted(s.x,t@pw)
                s.hop.append((i,m,np.searchsorted(s.reps,s.best[z]),s.j[z],s.S[z]))
    def block(s,D,n,nev):                  # momentum P = 2 pi (n + QD/5)/N, T_D = w^{-D p_0} T, T_D|r,n> = e^{-iP}|r,n>
        N=s.N;kap=P2*(n+s.Q*D/5)/N;M=len(s.reps);cs=np.cumsum(s.dr[:,::-1],axis=1)
        nu=np.full(M,1/np.sqrt(N))
        for i in np.where(s.per<N)[0]:
            p=s.per[i];nu[i]=1/np.sqrt(p) if abs(np.exp(1j*(kap*p-P2*D*cs[i,p-1]/5))-1)<1e-9 else 0
        rows=[];cols=[];vals=[];ar=np.arange(M)
        for i,m,r,j,S in s.hop:            # |target> = w^{D S} T_D^j |rep>, projection of T_D^j gives e^{-i kap j}
            ph=s.c[m]*(w**(D*m) if i==N-1 else 1)*w**(D*S%5)*np.exp(-1j*kap*j)
            with np.errstate(divide='ignore',invalid='ignore'): v=np.where(nu>0,ph*nu[r]/nu,0)
            rows.append(r);cols.append(ar);vals.append(v)
        H=csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(M,M))
        g=nu>0;H=H[g][:,g]+csr_matrix((s.f[s.dr[g]].sum(1)+N*s.c[0].real,(np.arange(g.sum()),)*2),shape=(g.sum(),)*2)
        if g.sum()<700: return np.linalg.eigvalsh(H.toarray())[:nev]
        return np.sort(eigsh(H,k=nev,which='SA',tol=1e-9,ncv=60,v0=np.ones(H.shape[0])+.1*np.cos(np.arange(H.shape[0])),return_eigenvectors=False))
def spectrum(f,N,nev=8,upper=True):        # {(Q,D,5P N/2pi mod 5N): levels}; upper: only Q<=D and copy by duality
    R={}
    for Q in range(5):
        r=Ring(f,N,Q)
        for D in range(Q if upper else 0,5):
            for n in range(N):
                e=list(r.block(D,n,nev));R[Q,D,(5*n+Q*D)%(5*N)]=e
                if upper: R[D,Q,(5*n+Q*D)%(5*N)]=e
    return R
def table(name,N):
    R={};cnt=defaultdict(int)
    for l in open(os.path.join(RUNS,'ed_%s_%d.txt'%(name,N))):
        t=l.split();Q,D,n=map(int,t[1:4]);e=[float(x) for x in t[6:t.index('|')]]
        for k in {(Q,D),(D,Q)}: R[k[0],k[1],(5*n+Q*D)%(5*N)]=e
    assert len(R)==25*N,(name,N,len(R))
    return R

# ---------- boson and parafermion level lists ----------
PART=[1,1,2,3,5,7,11,15]
def level(p,N,q,d,a=0,b=0):                # energy of the boson state (q,d) with oscillator levels a (right), b (left)
    e,vR,vL,c,rho,g,K,a1,a2,a3,a4,a5,a6,g1=p
    j=q+d-2*rho*N;hL=(q-d)**2/20+b
    x=P2/N*(vR*(j*j/20+a)+vL*hL-c*(vR+vL)/24)+P2/N**2*(g*(j**3/20+3*j*a)+K*j*(hL-1/24)+g1*j)
    return e*N+x+P2/N**3*(a1*j**4/100+a2*j*j/10*hL+a3*hL*hL+a4*j*j/10+a5*hL+a6)
def boson_blocks(p,N,W,rng=9):
    c0=int(round(p[4]*N));B=defaultdict(list)
    for q in range(c0-rng,c0+rng+1):
        for d in range(c0-rng,c0+rng+1):
            j=q+d-2*p[4]*N
            for a in range(7):
                for b in range(7):
                    if P2*(p[1]*(j*j/20+a)+p[2]*((q-d)**2/20+b))<W+8:
                        B[q%5,d%5,(q*d+5*a-5*b)%(5*N)]+=[N*level(p,N,q,d,a,b)]*(PART[a]*PART[b])
    return B
def compare(R,B,N,W,ref,scale=1.):         # one to one comparison of sorted lists block by block below W
    n=0;dev=[]
    for k in set(R)|set(B):
        o=[(N*e-ref)*scale for e in sorted(R.get(k,[]))];m=sorted(B.get(k,[]))
        for i in range(max(len(o),len(m))):
            x=o[i] if i<len(o) else np.inf;y=m[i] if i<len(m) else np.inf
            if min(x,y)>=W: break
            n+=1;dev.append(min(abs(x-y),99.))
    dev=np.array(dev);return n,np.sqrt(np.mean(dev**2)),dev.max()
def best_label(p,N,Q,D):                   # labels within 5 of the offset, the cubic and quartic corrections are only meaningful there
    c0=int(round(p[4]*N));return min((level(p,N,q,d),q,d) for q in range(c0-5,c0+6) for d in range(c0-5,c0+6) if (q-Q)%5==0 and (d-D)%5==0)
AI=[[Fr(min(i,j)*(5-max(i,j)),5) for j in range(1,5)] for i in range(1,5)]
def chi(l,s,hmax=3):                       # Z_5 parafermion field (l, m=l-2s): {weight: multiplicity}, Lepowsky-Primc sum
    out=defaultdict(int);h0=Fr(l*(5-l),70)
    for n in itertools.product(range(4),repeat=4):
        if (sum((j+1)*n[j] for j in range(4))-s)%5: continue
        e=h0+sum(n[i]*AI[i][j]*n[j] for i in range(4) for j in range(4))-(sum(AI[l-1][j]*n[j] for j in range(4)) if l else 0)
        if e>hmax: continue
        ser={0:1}
        for nj in n:
            for r in range(1,nj+1):
                new=defaultdict(int)
                for a,m in ser.items():
                    for b in range(a,hmax+1,r): new[b]+=m
                ser=new
        for a,m in ser.items():
            if e+a<=hmax: out[e+a]+=m
    return out
def pf_blocks(N,xmax=2):                   # {(Q,D,5P): dimensions}
    B=defaultdict(list)
    for a in range(5):
        for b in range(5):
            for l in (0,2,4):
                for h,m in chi(l,(l-2*a)//2).items():
                    for hb,mb in chi(l,(l-2*b)//2).items():
                        if h+hb<=xmax: B[(a+b)%5,(b-a)%5,int(5*(h-hb))%(5*N)]+=[float(h+hb)]*(m*mb)
    return B

# ---------- matrix product state certificate ----------
def load_state(path):                      # block tensors B[i,l,p] (bond charge l -> l+p) of a ring packed by src/pack_state.py
    z=np.load(path);N,Q,D=map(int,z['info']);n=N//2;T=(z['T'][...,0]+1j*z['T'][...,1])*float(z['step']);W=z['w'].astype(float);X=T.shape[-1]
    B=np.zeros((N,5,5,X,X),complex)
    for i in range(n):
        for l in range(5):
            for p in range(5):
                x=W[i,(l+p)%5];a=T[i,l,p]*np.divide(1.,x,out=np.zeros(X),where=x>0)   # stored tensors are weighted with Schmidt values
                B[i,l,p]=a@z['C'][(l+p)%5] if i==n-1 else a
                B[N-1-i,(Q-l-p)%5,p]=a.conj().T    # right half: conjugate mirror image
    return B,N,Q,D
def mps_check(path,f):                     # energy, charge and lattice momentum of a stored ring state, by plain contraction
    B,N,Q,D=load_state(path);c=coef(f);X=B.shape[-1]
    def ap(E,g,i,m,di=None):               # environment blocks E[ket charge], bra charge = ket charge + g, site operator p -> p+m
        out=np.zeros_like(E)
        for k in range(5):
            for p in range(5): out[(k+p)%5]+=B[i,(k+g)%5,(p+m)%5].conj().T@(E[k]@B[i,k,p])*(1 if di is None else di[p])
        return out
    st=np.zeros((5,X,X),complex);st[0,0,0]=1;V={'s':st};dg=np.array(f)*1.
    for i in range(N):
        New={'s':ap(V['s'],0,i,0)};d=ap(V['s'],0,i,0,dg+c[0].real)
        if 'd' in V: d=d+ap(V['d'],0,i,0)
        for m in range(1,5):
            if i>0: d=d+ap(V['n',m],m,i,-m)
            if i<N-1: New['n',m]=c[m]*ap(V['s'],0,i,m)
            if i==0: New['w',m]=ap(V['s'],0,i,-m)
            elif i<N-1: New['w',m]=ap(V['w',m],-m,i,0)
            else: d=d+c[m]*w**(D*m)*ap(V['w',m],-m,i,m)
        New['d']=d;V=New
    nrm=V['s'][Q][0,0].real;energy=V['d'][Q][0,0].real/nrm;t=0
    for s in range(5):                     # <T_D>: the bra carries the digit of the ket one site earlier
        E=np.zeros((5,X,X),complex);E[0,:,0]=B[0,0,s][0].conj()*w**(-D*s)   # indexed by the ket charge, bra charge = ket charge + s
        for i in range(1,N):
            F=np.zeros_like(E)
            for k in range(5):
                for p in range(5): F[(k+p)%5]+=B[i,(k+s)%5,p].conj().T@(E[k]@B[i-1,k,p])
            E=F
        k=(Q-s)%5;t+=E[k][0]@B[N-1,k,s][:,0]
    t/=nrm;return N,Q,D,energy,abs(t),(-np.angle(t)*N/P2)%N

# ---------- claims ----------
# parameters e,vR,vL,c,rho,g,K,a1..a6,g1 fitted to the rings N=6..10 only (src/fit_small.py). They are frozen here and used as predictions.
FROZEN=[0.4462085,0.9975341,0.4616051,1.004514,0.1980387,-0.1488392,0.6680129,-1.325276,0.3061945,1.048762,0.7167164,0.2467921,-0.05102709,0.01906635]
W0=5.0                                     # window for N(E-Emin) in the tower count
FIG={10:(1.2805,-.612),20:(1.5631,-1.341),30:(1.7130,-1.762),40:(1.8222,-2.065)}   # read off Fig. 21 of arXiv:2605.28946, S and log(gap) at L

def claim1():
    say('\nClaim 1: clock form and duality (proof for all N in proof.md, tested here for N=3,4)')
    N=3;L=6;F=np.array([[w**(-a*j) for j in range(5)] for a in range(5)])/5**.5   # associator matrix (1/sqrt5) chi^{-1}
    Pj=[np.outer(F[:,j],F[:,j].conj()) for j in range(5)];loc=sum(LIT[j]*Pj[j] for j in range(5))
    H=np.zeros((125,125),complex);cf=list(itertools.product(range(5),repeat=N));ix={s:i for i,s in enumerate(cf)}
    for s in cf:
        for i in range(N):
            H[ix[s],ix[s]]+=LIT[(s[(i+1)%N]-s[i])%5]
            for u in range(5): t=s[:i]+(u,)+s[i+1:];H[ix[t],ix[s]]+=loc[u,s[i]]
    e1=np.linalg.eigvalsh(H);e2=np.linalg.eigvalsh(dense(LIT,N,0)[0]);claim(1,abs(e1-e2).max()<1e-10,'path operator and clock operator, L=6, all 125 levels, max difference %.1e'%abs(e1-e2).max())
    worst=0;asym=9
    for N in (3,4):
        S={}
        for D in range(5):
            H,dig=dense(LIT,N,D);q=dig.sum(1)%5
            for Q in range(5): S[Q,D]=np.linalg.eigvalsh(H[np.ix_(q==Q,q==Q)])
        worst=max(worst,max(abs(S[Q,D]-S[D,Q]).max() for Q in range(5) for D in range(5)))
        asym=min(asym,max(abs(S[Q,D]-S[-D%5,-Q%5]).max() for Q in range(5) for D in range(5)))
    claim(1,worst<1e-10,'sector (Q,D) = sector (D,Q), all levels, max difference %.1e'%worst)
    claim(1,asym>1e-2,'negative control: (Q,D) = (-D,-Q) is false, difference %.3f'%asym)
def claim2(SP):
    say('\nClaim 2: boson towers, every level with N(E-Emin) < %g, all 25 (Q,D) sectors and all momenta'%W0)
    r=Ring(LIT,9,2);T9=table('lit',9);d=max(abs(r.block(D,n,4)-np.array(T9[2,D,(5*n+2*D)%45][:4])).max() for D,n in ((0,0),(2,1),(3,8)))
    r=Ring(LIT,10,3);T10=table('lit',10);d=max(d,max(abs(r.block(D,n,2)-np.array(T10[3,D,(5*n+3*D)%50][:2])).max() for D,n in ((0,0),(4,8))))
    claim(2,d<1e-6,'stored N=9, 10 tables against blocks recomputed here, max difference %.1e'%d)
    T11=table('lit',11)
    for N in (7,8,9,11,10):
        R=SP[N] if N in SP else {9:T9,10:T10,11:T11}[N];ref=min(N*e[0] for e in R.values());B=boson_blocks(FROZEN,N,W0)
        B={k:[x-ref for x in v] for k,v in B.items()};n,rms,mx=compare(R,B,N,W0,ref)
        claim(2,mx<.5 and n>=50,'N=%d (%s): %d levels matched one to one, rms %.3f, max %.3f'%(N,'recomputed' if N in SP else 'table, not used in the fit' if N==11 else 'table',n,rms,mx))
        if N>=10:                          # wider window, it contains second-level left states (multiplicity 2) and first right-moving descendants
            B2={k:[x-ref for x in v] for k,v in boson_blocks(FROZEN,N,6.5).items()};n,rms,mx=compare(R,B2,N,6.5,ref)
            claim(2,mx<.6 and n>=80,'N=%d, wider window 6.5: %d levels matched one to one, rms %.3f, max %.3f'%(N,n,rms,mx))
    bad={(k[0],-k[1]%5,k[2]):v for k,v in B.items()};n,rms,mx=compare(R,bad,10,W0,ref);claim(2,mx>.5,'negative control: twist sign reversed, max deviation %.1f'%mx)
def dmrg_rows(fn):
    M={}
    for l in open(os.path.join(RUNS,fn)):
        h,_,m=l.partition('#');t=h.split();k=tuple(map(int,t[:3]));v=(float(t[-3]),float(t[-2]),float(t[-1]),float(m.split()[1]) if m.strip() else None,float(m.split()[0]) if m.strip() else None)
        if k not in M or v[0]<M[k][0]: M[k]=v
    return M
def merged(*Ms):                           # lowest energy per sector, a sector present in two files counts once
    O={}
    for M in Ms:
        for k,v in M.items():
            if k not in O or v[0]<O[k][0]: O[k]=v
    return O
def fitrows(Ns,W,SP):
    p=FROZEN;rows=[]
    for N in Ns:
        R=SP[N] if N in SP else table('lit',N);C=defaultdict(list);c0=int(round(p[4]*N))
        for q in range(c0-9,c0+10):
            for d in range(c0-9,c0+10):
                for a in range(3):
                    for b in range(4): C[q%5,d%5,(q*d+5*a-5*b)%(5*N)].append((P2*(p[1]*((q+d-2*p[4]*N)**2/20+a)+p[2]*((q-d)**2/20+b)),q,d,a,b))
        for k,L in C.items():
            L.sort()
            if k[1]>=k[0] and L[0][0]<W and L[1][0]>L[0][0]+.6 and L[0][3]+L[0][4]<=1: rows.append((N,)+L[0][1:]+(R[k][0],))
    return rows
def fit(rows,cfix=None,cubic=True):       # cubic=False: 8 parameters, no terms of order N^-3
    A=np.array(rows,float).T;free=[i for i in range(14) if not(cfix and i==3) and (cubic or not 7<=i<=12)];p=np.array(FROZEN)
    if not cubic: p[7:13]=0
    if cfix: p[3]=cfix
    def res(x): y=p.copy();y[free]=x;return A[0]*(level(y,*A[:5])-A[5])
    r=least_squares(res,p[free],x_scale='jac',max_nfev=3000);p[free]=r.x;return p,np.sqrt(np.mean(r.fun**2))
def spacings(SP):                          # (N,q,d,a,b, (E_desc-E_primary)N/2pi, j, (q-d)^2/20) for isolated level-one descendants
    out=[];p=FROZEN
    for N in (6,7,8,9,10):
        R=SP[N] if N in SP else table('lit',N);B=defaultdict(list);c0=int(round(p[4]*N));ob={}
        for q in range(c0-9,c0+10):
            for d in range(c0-9,c0+10):
                if abs(q+d-2*p[4]*N)>=7: continue
                for a in range(4):
                    for b in range(5): B[q%5,d%5,(q*d+5*a-5*b)%(5*N)]+=[(N*level(p,N,q,d,a,b),q,d,a,b)]*(PART[a]*PART[b])
        ref=min(N*e[0] for e in R.values())
        for k,L in B.items():
            L.sort()
            for i,x in enumerate(L[:6]):
                if (i==0 or x[0]-L[i-1][0]>.6) and (i+1==len(L) or L[i+1][0]-x[0]>.6) and i<len(R.get(k,[])) and x[0]-ref<8.5: ob[x[1:]]=N*R[k][i]
        out+=[(N,q,d,a,b,(e-ob[q,d,0,0])/P2,q+d-2*p[4]*N,(q-d)**2/20) for (q,d,a,b),e in ob.items() if a+b==1 and (q,d,0,0) in ob and q<=d]
    return out
def claim3(SP,DM,DG):
    say('\nClaim 3: central charge and offset from a joint fit, N=6..40')
    ex=[(N,)+best_label(FROZEN,N,Q,D)[1:]+(0,0,v[0]) for (N,Q,D),v in merged(DM,DG).items() if N>=15 and v[2]<6e-7]
    cs=[];rh=[];ratio=[]
    for Ns,W in (((6,7,8,9,10),2.5),((7,8,9,10),2.5),((8,9,10),2.5),((8,9,10),3.5),((9,10),3.),((10,),3.)):
        rows=fitrows(Ns,W,SP)+ex;p,r=fit(rows);p8,r8=fit(rows,8/7);cs.append(p[3]);rh.append(p[4]);ratio.append(r8/r)
        say('    N>=%d W=%g: %d levels, c %.4f, rho %.5f, vR %.4f, vL %.4f, rms %.4f. With c=8/7 fixed: rms %.4f'%(Ns[0],W,len(rows),p[3],p[4],p[1],p[2],r,r8))
    claim(3,min(cs)>=.997 and max(cs)<=1.004,'c between 0.997 and 1.004 in the six fits with terms of order N^-3')
    sm=lambda Ns:[(N,)+best_label(FROZEN,N,Q,D)[1:]+(0,0,min(v[0] for k,v in table('lit',N).items() if k[:2]==(Q,D))) for N in Ns for Q in range(5) for D in range(Q,5)]
    c8=[];r8s=[]
    for nm,rows in (('N>=15',ex),('N>=20',[r for r in ex if r[0]>=20]),('N>=15 and minima of N=10,11',ex+sm((10,11))),('N>=15 and minima of N=8..11',ex+sm((8,9,10,11)))):
        p,r=fit(rows,None,False);p8,r8=fit(rows,8/7,False);c8.append(p[3]);rh.append(p[4]);r8s.append(r8/r)
        say('    8 parameters, no N^-3 terms, %s: %d levels, c %.4f, rho %.5f, vR %.4f, vL %.4f, rms %.4f. With c=8/7 fixed: rms %.4f'%(nm,len(rows),p[3],p[4],p[1],p[2],r,r8))
    claim(3,min(c8)>=.985 and max(c8)<=.992,'c between 0.985 and 0.992 in the four fits without such terms')
    claim(3,min(cs+c8)>=.98 and max(cs+c8)<=1.01,'c between 0.98 and 1.01 in all ten fits (%.4f to %.4f)'%(min(cs+c8),max(cs+c8)))
    claim(3,min(r8s)>=2 and max(r8s)<=6,'c=8/7 raises the rms of the 8-parameter fits by factors %s'%' '.join('%.1f'%x for x in r8s))
    claim(3,min(rh)>=.1979 and max(rh)<=.1982,'rho between 0.1979 and 0.1982 in all ten fits, so not 1/5')
    claim(3,ratio[0]>=5 and min(ratio)>1.4,'negative control: c=8/7 raises the rms by factors %s'%' '.join('%.1f'%x for x in ratio))
    # no fit at all: second differences of energies in one direction, divided by the descendant spacing, equal 8/20 for the self-dual radius
    rr=[]
    for N in (7,8,9,10,11):
        T=table('lit',N);E=lambda q,d,a=0,b=0:T[q%5,d%5,(q*d+5*a-5*b)%(5*N)][0];o=[]
        for q,d in ((2,2),(2,1)): o+=[(E(q+1,d+1)+E(q-1,d-1)-2*E(q,d))/(E(q,d,1,0)-E(q,d)),(E(q+1,d-1)+E(q-1,d+1)-2*E(q,d))/(E(q,d,0,1)-E(q,d))]
        rr.append(o);say('    N=%d ratios, expected 0.4: right %.3f left %.3f around (2,2), right %.3f left %.3f around (2,1)'%((N,)+tuple(o)))
    rr=np.array(rr);claim(3,rr.min()>=.37 and rr.max()<=.42 and abs(rr[-1]-.4).max()<=.011,'radius from ratios of level differences without a fit: all in [0.37,0.42], at N=11 within 0.011 of 0.4')
    # no assumption on the radius: Casimir term from fits with free factors on both charge energies, velocities from descendant spacings
    pr=[]
    for Ns,W in (((6,7,8,9,10),3.),((7,8,9,10),3.),((8,9,10),3.5)):
        A=np.array(fitrows(Ns,W,SP)+ex).T
        def res(x):
            y=x[:14];N,q,d,aa,b,E=A;j=q+d-2*y[4]*N
            return N*(level(y,N,q,d,aa,b)-E)+P2*(x[14]*y[1]*j*j+x[15]*y[2]*(q-d)**2)/20
        x=least_squares(res,np.r_[FROZEN,0,0],x_scale='jac',max_nfev=3000).x;pr.append(x[3]*(x[1]+x[2]))
    say('    Casimir product c(vR+vL) with free radius: '+' '.join('%.4f'%x for x in pr))
    SPc=spacings(SP);vr=[];vl=[]
    for jm,Nm in ((7,6),(4,6),(3,6),(2,6),(3,7)):
        o=[]
        for typ in (3,4):
            X=np.array([x for x in SPc if x[typ]==1 and abs(x[6])<jm and x[0]>=Nm],float);N,j,h=X[:,0],X[:,6],X[:,7]
            M=np.c_[np.ones(len(X)),j/N,1/N**2,j*j/N**2,h/N**2];o+=[np.linalg.lstsq(M,X[:,5],rcond=None)[0][0],len(X)]
        vr.append(o[0]);vl.append(o[2]);say('    spacings with |j|<%d, N>=%d: %d right-moving, vR %.4f, %d left-moving, vL %.4f'%(jm,Nm,o[1],o[0],o[3],o[2]))
    claim(3,min(vr)>=.96 and max(vr)<=1.02 and min(vl)>=.44 and max(vl)<=.49,'velocities from spacings alone: vR in [0.96,1.02], vL in [0.44,0.49], as the self-dual radius requires')
    ci=[a/(b+c) for a in pr for b,c in zip(vr,vl)];claim(3,min(ci)>=.95 and max(ci)<=1.05,'c without any assumption on the radius: %.3f to %.3f, in [0.95,1.05]'%(min(ci),max(ci)))
    S={k[0]:v[1] for k,v in DG.items()};k=sorted(x for x in S if x>=10);sl=3*np.polyfit(np.log(k),[S[x] for x in k],1)[0]
    say('    half-ring entropy at q=d=N/5:',' '.join('%d:%.5f'%(x,S[x]) for x in k));claim(3,.96<=sl<=1.06,'entropy slope for N>=10 gives c_S = %.3f, in [0.96, 1.06]'%sl)
def claim4(DM,DG,MO):
    say('\nClaim 4: parameters frozen from N<=10 predict N=15..40')
    worst=0;n=0
    for M in (merged(DM,DG),):
        for (N,Q,D),v in sorted(M.items()):
            if N<15: continue
            e,q,d=best_label(FROZEN,N,Q,D);x=N*(v[0]-e);n+=1;worst=max(worst,abs(x))
            if D==0 or (Q,D) in [k[1:] for k in DG if k[0]==N]: say('    N=%d Q=%d D=%d label (%d,%d) E %.6f predicted %.6f N*diff %+.4f'%(N,Q,D,q,d,v[0],e,x))
    claim(4,worst<=.04 and n>=30,'%d sector minima, max N|E-predicted| = %.4f <= 0.04'%(n,worst))
    bad=0;n=0
    ME={}                                  # lowest state with a momentum reading in each sector
    for M in (DM,MO,DG):
        for k,v in M.items():
            if v[3] is not None and k[0]>=10 and (k not in ME or v[0]<ME[k][0]): ME[k]=v
    for (N,Q,D),v in sorted(ME.items()):
        e,q,d=best_label(FROZEN,N,Q,D)
        bad=max(bad,0 if v[4]>.995 else 9)
        x=(v[3]-q*d/5)%N;x=min(x,N-x);n+=1;bad=max(bad,x)
        if D==0 and N>=15: say('    N=%d Q=%d: momentum %.4f, predicted %g mod %d'%(N,Q,v[3],q*d/5,N))
    claim(4,bad<.01 and n>=18,'%d lattice momenta equal qd/5 mod N, all with |<T>| > 0.995, max deviation %.4f'%(n,bad))
    x=[l.split('#') for l in open(os.path.join(RUNS,'dmrg_mom.txt')) if l.startswith('15 4 0 3 ')][0];e4=float(x[0].split()[-3]);m4=float(x[1].split()[1]);p4=level(FROZEN,15,4,0)
    claim(4,abs(15*(e4-p4))<=.04 and abs(m4)<.01,'N=15 Q=4 metastable run: energy %.6f, momentum %.4f, the formula has the level (4,0) at %.6f, momentum 0'%(e4,m4,p4))
    say('    states contracted here (states/):');bad=0;top=0;ds=[]
    for fn in ['n20_q4']+['n40_q%d'%Q for Q in range(5)]:
        N,Q,D,e,t,m=mps_check(os.path.join(HERE,'states',fn+'.npz'),LIT);pe,q,d=best_label(FROZEN,N,Q,D);x=(m-q*d/5)%N;x=min(x,N-x)
        bad=max(bad,x,0 if t>.999 else 9);top=max(top,abs(N*(e-DM[N,Q,D][0])));ds.append(N*(e-pe))
        say('    N=%d Q=%d D=%d: energy %.6f, table %.6f, predicted %.6f, N*(state-predicted) %+.4f, momentum %.4f, |<T>| %.5f'%(N,Q,D,e,DM[N,Q,D][0],pe,ds[-1],m,t))
    claim(4,bad<.01 and top<=.01 and max(map(abs,ds))<=.04,'six stored states: momenta qd/5 mod N within %.4f, N*energy within %.4f of the table and within %.4f of the prediction'%(bad,top,max(map(abs,ds))))
    e40=[DM[40,Q,0][0]-best_label(FROZEN,40,Q,0)[0] for Q in range(5)];de=np.mean(e40)/40;sp=40*np.ptp(e40)
    claim(4,-1.6e-5<=de<=-1.4e-5 and sp<=.001 and all(-.025<=40*x<=-.023 for x in e40),'the five D=0 residuals at N=40 are one common shift of e_inf by %.2e, spread in N*E %.4f'%(de,sp))
    N,Q,D,e2,t,m=mps_check(os.path.join(HERE,'states','n20_q4.npz'),(0.,0.,1.,G,1.));claim(4,abs(e2-DM[20,4,0][0])>.1,'negative control: N=20 state, other coefficients, energy %.4f'%e2)
PFX=np.array([4,4,6,6])/35
def mismatch(e):                           # best velocity and any vacuum charge, relative norm of what is left
    g=np.sort(np.array(e)-min(e))[1:];return np.linalg.norm(g-(g@PFX)/(PFX@PFX)*PFX)/np.linalg.norm(g)
def claim5(DM):
    say('\nClaim 5: parafermion test')
    v=5*np.sin(np.pi/5)*(G+2*np.cos(P2/5))/5
    for N in (6,7,8):
        R=table('fm',N)
        if N<8:                            # stored lists miss exact charge-conjugation doublets above the window, so use the recomputed ones
            Rn=spectrum(FM,N);cut=min(e[0] for e in R.values())+1.3*P2*v/N
            claim(5,all(abs(a-b)<1e-6 for k in R for a,b in zip([x for x in R[k] if x<cut],Rn[k])),'control table N=%d agrees with the recomputed levels inside the window'%N);R=Rn
        n,rms,mx=compare(R,pf_blocks(N),N,1.3,N*min(e[0] for e in R.values()),1/P2/v);claim(5,mx<.15 and n>=60,'control, -(P1+gamma P2+P3) at N=%d: %d levels with x<1.3 match the parafermion sectors, no free parameter, rms %.3f, max %.3f'%(N,n,rms,mx))
    fm=mismatch([table('fm',8)[Q,0,0][0] for Q in range(5)]);claim(5,fm<.05,'D=0 sector gaps, control N=8: mismatch %.3f'%fm)
    ed=table('lit',10);out=[(10,mismatch([min(x[0] for k,x in ed.items() if k[:2]==(Q,0)) for Q in range(5)]))]+[(N,mismatch([DM[N,Q,0][0] for Q in range(5)])) for N in (15,20,30,40)]
    claim(5,min(x for _,x in out)>=.28,'D=0 sector gaps, printed chain: mismatch '+' '.join('N=%d:%.3f'%x for x in out))
    q,m=np.meshgrid(np.arange(-20,21),5*np.arange(-4,5),indexing='ij');lo=9
    for ra in (.1,.2,.3,.4,.46,.5,.6,.8,1.):
        for th in np.arange(0,5,.01):
            e=((q+m-2*th)**2+ra*(q-m)**2)/20;lo=min(lo,mismatch([e[q%5==Q].min() for Q in range(5)]))
    claim(5,lo>=.28,'boson limit, 500 offsets and vL/vR from 0.1 to 1: mismatch at least %.3f on the grid'%lo)
def claim6():
    say('\nClaim 6: the operator behind Fig. 21')
    f=(0.,-1.,-G,-1.,0.);a=np.linalg.eigvalsh(dense(f,5,0)[0]);b=np.linalg.eigvalsh(dense(FM,5,0)[0]);claim(6,abs(a-b).max()<1e-9,'-(P1+gamma P2+P3) and the centred form agree at N=5, all 3125 levels, max difference %.1e'%abs(a-b).max())
    h=np.linalg.eigvalsh(dense((0.,1.,-2-5**.5,1.,0.),5,0)[0]);claim(6,np.ptp(h-a)<1e-9,'P1-(2+sqrt5)P2+P3 has the same N=5 spectrum up to a constant, spread %.1e'%np.ptp(h-a))
    c=coef(FM).real;r=c[1]/c[2]-np.sin(P2/5)/np.sin(np.pi/5);claim(6,abs(r)<1e-12 and c[1]<0 and c[2]<0,'Fourier coefficients have the ferromagnetic Fateev-Zamolodchikov ratio and sign, error %.1e'%abs(r))
    M=dmrg_rows('dmrg_fm.txt');bad=0
    for N in (10,20):
        s=M[N,0,0][1];bad=max(bad,abs(s-FIG[2*N][0]));say('    L=%d entropy %.4f figure %.4f'%(2*N,s,FIG[2*N][0]))
    for N in (10,15,20):
        g=np.log(M[N,1,0][0]-M[N,0,0][0]);bad=max(bad,abs(g-FIG[2*N][1]));say('    L=%d log gap %.4f figure %.4f'%(2*N,g,FIG[2*N][1]))
    R=table('lit',10);e=sorted(x for (Q,D,p),v in R.items() if D==0 for x in v);g=np.log(e[1]-e[0])
    claim(6,bad<=.01,'figure markers reproduced, max difference %.4f (reading error about 0.002)'%bad);claim(6,abs(g-FIG[20][1])>.5,'negative control: printed operator at L=20 has log gap %.3f, figure %.3f'%(g,FIG[20][1]))
def main():
    claim1();SP={N:spectrum(LIT,N) for N in (6,7,8)};say('  spectra N=6,7,8 recomputed, %.0f s'%(time.time()-T0))
    DM=dmrg_rows('dmrg_lit.txt');DG=dmrg_rows('dmrg_diag.txt');MO=dmrg_rows('dmrg_mom.txt')
    claim2(SP);claim3(SP,DM,DG);claim4(DM,DG,MO);claim5(DM);claim6()
    text={1:'clock form and exact duality (checked at N=3,4, proved for all N in proof.md)',2:'c=1 boson towers matched level by level, N=7..11',3:'c in [0.98,1.01] in ten fits, rho in [0.1979,0.1982], c=8/7 disfavoured',4:'frozen parameters predict the energies read from files for N=15..40, six of these states (N=20 and 40) contracted here',5:'parafermion spectrum fails for the printed chain and holds for the control',6:'supporting remark: -(P1+gamma P2+P3) reproduces our reading of the Fig. 21 markers within 0.01, the printed operator does not'}
    say('')
    for n in range(1,7): say('CLAIM %d: %s  %s'%(n,'PASS' if RESULT[n] else 'FAIL',text[n]))
    say('time %.0f s'%(time.time()-T0));sys.exit(0 if all(RESULT.values()) else 1)
if __name__=='__main__': main()

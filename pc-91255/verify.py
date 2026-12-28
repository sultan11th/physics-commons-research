#!/usr/bin/env python3
"""Checker for the stability of the teardrop-heart (Miura, Conjecture 6.1).  Run: python3 -I verify.py
Interval arithmetic (mpmath.iv) is used for claims 1 to 4. Claim 5 is a floating point test.
The theorem is proved in proof.md and is not tested here. Claims 1 to 4 are the numerical inputs of that proof."""
import sys, time, random
import numpy as np
import mpmath as mp
from mpmath import iv
iv.prec=170; mp.mp.prec=200
I=iv.mpf
lo=lambda x: mp.mpf(x.a); hi=lambda x: mp.mpf(x.b)
def hull(a,b): return I([a,b])
def pm(r): r=hi(I(r)); return I([-r,r])
R0=I(1)/4
def pair(c,w,a,J=16):
    """enclosures of int 1/d_a and int d_a over [c-w,c+w]"""
    g=[1-a/2+a/2*iv.cos(2*c)]; s,co=iv.sin(2*c),iv.cos(2*c); p=I(1)
    for j in range(1,J):
        p=p*2/j; der=[co,-s,-co,s][j%4]; g.append(a/2*p*der)
    y=[1/iv.sqrt(g[0])]
    for j in range(J-1):   # g y' = -g' y/2
        t=I(0)
        for i in range(1,j+2):
            t+=g[i]*y[j+1-i]*(I(i)/2+(j+1-i))
        y.append(-t/((j+1)*g[0]))
    z=[sum((g[i]*y[j-i] for i in range(j+1)),I(0)) for j in range(0,J)]
    amax=a*(1+iv.cosh(2*R0))/2 if hasattr(iv,'cosh') else a*(1+(iv.exp(2*R0)+iv.exp(-2*R0))/2)/2
    assert hi(amax)<1
    q=w/R0; assert hi(q)<0.5
    tail=2*w*q**J/(1-q)
    e1=pm(tail/iv.sqrt(1-amax)); e2=pm(tail*iv.sqrt(1+amax))
    r1=r2=I(0); wp=w
    for j in range(0,J,2):
        r1+=2*y[j]*wp/(j+1); r2+=2*z[j]*wp/(j+1); wp=wp*w*w
    return r1+e1,r2+e2
def integ(p,q,a,n,J=40):
    s1=s2=I(0)
    for i in range(n):
        A=p+(q-p)*i/n; B=p+(q-p)*(i+1)/n
        u,v=pair((A+B)/2,(B-A)/2,a,J); s1+=u; s2+=v
    return s1,s2
def root(fun,guess,rad):
    """enclosure of a zero by a verified sign change"""
    l,r=I(guess-rad),I(guess+rad); a,b=fun(l),fun(r)
    assert (hi(a)<0<lo(b)) or (hi(b)<0<lo(a)), "no sign change"
    return hull(guess-rad,guess+rad)
def constants():
    d=lambda a,t: mp.sqrt(1-a*mp.sin(t)**2)
    rad=mp.mpf(10)**-32
    bf=lambda m: mp.pi-mp.asin(1/mp.sqrt(2*m))
    m0,h0,tg=mp.mpf('0.731183025741041186824233365222836063'),mp.mpf('0.843627250249643666390588030235882197'),mp.mpf('1.44481275522656171289889738066316395')   # guesses only, each is enclosed by a sign change below
    def b_of(m,g=None):
        g=bf(mp.mpf(m.mid)); tgt=-iv.sqrt(1-1/(2*m)); return root(lambda u: iv.cos(u)-tgt, g, 100*rad)
    def IT(m): s,t=integ(I(0),b_of(m),m,24); return 2*t-s
    def IH(a): s,t=integ(-iv.pi/4,iv.pi/2,a,24); return (2/a)*t-(2/a-1)*s
    m=root(IT,m0,10**6*rad); h=root(IH,h0,10**6*rad)
    b=root(lambda u: iv.cos(u)+iv.sqrt(1-1/(2*m)), bf(m0), 10**8*rad)
    C=iv.sqrt((2-h)/(2*m-1)); k=iv.sqrt(2*(2*m-1))
    yH=lambda t: 2*C/h*(iv.sqrt(1-h*iv.sin(t)**2)-iv.sqrt(1-h/2))
    def uof(t,rd): 
        c=-(yH(t)+k)/(2*iv.sqrt(m)); return root(lambda u: iv.cos(u)-c, mp.acos(mp.mpf(c.mid)), rd)
    def G(t,rd=10**10*rad):
        u=uof(t,rd); s,q=integ(I(0),u,m,24); xT=2*q-s; s,q=integ(-iv.pi/4,t,h,24); return xT-C*((2/h)*q-(2/h-1)*s)
    tR=root(G,tg,10**13*rad); uR=uof(tR,10**14*rad)
    s,q=integ(I(0),uR,m,24); xR=2*q-s
    f=2-2*h/C**2
    return dict(m=m,h=h,b=b,C=C,k=k,mu=k*k,tR=tR,uR=uR,xR=xR,f=f,yR=yH(tR),FH=2*h/C**2)
class Mesh:
    def __init__(M,c,h0):
        M.c=c; seg=[(I(0),c['uR'],0),(c['uR'],c['b'],0),(-iv.pi/4,c['tR'],1),(c['tR'],iv.pi/2,1)]
        M.he=[];M.F=[];M.pc=[];M.v0=[];M.v1=[]
        def val(A,u):
            s=iv.sin(u)
            if A==0: dd=iv.sqrt(1-c['m']*s*s); return 1-2*c['m']*s*s, 2*iv.sqrt(c['m'])*s*dd, 2*iv.sqrt(c['m'])*iv.cos(u)
            return iv.cos(2*u),-iv.sin(2*u),-2*iv.sqrt(1-c['h']*s*s)/c['C']
        for ip,(p,q,A) in enumerate(seg):
            # interior nodes are plain floats at nearly equal arclength distance, end nodes are the enclosures
            fp,fq=float(p.mid),float(q.mid); g=np.linspace(fp,fq,4001); sp=1/np.sqrt(1-float((c['h'] if A else c['m']).mid)*np.sin(g)**2)*(float(c['C'].mid) if A else 1)
            cs=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(g))]; ne=int(np.ceil(cs[-1]/h0))
            nd=[p]+[I(float(z)) for z in np.interp(np.linspace(0,cs[-1],ne+1),cs,g)[1:-1]]+[q]; vs=[val(A,u) for u in nd]
            if ip==2: M.j=len(M.he)
            for i in range(ne):
                l=pair((nd[i]+nd[i+1])/2,(nd[i+1]-nd[i])/2,c['h'] if A else c['m'],14)[0]*(c['C'] if A else 1)
                M.he.append(l);M.F.append(c['FH'] if A else I(2));M.pc.append(ip);M.v0.append(vs[i]);M.v1.append(vs[i+1])
        M.N=len(M.he)
        M.H=I(max(hi(x) for x in M.he)); M.len=sum(M.he,I(0))
        M.k2=max(hi(4*c['m']),hi(4/c['C']**2)); M.D2=I(max(hi(1+4*c['m']),hi(c['FH']/2+4/c['C']**2)))
def certify(M,V,lam,cons,dirichlet=False,node=0,Dterm=None,pen=100,info=None):
    """True if Q(w)-lam|w|^2 >= 0 is certified on the half chain for all w with the listed functionals zero"""
    c=M.c;N=M.N;H=M.H;lam=I(lam);pen=I(pen)
    h2=(H/iv.pi)**2
    if V=='q': Vm=c['mu']+3+lam; dV=3*M.D2*H*H/8   # |q|<=mu+(3/2)F, F<=2
    else: Vm=1+lam; dV=M.D2*H*H/8
    fun={'one':lambda e,v:I(1),'T':lambda e,v:I(1 if M.pc[e]<2 else 0),'H':lambda e,v:I(1 if M.pc[e]>1 else 0),
     'gap':lambda e,v:I(1 if M.pc[e] in(1,2) else 0),'tx':lambda e,v:v[0],'ty':lambda e,v:v[1],'ka':lambda e,v:v[2],
     'txT':lambda e,v:v[0] if M.pc[e]<2 else I(0),'tyT':lambda e,v:v[1] if M.pc[e]<2 else I(0),'tyH':lambda e,v:v[1] if M.pc[e]>1 else I(0)}
    sup2={'ka':I(M.k2)}; k3=iv.sqrt(I(M.k2))
    dg=lambda z: I(0) if z in('one','T','H','gap') else (k3*H*H/8 if z=='ka' else M.D2*H*H/8)
    a2=lambda z: dg(z)**2*M.len; b2=lambda z: sup2.get(z,I(1))*M.len
    rows=[];wt=[]
    def func(z):
        L=[I(0)]*(N+1)
        for e in range(N):
            g0,g1,l=fun[z](e,M.v0[e]),fun[z](e,M.v1[e]),M.he[e]
            L[e]+=l*(2*g0+g1)/6; L[e+1]+=l*(g0+2*g1)/6
        return L
    A=I(0);B=I(0)
    for z in cons: rows.append(func(z));wt.append(pen);A+=2*pen*a2(z);B+=2*pen*b2(z)
    nd=I(node)
    if Dterm:
        f,k=c['f'],c['k'];sg=I(1)/1000
        al=-sg*f*f/2;be=(f-sg*f*f*k)/2;ga=(f*k-sg*f*f*k*k)/2
        L=func('txT');L[M.j]+=be/ga;rows.append(L);wt.append(ga);nd+=al-be*be/ga
        A+=a2('txT')/sg;B+=b2('txT')/sg
    tau=2*h2*Vm
    rem=1-h2*(Vm/tau+Vm+2*dV+B)
    if not lo(rem)>=0: return False
    shift=lam+Vm*tau+2*dV+A
    D=[I(0)]*(N+1);O=[I(0)]*N
    for e in range(N):
        l=M.he[e];F=M.F[e]
        if V=='q': q0,q1=c['mu']+F*M.v0[e][0]*3/2,c['mu']+F*M.v1[e][0]*3/2
        else: q0,q1=F*M.v0[e][0]/2,F*M.v1[e][0]/2
        q0+=shift;q1+=shift
        D[e]+=1/l-l*(3*q0+q1)/12;D[e+1]+=1/l-l*(q0+3*q1)/12;O[e]+=-1/l-l*(q0+q1)/12
    D[M.j]+=nd
    r=range(1,N) if dirichlet else range(N+1); r=list(r);p=len(rows)
    S=[[(-1/wt[i] if i==j else I(0)) for j in range(p)] for i in range(p)]
    neg=0;cur=D[r[0]];bl=[rows[i][r[0]] for i in range(p)]
    piv=[]
    for t,n in enumerate(r):
        if lo(cur)>0: pass
        elif hi(cur)<0: neg+=1
        else: return False
        piv.append(cur)
        for i in range(p):
            for j in range(i+1): S[i][j]-=bl[i]*bl[j]/cur
        if t+1<len(r):
            m=O[n]/cur; nb=[rows[i][r[t+1]]-m*bl[i] for i in range(p)]; cur=D[r[t+1]]-m*O[n]; bl=nb
    for i in range(p):
        d=S[i][i]
        if hi(d)<0: neg+=1
        elif not lo(d)>0: return False
        for a in range(i+1,p):
            for b in range(i+1,a+1): S[a][b]-=S[a][i]*S[b][i]/d
    if info is not None: info.update(neg=neg,p=p,width=mp.nstr(max(hi(x)-lo(x) for x in piv),3))
    return neg==p

def upper_A(M):
    """rigorous upper bound of A from one trial field: piecewise linear in s, even, tilt 1, gaps 0, closures 0"""
    c=M.c;N=M.N;he=np.array([float(x.mid) for x in M.he]);j=M.j;F=np.array([float(x.mid) for x in M.F])
    q0=float(c['mu'].mid)+1.5*F*np.array([float(v[0].mid) for v in M.v0]);q1=float(c['mu'].mid)+1.5*F*np.array([float(v[0].mid) for v in M.v1])
    K=np.zeros((N+5,N+5));e=np.arange(N)
    K[e,e]+=1/he-he*(3*q0+q1)/12;K[e+1,e+1]+=1/he-he*(q0+3*q1)/12;o=-1/he-he*(q0+q1)/12;K[e,e+1]+=o;K[e+1,e]+=o
    pc=np.array(M.pc);R=np.zeros((4,N+1))
    for r,sel in enumerate((pc<2,pc>1,(pc==1)|(pc==2))): np.add.at(R[r],e,sel*he/2);np.add.at(R[r],e+1,sel*he/2)
    R[3,j]=1;K[N+1:,:N+1]=R;K[:N+1,N+1:]=R.T
    K[:N+1,:N+1]+=1e3*np.outer(R[0],R[0])   # harmless on the constraint set, improves conditioning
    v=np.linalg.lstsq(K,np.r_[np.zeros(N+4),.5],rcond=None)[0][:N+1] if N<300 else np.linalg.solve(K+0,np.r_[np.zeros(N+4),.5])[:N+1]
    V=[I(float(x)) for x in v];V[j]=I(1)/2
    def bump(p):   # nodal vector vanishing at the ends of piece p, integral 1 after division
        ix=[i for i in range(N) if M.pc[i]==p];B=[I(0)]*(N+1);n=len(ix)
        for t,i in enumerate(ix[1:],1): B[i]=I(t*(n-t))/n**2
        w=sum((M.he[i]*(B[i]+B[i+1])/2 for i in ix),I(0));return [x/w for x in B]
    def integral(W,ps): return sum((M.he[i]*(W[i]+W[i+1])/2 for i in range(N) if M.pc[i] in ps),I(0))
    # exact correction of the three constraints: piece 1 repairs the gap, piece 0 the teardrop, piece 3 the heart
    r1=-integral(V,(1,2));b1=bump(1);V=[x+r1*y for x,y in zip(V,b1)]
    r0=-integral(V,(0,1));b0=bump(0);V=[x+r0*y for x,y in zip(V,b0)]
    r3=-integral(V,(2,3));b3=bump(3);V=[x+r3*y for x,y in zip(V,b3)]
    dV=3*M.D2*M.H*M.H/8;Q=I(0)
    for i in range(N):
        l=M.he[i];a,b=V[i],V[i+1];g0=c['mu']+M.F[i]*M.v0[i][0]*3/2-dV;g1=c['mu']+M.F[i]*M.v1[i][0]*3/2-dV
        Q+=(b-a)**2/l-l*(a*a*(3*g0+g1)+2*a*b*(g0+g1)+b*b*(g0+3*g1))/12
    return hi(2*Q),v,max(abs(float(x.mid)) for x in(r0,r1,r3))

# ---------------------------------------------------------------- floating point test curve (claim 5)
class Curve:
    """explicit recovery curve of the proof at radius rho, winding sign sg (+1: figure-eight side)"""
    def __init__(S,c,M,v,rho,Astar,sg=1):
        m,h,b,C,k,f=(float(c[z].mid) for z in('m','h','b','C','k','f'));eps=np.sqrt(rho);infl=1+2*eps   # overlap inflated by a factor that tends to 1
        z=np.sqrt(4*k*f/(f/(4*k)+Astar));tilt=-np.sqrt(z);beta=infl*(4*k/z+z/(4*k));S.k,S.eps,S.rho=k,eps,rho
        S.pred=2*np.sqrt(f*f+4*k*f*Astar)
        def tab(A):
            u=np.linspace(-b,b,400001) if A==0 else np.linspace(-np.pi/4,5*np.pi/4,400001);a=m if A==0 else h
            sp=(1 if A==0 else C)/np.sqrt(1-a*np.sin(u)**2);um=(u[1:]+u[:-1])/2;sm=(1 if A==0 else C)/np.sqrt(1-a*np.sin(um)**2)
            s=np.r_[0,np.cumsum((sp[1:]+4*sm+sp[:-1])/6*np.diff(u))]
            th=np.unwrap(np.arctan2(2*np.sqrt(m)*np.sin(u)*np.sqrt(1-m*np.sin(u)**2),1-2*m*np.sin(u)**2)) if A==0 else -2*u
            return s,th
        sT,tT=tab(0);sH,tH=tab(1);LT,LH=sT[-1],sH[-1];tT=tT-tT[-1]+np.pi/2;S.LT,S.L=LT,LT+LH
        def grid(l):
            x=[0.]
            while x[-1]<l/2: x.append(x[-1]+min(1e-3,.02*eps+.002*x[-1]))
            x=np.array(x)*(l/2)/x[-1];return np.r_[x,l-x[-2::-1]]
        gT=grid(LT);gH=grid(LH);S.g=g=np.r_[gT,LT+gH[1:]];ds=np.diff(g);mid=(g[1:]+g[:-1])/2;S.nT=nT=len(gT)-1
        th=np.where(mid<LT,np.interp(mid,sT,tT),np.interp(mid-LT,sH,tH))
        # even field with tilt 1, gaps 0 (nodal values v on the half chain) and the field raising both gaps by 1
        sn=np.r_[0,np.cumsum([float(x.mid) for x in M.he])];half=np.where(mid<LT,np.abs(mid-LT/2),LT/2+np.minimum(mid-LT,S.L-mid))
        w1=np.interp(half,sn,v);xR=float(c['xR'].mid);wg=np.where(mid<LT,-np.cos(th)/xR,0)
        w=sg*eps*tilt*w1+3*rho*wg
        on=mid<LT;bt=np.where(on,mid/LT,0);bh=np.where(on,0,(mid-LT)/LH)
        P=[np.where(on,np.sin(np.pi*bt)**4*np.cos(j*np.pi*bt),0) for j in(0,1)]+[np.where(on,0,np.sin(np.pi*bh)**4*np.cos(j*np.pi*bh)) for j in(0,1)]
        P=np.array(P);x=np.zeros(4);tar=np.array([-beta*rho,0,beta*rho,0])
        for _ in range(30):
            a=th+rho*x@P;q=np.sqrt(1-w*w)
            tx,ty=q*np.cos(a),q*np.sin(a);res=np.array([(tx*ds)[on].sum(),(ty*ds)[on].sum(),(tx*ds)[~on].sum(),(ty*ds)[~on].sum()])-tar
            J=rho*np.array([(P*(-ty)*ds)[:,on].sum(1),(P*tx*ds)[:,on].sum(1),(P*(-ty)*ds)[:,~on].sum(1),(P*tx*ds)[:,~on].sum(1)])
            x=x-np.linalg.solve(J,res)
        w-=np.where(on,(w*ds)[on].sum()/LT,(w*ds)[~on].sum()/LH);t=np.c_[tx,ty,w];dl=(ds+np.roll(ds,-1))/2;t0=np.c_[np.cos(th),np.sin(th),0*th]
        en=lambda t:((np.roll(t,-1,0)-t)**2).sum(1)@(1/dl)
        S.E=en(t);on3=on[:,None];S.E0=en(t0)+2*(t0*ds[:,None]*on3).sum(0)[0]+2*h/C**2*(t0*ds[:,None]*~on3).sum(0)[0]   # reference corrected for the closure defect of the sampled target
        S.X=np.r_[np.zeros((1,3)),np.cumsum(ds[:,None]*t,0)];S.close=np.abs(S.X[-1]).max();S.par=x
    def distance(S):
        """smallest strand distance over 2 rho near the three double points (resampled polygons)"""
        X,g,n=S.X,S.g,S.nT;N=len(g)-1;out=[]
        W=np.linspace(-.5,.5,8001);f=lambda s:np.c_[[np.interp(s%S.L,g,X[:,q]) for q in range(3)]].T
        A=f(S.LT+W);B=f(-W);best=9e9
        for sh in range(-60,61):
            i=np.arange(max(0,sh),min(8001,8001+sh));best=min(best,np.sqrt(((A[i]-B[i-sh])**2).sum(1)).min())
        out.append(best)
        for x in S.cross:
            if x['far']:
                a=f(x['p']+np.linspace(-.02,.02,401));b=f(x['q']+np.linspace(-.02,.02,401));out.append(np.sqrt(((a[:,None]-b[None])**2).sum(2)).min())
        return min(out)/2/S.rho
    def crossings(S):
        """all crossings of the projection to z=0 and the knot determinant"""
        X,g=S.X,S.g;N=len(X)-1
        # coarse polygon away from P0, fine near P0
        keep=np.unique(np.r_[np.arange(0,N,12),np.where(np.minimum(np.minimum(g,S.L-g),np.abs(g-S.LT))<6*S.eps)[0],N]);Y=X[keep];G=g[keep];A,B=Y[:-1],Y[1:];n=len(A);xs=[]
        for i in range(n-2):
            j=np.arange(i+2,n if i>0 else n-1);r=B[i,:2]-A[i,:2];s=B[j,:2]-A[j,:2];q=A[j,:2]-A[i,:2]
            D=r[0]*s[:,1]-r[1]*s[:,0];D=np.where(D==0,1e-300,D);a=(q[:,0]*s[:,1]-q[:,1]*s[:,0])/D;e=(q[:,0]*r[1]-q[:,1]*r[0])/D
            for l in np.where((a>=0)&(a<1)&(e>=0)&(e<1))[0]:
                z1=A[i,2]+a[l]*(B[i,2]-A[i,2]);z2=A[j[l],2]+e[l]*(B[j[l],2]-A[j[l],2]);p=G[i]+a[l]*(G[i+1]-G[i]);qq=G[j[l]]+e[l]*(G[j[l]+1]-G[j[l]])
                xs.append(dict(p=p,q=qq,over=p if z1>z2 else qq,under=qq if z1>z2 else p,far=abs(A[i,0])>.3))
        S.cross=xs;K=len(xs);un=np.sort([x['under'] for x in xs]);R=[[0]*K for _ in xs]
        for r,x in enumerate(xs):
            i=int(np.searchsorted(un,x['under']));o=int(np.searchsorted(un,x['over']))%K;R[r][o]+=2;R[r][i]-=1;R[r][(i+1)%K]-=1
        return K,(abs(int(mp.nint(mp.det(mp.matrix([a[1:] for a in R[1:]]))))) if K>1 else 1)

def identities(c):
    """floating point tests of the energy identity, the coupling identity and the local model lemma"""
    m,h,b,C,k,f=(float(c[z].mid) for z in('m','h','b','C','k','f'));mu=k*k;rng=np.random.default_rng(3);n=200001
    P=[]
    for A,(p,q) in enumerate(((-b,b),(-np.pi/4,5*np.pi/4))):
        u=np.linspace(p,q,n);d=np.sqrt(1-(h if A else m)*np.sin(u)**2);sp=(C if A else 1)/d;s=np.r_[0,np.cumsum((sp[1:]+sp[:-1])/2*np.diff(u))]
        P.append((s,sp,u[1]-u[0],np.c_[np.cos(2*u),-np.sin(2*u),0*u] if A else np.c_[1-2*m*np.sin(u)**2,2*np.sqrt(m)*np.sin(u)*d,0*u],-2*d/C if A else 2*np.sqrt(m)*np.cos(u)))
    LT=P[0][0][-1];L=LT+P[1][0][-1];tz=lambda y,h_:((y[1:]+y[:-1]).sum(0)/2)*h_
    co=rng.normal(size=(3,3,2))*.1;F=(np.array([2.,0,0]),np.array([2*h/C**2,0,0]));lhs=rhs=0
    per=lambda q,s:sum(co[q,j,0]*np.cos(2*np.pi*(j+1)*s/L)+co[q,j,1]*np.sin(2*np.pi*(j+1)*s/L) for j in range(3))
    for A,(s,sp,du,t0,ka) in enumerate(P):
        S=s+(LT if A else 0);al=per(0,S);be=per(1,S);th=np.unwrap(np.arctan2(t0[:,1],t0[:,0]))+al
        t=np.c_[np.cos(be)*np.cos(th),np.cos(be)*np.sin(th),np.sin(be)];g=lambda y:np.gradient(y,du,axis=0,edge_order=2)/sp[:,None];e=t-t0
        lhs+=tz(((g(t)**2).sum(1)-ka**2)*sp,du);J=tz(e*sp[:,None],du)
        rhs+=tz(((g(e)**2).sum(1)-(3*ka**2-mu)/2*(e**2).sum(1))*sp,du)-F[A]@J
    r1=abs(lhs-rhs)
    s,sp,du,t0,ka=P[0];w=per(2,s);w=w-tz(w*sp,du)/LT;dw=np.gradient(w,du,edge_order=2)/sp;chi=t0[:,0];dchi=-ka*t0[:,1]
    r2=abs(tz((dw*dchi-(3*ka**2-mu)/2*w*chi)*sp,du)-k*(w[-1]+w[0]))
    Y=np.linspace(-9,9,3001);hits=0;worst=9.
    for _ in range(6000):
        cc,be,Y0,e=rng.uniform(-3.5,3.5),rng.uniform(-1,9),rng.normal(),rng.normal();D=k*(Y-Y0)**2-be+1j*(cc*Y+e)
        if abs(D).min()<2: continue
        a=np.unwrap(np.angle(D));wn=(a[-1]-np.angle(D[-1])-a[0]+np.angle(D[0]))/2/np.pi
        if abs(wn-1)<.1: z=cc*cc;hits+=1;worst=min(worst,be-(4*k/z+z/(4*k) if z<=4*k else 2) if cc<0 else -9)
    print("  identities: energy %.1e, coupling %.1e, model lemma: %d admissible samples, smallest overlap minus bound %.3f"%(r1,r2,hits,worst))
    return r1<1e-6 and r2<1e-6 and hits>50 and worst>-1e-3

def main():
    t0=time.time();ok={};line={};T=lambda:"[%.0f s]"%(time.time()-t0)
    # --- enclosure routines against 50 digit values
    rnd=random.Random(5);good=True;mp.mp.prec=200
    for _ in range(40):
        a=mp.mpf(rnd.uniform(.001,.8437));cc=mp.mpf(rnd.uniform(-3,3));w=mp.mpf(rnd.choice([1e-6,1e-3,.02,.06]));u,v=pair(I(cc),I(w),I(a),rnd.choice([14,16,40]))
        for r,fn in((u,lambda x:1/mp.sqrt(1-a*mp.sin(x)**2)),(v,lambda x:mp.sqrt(1-a*mp.sin(x)**2))):
            q=mp.quad(fn,[cc-w,cc+w]);good&=bool(lo(r)-mp.mpf(10)**-48<=q<=hi(r)+mp.mpf(10)**-48)
    print("enclosure routine against 50 digit quadrature on 40 random elements:",good)
    c=constants();f,k,xR=c['f'],c['k'],c['xR'];Kc=k/(2*xR)
    show=lambda x,n:"[%s, %s]"%(mp.nstr(lo(x),n),mp.nstr(hi(x),n))
    printed={'m':('0.73118302574104','0.73118302574105'),'h':('0.84362725024964','0.84362725024965'),'b':('2.16795591507530','2.16795591507531'),
      'uR':('1.367810364257','1.367810364258'),'tR':('1.444812755226','1.444812755227'),'xR':('0.491746029633','0.491746029634'),
      'k':('0.961629919960','0.961629919961'),'f':('1.325365284325','1.325365284326')}
    def inside(x,p): return hi(I(p[0]))<=lo(x) and hi(x)<=lo(I(p[1]))
    g1=all(inside(c[z],p) for z,p in printed.items())
    for z,p in printed.items(): print("  %-3s in [%s, %s]"%(z,*p))
    g1&=lo(f)>0 and lo(Kc)>0 and inside(Kc,('0.977770','0.977772'));print("  K=k/(2 x_R) in [0.977770, 0.977772]",T())
    # the curve is the one of the statement: both coordinates of T and H agree at P_R
    M=Mesh(c,.01);M2=Mesh(c,.002);print("meshes with",M.N,"and",M2.N,"elements on the half curve",T())
    LL=(2*M2.len);g1&=inside(LL,('16.51830','16.51831'));E0=c['mu']*LL;g1&=inside(E0*LL,('252.317','252.318'));print("  length L in [16.51830, 16.51831], normalized energy of the target in [252.317, 252.318]")
    # --- claim 2
    r=[certify(M,'q','0.55',['T','H','gap','tx']),certify(M,'q','0.25',['gap','ty'],dirichlet=True)]
    neg=[certify(M,'q',0,['T','H','tx']),certify(M,'q',0,['ty'],dirichlet=True)]
    ok[2]=all(r) and not any(neg);line[2]="vertical form >= 0.25 |w|^2 (even part 0.55, odd part 0.25). Controls with the crossing condition removed are rejected: %s %s"%(not neg[0],not neg[1])
    # --- claim 3
    nd=-f/(2*k);r=[certify(M,'p','0.65',['tx','one','ka'],Dterm=True),certify(M,'p','0.15',['tyT','tyH'],dirichlet=True,node=nd)]
    neg=[certify(M,'p','0.17',['tyT','tyH'],dirichlet=True,node=nd),certify(M,'p',0,[],dirichlet=True,node=nd)]
    ok[3]=all(r) and not any(neg);line[3]="in-plane form >= 0.15 |phi|^2 (even part 0.65, odd part 0.15). Controls (constant 0.17, closure removed) are rejected: %s %s"%(not neg[0],not neg[1])
    print("certificates done",T())
    # --- claim 4
    Alow=certify(M2,'q',0,['T','H','gap','tx'],node=-2*I('0.935'),pen=4000);ctl=certify(M2,'q',0,['T','H','gap','tx'],node=-2*I('0.9368'),pen=4000)
    up,v,_=upper_A(M);A=hull(lo(I('0.935')),hi(I('0.9368')));Js=2*iv.sqrt(f*f+4*k*f*A);J2=Js*LL*LL
    ok[4]=Alow and up<lo(I('0.9368')) and not ctl and inside(Js,('5.108','5.112')) and inside(J2,('1393','1395'))
    line[4]="0.935 <= A <= 0.9368, J* in [5.108, 5.112], L^2 J* in [1393, 1395]. Control A >= 0.9368 is rejected: %s"%(not ctl)
    print("two-sided bound of A done",T())
    # --- claim 5
    g5=identities(c);Af=.9366;rows=[]
    for rho in(1e-3,1e-4,1e-5):
        S=Curve(c,M,v,rho,Af);K,det=S.crossings();d=S.distance();ex=(S.E-S.E0)/rho
        print("  rho %.0e crossings %d determinant %d strand distance/(2 rho) %.4f  (E-E0)/rho %.4f  J* %.4f  closure %.0e"%(rho,K,det,d,ex,S.pred,S.close));rows.append(abs(ex-S.pred));g5&=K==4 and det==5 and d>=1 and S.close<1e-9
    g5&=rows[2]<rows[1]<rows[0] and rows[2]<.15
    S=Curve(c,M,v,1e-4,Af,sg=-1);K,det=S.crossings();print("  control, opposite tilt: crossings %d determinant %d"%(K,det));g5&=det==3
    ok[5]=g5;line[5]="floating point tests: the energy identity, the coupling identity and the model bound hold on random data, the explicit thick curves have determinant 5 and strand distance at least 2 rho at rho = 1e-3, 1e-4, 1e-5, the energy excess over rho approaches J*, the opposite tilt gives determinant 3"
    ok[1]=bool(g1 and good)
    line[1]="enclosures of m, h, b, the crossing P_R, k, f, K, L and the target energy, with f > 0 and K > 0 (printed digits tested)"
    for i in range(1,6): print("CLAIM %d: %s  %s"%(i,"PASS" if ok[i] else "FAIL",line[i]))
    print("NOTE: the theorem itself is proved in proof.md. This program does not test it. It certifies the inputs of the proof (claims 1 to 4).")
    print("NOTE: the sign changes prove existence of m, h and P_R in the intervals. Uniqueness is taken from the problem statement and Miura, Proposition 3.2.")
    print("time %.0f s"%(time.time()-t0));sys.exit(0 if all(ok.values()) else 1)
if __name__=='__main__': main()

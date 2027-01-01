# =====================================================================================================================
# PART 6. The checks
# =====================================================================================================================
T_START=time.time();RESULT={}
def say(*a):print(*a,"[%.0f s]"%(time.time()-T_START),flush=True)
PADB=1e-13                                    # every (x,t) box is enlarged by this amount before it is checked
def wide(b):return (b[0]-PADB,b[1]+PADB,b[2]-PADB,b[3]+PADB)
def canon(v,what):
    """coordinates of the certificate are multiples of 1/2^20 (x) or 1/(100*2^20) (t) up to rounding. returns the exact integer"""
    s=2**20*(1 if what=='x' else 100);n=round(v*s);assert abs(v-n/s)<PADB/4;return n
def covered(target,boxes):
    """exact check: is the closed box target (integers or floats, any dimension d) contained in the union of the closed boxes"""
    d=len(target)//2;st=[(tuple(target),np.asarray(boxes))]
    while st:
        b,C=st.pop()
        for a in range(d):C=C[(C[:,2*a]<b[2*a+1])&(C[:,2*a+1]>b[2*a])]
        if not len(C):return False
        if np.all([(C[:,2*a]<=b[2*a])&(C[:,2*a+1]>=b[2*a+1]) for a in range(d)],0).any():continue
        for a in range(d):
            v=np.concatenate([C[:,2*a],C[:,2*a+1]]);v=v[(v>b[2*a])&(v<b[2*a+1])]
            if len(v):
                m=v[np.argmin(abs(v-(b[2*a]+b[2*a+1])/2))].item();p,q=list(b),list(b);p[2*a+1]=m;q[2*a]=m;st+=[(tuple(p),C),(tuple(q),C)];break
        else:return False
    return True
def negdet_iv(x0,x1,t0,t1):
    """arrays of boxes: True where det A det B<0 on the whole box (mean value form in interval arithmetic)"""
    z=np.zeros_like(x0);o1,z0=IV(z+1),IV(z);xc,tc=(x0+x1)/2,(t0+t1)/2;rx=up(np.maximum(x1-xc,xc-x0));rt=up(np.maximum(t1-tc,tc-t0))
    def f(x,t):
        o=Rq(x,t,isqrt,K3);return [o[s][0][0]*o[s][1][1]-o[s][0][1]*o[s][1][0] for s in (0,1)]
    a,b=f(IV(xc),IV(tc)),f(DV(IV(x0,x1),[o1,z0]),DV(IV(t0,t1),[z0,o1]));v=[p+q.g[0]*IV(-rx,rx)+q.g[1]*IV(-rt,rt) for p,q in zip(a,b)]
    return ((v[0].hi<0)&(v[1].lo>0))|((v[0].lo>0)&(v[1].hi<0))
def negboxes(B,NB=8):
    B=np.array([wide(b) for b in B]);e=np.arange(NB)/NB;f=np.arange(1,NB+1)/NB;ok=np.ones(len(B),bool)
    for i in range(NB):
        for j in range(NB):
            X=lambda q:B[:,0]+(B[:,1]-B[:,0])*q;T=lambda q:B[:,2]+(B[:,3]-B[:,2])*q
            ok&=negdet_iv(X(e[i])-1e-15,X(f[i])+1e-15,T(e[j])-1e-15,T(f[j])+1e-15)
    return ok
def indef(Q):
    """rigorous indefiniteness of the symmetric float matrix Q[0,0,0] (value of the form at one point) by two Rayleigh quotients"""
    q=Q[0,0,0];w,V=np.linalg.eigh(q);er=1e-13*np.sqrt((q*q).sum());a,b=V[:,0]@q@V[:,0],V[:,-1]@q@V[:,-1];return a<-er and b>er
def tree(s):return np.frombuffer(zlib.decompress(base64.b64decode(s)),np.uint8)
RINGS={}
def make_ring(r):
    k=(r['ua'],r['ub'])
    if k not in RINGS:RINGS[k]=make_ring_(r)
    return RINGS[k]
def make_ring_(r,dph=.12,dtm=.24):return Ring(r['ua'],r['ub'],dph,dtm,mid=r['mid'],ds=2,dz=4,res=((6,12),(12,48),(16,160)),tol=(1e-4,2e-4))
def cone_ok(ring,bx,k,par,trees,Rps=None):
    """rebuilds the forms for the boxes bx (same k, same parameters) and checks every leaf. returns flags and number of leaves"""
    Q,QP,lam,gap=buildB(ring,bx,k,par);fin=np.isfinite(Q).all((1,2,3,4,5))&np.isfinite(QP).all((1,2,3,4,5));assert fin.all()
    ind=np.array([indef(q) for q in Q]);Rps=[Rpoly(*b,deg=3) for b in bx] if Rps is None else Rps;g,n=Pack(ring,Q,QP,lam,Rps).leaves(trees);return g&ind,n

def cone_retry(ring,b,k,par,cap=6000):
    """the same test on one box with a fresh adaptive bisection instead of the stored tree"""
    Q,QP,lam,gap=buildB(ring,[b],k,par);return bool(np.isfinite(Q).all() and np.isfinite(QP).all() and indef(Q[0]) and Pack(ring,Q,QP,lam,[Rpoly(*b,deg=3)]).adapt(cap)[0][0])

# ---------------------------------------------------------------- claim 1
def kepler_exact():
    """exact rational arithmetic: at l=0 the matrices N2 and N4 vanish. they are polynomials of degree <=4 in p, tested at 7 values"""
    from fractions import Fraction as Fr
    n=8;mul=lambda A,B:[[sum((A[i][k]*B[k][j] for k in range(n) if A[i][k] and B[k][j]),Fr(0)) for j in range(n)] for i in range(n)];add=lambda A,B,c=1:[[A[i][j]+c*B[i][j] for j in range(n)] for i in range(n)];sc=lambda A,c:[[v*c for v in r] for r in A]
    Id=[[Fr(int(i==j)) for j in range(n)] for i in range(n)];z=[1,-1,1,-1];Ao=[[Fr(int(j==i+4)) if i<4 else Fr(2*z[i-4]) if i==j else Fr(0) for j in range(n)] for i in range(n)]
    S=[[Fr(3,2) if i>=4 and j<4 and (i-4)//2==j//2 else Fr(0) for j in range(n)] for i in range(n)];A2=mul(Ao,Ao);assert mul(A2,Ao)==sc(Ao,4)
    Pi={2:sc(add(A2,Ao,2),Fr(1,8)),-2:sc(add(A2,Ao,-2),Fr(1,8)),0:add(Id,A2,Fr(-1,4))}
    def inv(m,X):
        r=[[Fr(0)]*n for _ in range(n)]
        for a in Pi:
            for b in Pi:
                if a-b!=m:r=add(r,mul(mul(Pi[a],X),Pi[b]),Fr(1,m-a+b))
        return r
    for p in (Fr(1,3),Fr(2,5),Fr(1,2),Fr(3,5),Fr(5,7),Fr(8,9),Fr(1)):
        k=[None]+[(1+p)*sum(p**i for i in range(m)) for m in range(1,5)]
        P1_=inv(1,sc(S,k[1]));r2=add(sc(S,k[2]),mul(S,P1_),k[1]);N2=add(mul(mul(Pi[2],r2),Pi[0]),mul(mul(Pi[0],r2),Pi[-2]))
        P2_=inv(2,r2);r3=add(add(add(sc(S,k[3]),mul(S,P1_),k[2]),mul(S,P2_),k[1]),mul(P1_,N2),-1);P3_=inv(3,r3)
        r4=add(add(add(add(sc(S,k[4]),mul(S,P1_),k[3]),mul(S,P2_),k[2]),mul(S,P3_),k[1]),mul(P2_,N2),-1);N4=mul(mul(Pi[2],r4),Pi[-2])
        if any(v for r in N2+N4 for v in r):return False
    return True
LEDGE=((.25,.45,.07),(.45,.5,.055),(.5,.63,.04),(.63,.7,.055),(.7,1.,.075))
def claim1(E):
    G=np.array(E['good']);ok=kepler_exact();say("  l=0: N2=N4=0 in exact arithmetic:",ok)
    assert Fraction(3475,10000)<(1-Fraction(4842,10000))/(1+Fraction(4842,10000)) and Fraction(4842,10000)**2>Fraction(15,64)
    # copy 1 is used only at points x<=1/sqrt3, copy 0 only at points x>=1/sqrt3 (the boxes may stick out by rounding)
    D=DOM_away(np.linspace(.3,X0-.01,29),np.linspace(0,.08,9)),DOM_away(np.linspace(X0+.01,.9,33),np.linspace(0,.08,9)),DOM_near(.0101,2,np.linspace(0,.08,9));dom=D[0]>.44 and D[1]>.44 and D[2]<-43;say("  dominance: minima %.4f %.4f, largest derivative near x0 %.2f:"%D,dom)
    bad=0
    for y in sorted(set(G[:,6])):
        for c in (0,1):
            B=G[(G[:,6]==y)&(G[:,7]==c)]
            for a in range(0,len(B),64):bad+=int((~edge_prove(*B[a:a+64,:6].T,y,EDGE_N[y],c)[0]).sum())
    N=np.array(E['neg']);nb=int((~negdet(*N.T)).sum());X=[]
    for xa,xb in ((.25,.32),(.86,1.)):
        x=np.linspace(xa,xb,13);l=np.linspace(0,.075,5);i,j=[v.ravel() for v in np.meshgrid(range(12),range(4),indexing='ij')];q=np.stack([x[i],x[i+1],l[j],l[j+1]],1);nb+=int((~negdet(*q.T)).sum());X.append(q)
    # each copy alone, together with the boxes det R<0, covers its own side up to and including a float slab [XL,XU] with 3 XL^2<1<3 XU^2
    XL,XU=G[G[:,7]==0][:,0].min(),G[G[:,7]==1][:,1].max();slab=3*Fraction(float(XL))**2<1<3*Fraction(float(XU))**2
    M1=G[:,7]==1;hi=lambda b:b[:,1]<=X0+2e-15;lo=lambda b:b[:,0]>=X0-2e-15;side=hi(G[M1]).all() and lo(G[~M1]).all()
    C=np.concatenate([G[:,:6]]+[np.concatenate([q,np.full((len(q),1),.3),np.ones((len(q),1))],1) for q in [N]+X]);cov=all(covered((a,b,0.,l,.3475,1.),C) for a,b,l in LEDGE)
    one=np.concatenate([M1,np.ones(len(C)-len(G),bool)]);zero=np.concatenate([~M1,np.ones(len(C)-len(G),bool)])
    sep=bool(slab)and all(covered((a,min(b,XU),0.,l,.3475,1.),C[one]) for a,b,l in LEDGE if a<XU)and all(covered((max(a,XL),b,0.,l,.3475,1.),C[zero]) for a,b,l in LEDGE if b>XL)
    sw=covered((XL,XU,0.,.04,.3475,1.),C[one])and covered((XL,XU,0.,.04,.3475,1.),C[zero]);bad1=covered((XL,.6,0.,.04,.3475,1.),C[one])
    drop=covered((*LEDGE[2][:2],0.,.04,.3475,1.),np.delete(C,np.argmax((C[:,0]<=.6)&(C[:,1]>=.6)&(C[:,2]<=.02)&(C[:,3]>=.02)&(C[:,4]<=.5)&(C[:,5]>=.5)),0))
    say("  edge boxes %d, failed %d, det R<0 boxes failed %d, sides %s, coverage %s, coverage with one box removed %s"%(len(G),bad,nb,side,cov,drop));say("  copy 1 alone covers x<=1/sqrt3, copy 0 alone covers x>=1/sqrt3: %s, both cover the slab [%r,%r] around 1/sqrt3: %s, copy 1 alone up to x=0.6: %s"%(sep,float(XL),float(XU),sw,bad1))
    return ok and dom and bad==0 and nb==0 and side and cov and sep and sw and not drop and not bad1

# ---------------------------------------------------------------- claims 2 and 3
def claim2(cert):
    ok=True;tot=0;us=[];STAT.update(leaves=0,below=0,slack=SLK);again=0
    for r in cert['rings']:
        t=time.time();ring=make_ring(r);good=ring.ok;us.append((r['ua'],r['ub']));B=r['boxes'];gr={};nl=0;bad=0
        for i,b in enumerate(B):gr.setdefault((b[4],b[5]),[]).append(i)
        for (k,ip),ids in sorted(gr.items()):
            for a in range(0,len(ids),12):
                J_=ids[a:a+12];g,n=cone_ok(ring,[wide(B[i][:4]) for i in J_],k,cert['pars'][ip],[tree(r['trees'][i]) for i in J_]);nl+=n
                for i in np.array(J_)[~g]:again+=1;bad+=int(not cone_retry(ring,wide(B[i][:4]),k,cert['pars'][ip]))      # stored tree not fine enough on this machine: bisect further
        say("  ring %.4f<=u<=%.4f: %d phase cells, tables %s, %d boxes, %d leaves, failed boxes %d"%(r['ua'],r['ub'],ring.n,good,len(B),nl,bad));ok&=good and bad==0;tot+=nl
    us.sort();chain=us[0][0]==0 and all(a[1]==b[0] for a,b in zip(us,us[1:])) and Fraction(us[-1][1])**3>Fraction(15,64);say("  rings cover 0<1-e^2<=15/64:",chain,"total leaves",tot)
    say("  rounding allowance: %d of %d leaves pass even with the allowance times %d. smallest factor tolerated by the other %d leaves: %.1f. boxes bisected again: %d"%(STAT['leaves']-STAT['below'],STAT['leaves'],SLK,STAT['below'],STAT['slack'],again));return ok and chain and STAT['slack']>=SMIN
def claim3(cert):
    N=sorted({tuple(b) for r in cert['rings'] for b in r['neg']});ng=negboxes(N);ok=bool(ng.all());I=lambda b:(canon(b[0],'x'),canon(b[1],'x'),canon(b[2],'t'),canon(b[3],'t'));ctl=False
    for r in cert['rings']:
        C=np.array([I(b) for b in r['boxes']]+[I(b) for b in r['neg']],dtype=np.int64);c=all(covered(I(g),C) for g in MAIN);ok&=c;ctl|=covered(I(MAIN[0]),C[1:])
    say("  det R<0 boxes %d, failed %d, rectangles covered in every ring:"%(len(N),int((~ng).sum())),ok,", covered with one box removed:",ctl);return ok and not ctl
def claim4():
    """area of the exceptional set, bounded from above by cells on which det R<0 is not certified"""
    nx,nt=768,560;X=np.linspace(.25,1,nx+1);T=np.linspace(.86,1,nt+1);area=0.;lo=[9,-9]
    i,j=[v.ravel() for v in np.meshgrid(range(nx),range(nt),indexing='ij')];led=np.array([min(l for a,b,l in LEDGE if X[q+1]>=a-1e-12 and X[q]<=b+1e-12) for q in range(nx)])
    k=(1-T[j]>led[i])&~((X[i]>=.5-1e-12)&(X[i+1]<=.65625+1e-12)&(T[j+1]<=.92+1e-12));i,j=i[k],j[k];g=negdet_iv(X[i]-1e-14,X[i+1]+1e-14,T[j]-1e-14,T[j+1]+1e-14);n=int((~g).sum());i,j=i[~g],j[~g]
    a=n*(.75/nx)*(.14/nt);fr=a/3**.5;say("  exceptional set: %d of %d cells, area at most %.6f, fraction of the shape rectangle %.6f, x in [%.4f,%.4f], t in [%.4f,%.4f]"%(n,nx*nt,a,fr,X[i.min()],X[i.max()+1],T[j.min()],T[j.max()+1]))
    pad=1e-14;xi,ta=IV(X[i]-pad,X[i+1]+pad),IV(T[j]-pad,T[j+1]+pad);g_=geom(xi,ta,isqrt,K3);mi=g_[4]/(1.-ta);nu_=g_[5];say("  masses on it, wing mass one: inner mass in [%.4f,%.4f], outer mass in [%.4f,%.4f]"%(mi.lo.min(),mi.hi.max(),nu_.lo.min(),nu_.hi.max()))
    if not(mi.lo.min()>=MLO and mi.hi.max()<=MHI and nu_.lo.min()>=NLO and nu_.hi.max()<=NHI):return False
    return a*(1+1e-9)<AREA and fr*(1+1e-9)<FRAC and X[i.min()]>=XLO and X[i.max()+1]<=XHI and T[j.max()+1]<=.961
# ---------------------------------------------------------------- claim 5: the model and the enclosures
def masses(x,t):
    k=3**.5;r=(1+x*x)**.5;b=k+t*(x+r-k);h=(1+b*b)**.5;d=b-x;return b,2*b*d*d*(1/8-h**-3)/(1-d**3/r**3),2*x*d*d*(r**-3-1/8)/(1-d**3/h**3)
def full16(x,t,e):
    """monodromy of the 16 dimensional planar Newtonian variational equations along the homographic orbit, no reduction"""
    b,m,n=masses(x,t);M_=np.array([m,n,1,1.]);q=np.array([[x,0],[b,0],[0,1],[0,-1.]]);q=q-(M_[:,None]*q).sum(0)/M_.sum()
    a=np.array([sum(M_[j]*(q[j]-q[i])/np.linalg.norm(q[j]-q[i])**3 for j in range(4) if j!=i) for i in range(4)]);lam=-(a*q).sum()/(q*q).sum();res=abs(a+lam*q).max();q=q*lam**(1/3)
    def rhs(s,Y):
        z=Y[:2];w=Y[2:4];U_=Y[4:].reshape(16,16);r=np.hypot(*z);P=q@np.array([[z[0],-z[1]],[z[1],z[0]]]).T;G=np.zeros((8,8))
        for i in range(4):
            for j in range(4):
                if i!=j:D=P[j]-P[i];n_=np.linalg.norm(D);B=M_[j]*(np.eye(2)/n_**3-3*np.outer(D,D)/n_**5);G[2*i:2*i+2,2*j:2*j+2]+=B;G[2*i:2*i+2,2*i:2*i+2]-=B
        return np.concatenate([w,-z/r**3,np.concatenate([U_[8:],G@U_[:8]]).ravel()])*r
    s=solve_ivp(rhs,(0,2*np.pi),np.concatenate([[1-e,0,0,((1+e)/(1-e))**.5],np.eye(16).ravel()]),method='DOP853',rtol=1e-11,atol=1e-11);return np.linalg.eigvals(s.y[4:,-1].reshape(16,16)),res
def red8(R,e):
    J_=np.kron(np.array([[0,-1.],[1,0]]),np.eye(2));f=lambda th,Y:(lambda V:np.concatenate([V[4:],R@V[:4]/(1+e*np.cos(th))-2*J_@V[4:]]).ravel())(Y.reshape(8,8))
    return np.linalg.eigvals(solve_ivp(f,(0,2*np.pi),np.eye(8).ravel(),method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1].reshape(8,8))
def mpR(x,t):return Rq(x,t,mpmath.sqrt,mpmath.sqrt(3))
def frob(x,l,p,y0):
    """X=T/l at y0 with mpmath: Frobenius series of the 8 dimensional system in the coordinates of (1), then the change to the frame of section 5.2. shares no code with run()"""
    f=mpmath.mpf;A,B=mpR(x,1-l);O=lambda n,m:np.array([[f(0)]*m for _ in range(n)],dtype=object);A,B=[np.array([[f(v) for v in r] for r in Q],dtype=object) for Q in (A,B)];I4=O(4,4);Z=O(4,4);R=O(4,4)
    for i in range(4):I4[i,i]=f(1);Z[i,(i+2)%4]=f(1)
    R[:2,:2]=A;R[2:,2:]=B;S=O(8,8);S[4:,:4]=R;Ao=O(8,8);Ao[:4,4:]=I4;Ao[4:,4:]=2*Z
    U=O(8,8);dg=[f(0)]*4+[f(2)]*2+[f(-2)]*2                       # eigenvectors: (q,0), (q,2q) with Zq=q, (q,-2q) with Zq=-q
    for i in range(4):U[i,i]=f(1)
    for m in (0,1):
        for c,sg in ((4+m,1),(6+m,-1)):
            for a,v in ((m,1),(m+2,sg)):U[a,c]=f(v);U[a+4,c]=f(2*sg*v)
    minv=lambda M_:np.array((mpmath.matrix(M_.tolist())**-1).tolist(),dtype=object).reshape(M_.shape);Ui=minv(U);S=Ui.dot(S).dot(U);P=O(8,8)
    for i in range(8):P[i,i]=f(1)
    V=P.copy();W=P.copy();hist=[P];Ps=P.copy();yp=f(1);N={};J_=int(40/(1-float(y0)))
    for j in range(1,J_):
        r=(1+p)*S.dot(W)
        for m in N:
            if j>=m:r=r-hist[j-m].dot(N[m])
        Pj=O(8,8);res=O(8,8)
        for a in range(8):
            for b in range(8):
                q=j-dg[a]+dg[b]
                if q==0:res[a,b]=r[a,b]
                else:Pj[a,b]=r[a,b]/q
        if j in (2,4):N[j]=res
        hist.append(Pj);V=V+Pj;W=p*W+V;yp*=y0;Ps=Ps+Pj*yp
    L=Ps.dot(N[2]*y0**2+N[4]*y0**4).dot(minv(Ps));L=U.dot(L).dot(Ui)
    # frame: inner product g with gA, gB symmetric, unit eigenvectors, signs as in section 5.2
    c1,c2=[(Q[0,1],Q[1,1]-Q[0,0],-Q[1,0]) for Q in (A,B)];g=[c1[1]*c2[2]-c1[2]*c2[1],c1[2]*c2[0]-c1[0]*c2[2],c1[0]*c2[1]-c1[1]*c2[0]];sg=1 if g[0]>0 else -1;g=[v*sg for v in g];ip=lambda u,v:g[0]*u[0]*v[0]+g[1]*(u[0]*v[1]+u[1]*v[0])+g[2]*u[1]*v[1]
    def eig(Q):
        t=Q[0,0]+Q[1,1];d=mpmath.sqrt(t*t-4*(Q[0,0]*Q[1,1]-Q[0,1]*Q[1,0]));o=[]
        for m in ((t-d)/2,(t+d)/2):v=(Q[0,1],m-Q[0,0]) if abs(m-Q[0,0])>abs(m-Q[1,1]) else (m-Q[1,1],Q[1,0]);n=mpmath.sqrt(ip(v,v));o.append((v[0]/n,v[1]/n))
        return o
    e2,e1=eig(A);f1,f2=eig(B);fl=lambda v,s_:(v[0]*s_,v[1]*s_);sn=lambda v:1 if v>0 else -1;f1=fl(f1,sn(ip(e1,f1)));e2=fl(e2,sn(ip(e2,f1)));f2=fl(f2,sn(ip(e1,f2)));T=O(4,4);h=1/mpmath.sqrt(2)
    for a in (0,1):T[a]=[h*e1[a],h*e1[a],-h*e2[a],h*e2[a]];T[a+2]=[h*f1[a],-h*f1[a],h*f2[a],h*f2[a]]
    Ti=minv(T);b_=lambda i,j:Ti.dot(L[4*i:4*i+4,4*j:4*j+4]).dot(T)/l;Zw=Ti.dot(Z).dot(T);l11,l12,l21,l22=b_(0,0),b_(0,1),b_(1,0),b_(1,1)
    return [l12,-l11-2*l12.dot(Zw),l22,-l21-2*l22.dot(Zw)],Ti.dot(R).dot(T)
def series_test(cert,rng):
    f=mpmath.mpf;G=np.array(cert['edge']['good']);ok=True;w=0;ra=0
    for y in sorted(set(G[:,6])):
        B=G[(G[:,6]==y)&(G[:,4]<.85)];B=B if len(B) else G[G[:,6]==y];b=B[int(rng.integers(len(B)))];xi=[float(v) for v in rng.uniform(-1,1,3)];xi[1]=abs(xi[1]);q=[np.array([v]) for v in b[:6]];cp=int(b[7])
        r=run(*q,y,EDGE_N[y]);pt=[(f(float(b[2*i]))+f(float(b[2*i+1])))/2+(f(float(b[2*i+1]))-f(float(b[2*i])))/2*f(v) for i,v in enumerate(xi)];X,H=frob(*pt,f(float(y)));hv=r['HT']
        for T_,o in list(zip(r['X'],X))+[(hv,H)]:
            mons=MON[:len(T_.c)]
            for i in range(4):
                for j in range(4):
                    v=sum(f(float(T_.c[m][0,i,j]))*f(xi[0])**k[0]*f(xi[1])**k[1]*f(xi[2])**k[2] for m,k in enumerate(mons));d=abs(v-o[i,j]);R_=f(float(T_.R[0,i,j]));ok&=bool(d<=R_+f(10)**-40);w=max(w,float(d/R_)) if R_>1e-13 else w
        g,inf=edge_prove(*q,y,EDGE_N[y],cp);D=slice(2*cp,2*cp+2);x,l,p=[float(v) for v in pt];e=2*p**.5/(1+p);tM=red8(Rmat(x,1-l),e).sum().real-8
        lb=4*np.pi**2*(1+p)/(1-p)*l*(1-inf['q'][0])*float(np.trace(H[D,D].dot(X[0][D,D])));ok&=bool(g[0]) and lb<=tM*(1+1e-6);ra=max(ra,lb/tM)
    return ok,w,ra
def claim5(cert):
    rng=np.random.default_rng(7);ok=True;worst=0;small=9e9
    for i in range(4):
        x,t,e=rng.uniform(.3,.95),rng.uniform(.05,.95),rng.uniform(.876,.93);F_,res=full16(x,t,e);g=red8(Rmat(x,t),e);used=[]
        for v in sorted(g,key=lambda v:-abs(v)):
            j=min((j for j in range(16) if j not in used),key=lambda j:abs(F_[j]-v));used.append(j);worst=max(worst,abs(F_[j]-v)/max(1,abs(v)))
        small=min(small,abs(g).max());ok&=res<1e-12
    ok&=worst<1e-5;say("  full 16 dimensional monodromy against the reduced system: largest mismatch %.1e, smallest leading modulus %.3g"%(worst,small))
    # enclosures against 50 digit arithmetic
    mp=mpmath.mp;mp.dps=50;f=mpmath.mpf;w=0
    for v in list(rng.uniform(0,6.4,60))+[0.,1e-300,1e-9,np.pi/2,np.pi,2*np.pi]:
        for odd,fn in ((False,mpmath.cos),(True,mpmath.sin)):q=icos(IV(np.array([v])),odd);z=fn(f(float(v)));ok&=bool(f(float(q.lo[0]))<=z<=f(float(q.hi[0])))
    for v in 10**rng.uniform(-290,290,60):q=IV(np.array([v])).sqrt();z=mpmath.sqrt(f(float(v)));ok&=bool(f(float(q.lo[0]))<=z<=f(float(q.hi[0])));q=IV(np.array([v])).inv();ok&=bool(f(float(q.lo[0]))<=1/f(float(v))<=f(float(q.hi[0])))
    ok&=bool(f(float(K3.lo))<=mpmath.sqrt(3)<=f(float(K3.hi)))
    for _ in range(6):
        x0,t0=rng.uniform(.25,.95),rng.uniform(0,.9);b=(x0,x0+.03,t0,t0+.05);mon,C,Er=Rpoly(*b,deg=3)
        for _ in range(5):
            xi,ta=rng.uniform(-1,1,2);X_,T_=[(f(float(b[2*q]))+f(float(b[2*q+1])))/2+(f(float(b[2*q+1]))-f(float(b[2*q])))/2*f(float(v)) for q,v in enumerate((xi,ta))];o=mpR(X_,T_)
            for s in (0,1):
                for i in (0,1):
                    for j in (0,1):d=abs(o[s][i][j]-sum(f(float(c[2*s+i,2*s+j]))*f(float(xi))**a_*f(float(ta))**b_ for (a_,b_),c in zip(mon,C)));ok&=bool(d<=f(float(Er[2*s+i,2*s+j])));w=max(w,float(d/f(float(Er[2*s+i,2*s+j]))))
    say("  R enclosures: largest error/bound %.3f"%w,ok);w=0
    for r in cert['rings']:
        g=make_ring(r);hz=0
        for _ in range(30):
            j=int(rng.integers(g.n));sg,z=[f(float(v)) for v in rng.uniform(-1,1,2)];u=f(g.ub)*f(10)**f(float(rng.uniform(-8,0))) if g.inner else f(g.um)+f(g.uw)*z
            p0,D=f(float(g.phi[j])),f(float(g.phi[j+1]))-f(float(g.phi[j]));ph=p0+D*(1+sg)/2;c,s=mpmath.cos(ph),mpmath.sin(ph);F_=u**3;lo_,hi_=f(0),f(3)
            Fv=lambda q:(lambda r_,h_:(r_*r_*(2-r_*r_-h_*h_)) if r_>0 and 2-r_*r_-h_*h_>0 else f(-1))(f(7)/10+q*c,-q*s)
            for _ in range(170):
                m_=(lo_+hi_)/2
                if Fv(m_)>F_:lo_=m_
                else:hi_=m_
            r_,h_=f(7)/10+lo_*c,-lo_*s;tv=(((-(1-r_*r_-h_*h_/2))*c-r_*h_/2*s)/lo_/D,r_,3*h_*h_/16-f(1)/4-3*r_*r_/4)
            if g.inner:                                          # here the table variable is the primary variable divided by its value on the outer edge
                p_=[sum(f(float(g.pc[i_,q,j]))*sg**i_ for i_ in range(g.pc.shape[0])) for q in (0,1)];z=((r_ if g.left[j] else 2-r_*r_-h_*h_)-p_[0])/p_[1];ok&=bool(abs(z)<=1+f(10)**-11)
            for q in range(3):
                p_=sum(f(float(g.C[i_,j_,j,q]))*sg**i_*z**j_ for i_ in range(g.ds+1) for j_ in range(g.dz+1));d=abs(p_-tv[q]);ok&=bool(d<=f(float(g.err[j,q])));w=max(w,float(d/f(float(g.err[j,q]))))
    say("  orbit table enclosures, all seven rings: largest error/bound %.3f"%w,ok);o,w,lowr=series_test(cert,rng);say("  edge series at y0 against 50 digit Frobenius series: largest error/bound %.3f, largest (lower bound of tr M-8)/(integrated value) %.3f"%(w,lowr),o);mp.dps=15;return bool(ok and o)
def claim6(cert):
    """negative controls: the test must reject wrong input"""
    r=cert['rings'][3];ring=make_ring(r);i=next(i for i,b in enumerate(r['boxes']) if b[4]==2 and .5<b[0]<.8 and .3<b[2]<.7);b=r['boxes'][i];bx=[wide(b[:4])];tr_=[tree(r['trees'][i])];par=cert['pars'][b[5]]
    a=cone_ok(ring,bx,b[4],par,tr_)[0][0];Rp=Rpoly(*bx[0],deg=3);sh=Rpoly(bx[0][0],bx[0][1],bx[0][2]+.25,bx[0][3]+.25,deg=3);wr=cone_ok(ring,bx,b[4],par,tr_,[sh])[0][0]
    K=np.zeros_like(Rp[1]);K[0]=np.diag([3.,0,3.,0]);kep=cone_ok(ring,bx,b[4],par,tr_,[(Rp[0],K,np.zeros((4,4)))])[0][0]      # Kepler block: all multipliers have modulus one
    c=[np.array([v]) for v in (.44,.442,.02,.021,.6,.61)];e1=edge_prove(*c,.94,300,1)[0][0];e0=edge_prove(*c,.94,300,0)[0][0]
    say("  correct box %s, form of another kite %s, Kepler block %s, edge box %s, edge box with the wrong dominant copy %s"%(a,wr,kep,e1,e0));return bool(a and not wr and not kep and e1 and not e0)
if __name__=="__main__":
    cert=json.load(open('certificate.json'));names={1:"edge theorem: tr M>8 or det R<0 for 0<1-t<=ledge(x), all e in (7/8,1)",2:"cone inequality on every leaf of every box, for all levels 0<1-e^2<=15/64 (floating point with ten times the derived rounding allowance)",3:"boxes and det R<0 boxes cover the main rectangles",4:"area and mass ranges of the exceptional set",5:"model against the unreduced equations, enclosures against 50 digits (numerical tests, not part of the proof)",6:"negative controls are rejected"}
    fs={1:lambda:claim1(cert['edge']),2:lambda:claim2(cert),3:lambda:claim3(cert),4:claim4,5:lambda:claim5(cert),6:lambda:claim6(cert)};sel=[int(v) for v in sys.argv[1:]] or list(fs)
    for n in sel:
        try:RESULT[n]=bool(fs[n]())
        except Exception as ex:RESULT[n]=False;say("  exception",type(ex).__name__,ex)
        print("CLAIM %d: %s  %s"%(n,"PASS" if RESULT[n] else "FAIL",names[n]),flush=True)
    say("ALL CLAIMS PASS" if all(RESULT.values()) else "SOME CLAIM FAILED");sys.exit(0 if all(RESULT.values()) else 1)

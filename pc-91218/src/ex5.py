"""exact solution: round Y, choose pivots, solve exactly over Q(sqrt5) by CRT"""
import sys;sys.path.insert(0,sys.argv[1]);from ex4 import *
import scipy.linalg as sl
R10=10**10
def kmul(x,y): return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def objN(N,D):
    A=np.array([[int(a*D) for a,b in x] for x in N],object);B=np.array([[int(b*D) for a,b in x] for x in N],object);return A,B
def solvep(args):
    p=args;Ma,Mb,ra,rb=G_;s=next_sqrt5(p);out=[]
    for sg in (1,-1):
        q=s*sg%p;M=(np.mod(Ma,p).astype(np.int64)+np.mod(Mb,p).astype(np.int64)*q)%p;r=(np.mod(ra,p).astype(np.int64)+np.mod(rb,p).astype(np.int64)*q)%p
        rk,piv,B=rankp(np.c_[M,r],p)
        if rk!=len(M) or piv[-1]!=len(M)-1: return p,None
        out.append(B[:,-1])
    i2=pow(2,-1,p);x,y=out;return p,((x+y)%p*i2%p,(x-y)%p*(i2*pow(s,-1,p)%p)%p)
def next_sqrt5(p):   # p = 3 mod 4
    s=pow(5,(p+1)//4,p);assert s*s%p==5;return s
def isp(n):
    if n%2==0: return False
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
if __name__=='__main__':
    t0=time.time();Z,rhs,Ts=load();Ns=[r['Nf'] for r in Z['R']];QR=[np.linalg.qr(N) for N in Ns]
    Tn=[np.einsum('ka,mkl,lb->mab',N,T,N,optimize=True) for N,T in zip(Ns,Ts)]
    # max t with Y >= t*(R^-1 R^-T) i.e. orthonormal basis
    Tq=[np.einsum('ka,mkl,lb->mab',Q[0],T,Q[0],optimize=True) for Q,T in zip(QR,Ts)];t,X,inf=strictf(Tq,rhs,tol=1e-8)
    Y=[np.linalg.solve(q[1],np.linalg.solve(q[1],x).T) for q,x in zip(QR,X)];print('t %.3e'%t,inf,'%.0fs'%(time.time()-t0),flush=True)
    # columns
    cols=[];E=[]
    wts=[1,1,.02,1,1]
    for i,T in enumerate(Tn):
        k=T.shape[1];iu=np.triu_indices(k);v=T[:,iu[0],iu[1]]*np.where(iu[0]==iu[1],1,2);E.append(v*wts[i]);cols+=[(i,a,b) for a,b in zip(*iu)]
    E=np.hstack(E);d=1/np.linalg.norm(E,axis=1).clip(1e-12);d[np.linalg.norm(E,axis=1)<1e-12]=0;Es=E*d[:,None]
    r=inf['rank'];_,_,pr=sl.qr(Es.T,mode='economic',pivoting=True);rows=sorted(pr[:r]);_,Rr,pc=sl.qr(Es[rows],mode='economic',pivoting=True);J=[cols[j] for j in pc[:r]];print('pivot diag',abs(Rr[0,0]),abs(Rr[r-1,r-1]),'pivots per block',[sum(j[0]==i for j in J) for i in range(5)],flush=True)
    # exact
    Dn=[math.lcm(*[q.denominator for x in r_['N'] for y in x for q in y]) for r_ in Z['R']];NO=[objN(r_['N'],D) for r_,D in zip(Z['R'],Dn)];print('N denominators',Dn)
    DT=12960;Yi=[np.array([[int(round(v*R10)) for v in x] for x in (y+y.T)/2],object) for y in Y]
    for i,a,b in J: Yi[i][a,b]=Yi[i][b,a]=0
    nc=Z['nc'];LD=math.lcm(*[D*D for D in Dn]);print('LD',LD)
    resa=[0]*nc;resb=[0]*nc   # sum T Phi0 scaled by DT*LD*R10
    TI=[]
    for i,r_ in enumerate(Z['R']):
        A,B=NO[i];Y0=Yi[i];AY=A.dot(Y0);BY=B.dot(Y0);Pa=AY.dot(A.T)+5*BY.dot(B.T);Pb=AY.dot(B.T)+BY.dot(A.T);sc=LD//Dn[i]**2;ti={}
        for (a,b),v in r_['T'].items():
            m=(1 if a==b else 2)*sc;pa,pb=Pa[a,b]*m,Pb[a,b]*m
            for f,x in v.items(): x=int(x*DT);ti.setdefault(f,[]).append((a,b,x));resa[f]+=x*pa;resb[f]+=x*pb
        TI.append(ti)
    ta=[0]*nc;tb=[0]*nc;S=DT*LD*R10
    for f,x in Z['b'].items(): ta[f]+=int(x*S);assert (x*S).denominator==1
    for f,x in Z['a'].items(): v=x*S/8;assert v.denominator==1,v;ta[f]+=int(3*v);tb[f]+=int(v)
    ra=[ta[f]-resa[f] for f in rows];rb=[tb[f]-resb[f] for f in rows]
    # exact pivot matrix (scaled DT*LD): coefficient of Y_ab : sum_f T_f[k,l] (N_ka N_lb + N_kb N_la)
    Ma=np.zeros((r,r),object);Mb=np.zeros((r,r),object)
    byb={}
    for c,(i,a,b) in enumerate(J): byb.setdefault(i,[]).append((c,a,b))
    for i,L in byb.items():
        A,B=NO[i];sc=LD//Dn[i]**2;n=len(A);ia=[x[1] for x in L];ib=[x[2] for x in L];cc=[x[0] for x in L];half=np.array([0 if a==b else 1 for a,b in zip(ia,ib)],object)
        for q,f in enumerate(rows):
            tl=TI[i].get(f)
            if not tl: continue
            k,l,x=map(np.array,zip(*tl));x=x.astype(object)
            # full symmetric T applied: W = T N
            TT=np.zeros((n,n),object);TT[k,l]=x;TT[l,k]=x
            WA=TT.dot(A);WB=TT.dot(B);va=(A[:,ia]*WA[:,ib]+5*B[:,ia]*WB[:,ib]).sum(0);vb=(A[:,ia]*WB[:,ib]+B[:,ia]*WA[:,ib]).sum(0)
            Ma[q,cc]=va*(1+half)*sc;Mb[q,cc]=vb*(1+half)*sc
    print('exact matrix built %.0fs'%(time.time()-t0),'check',max(abs((float(Ma[a,b])+5**.5*float(Mb[a,b]))/(DT*LD)-E[rows[a],pc[b]]/wts[J[b][0]]) for a in range(0,r,37) for b in range(r)),flush=True)
    # divide rows by content
    for q in range(r):
        g=math.gcd(*[int(x) for x in Ma[q]],*[int(x) for x in Mb[q]]);
        Ma[q]//=g;Mb[q]//=g;ra[q]=Fr(ra[q],g);rb[q]=Fr(rb[q],g)
    dd=math.lcm(*[x.denominator for x in ra+rb]);ra=np.array([int(x*dd) for x in ra],object);rb=np.array([int(x*dd) for x in rb],object)
    print('max entry bits',max(int(abs(x)).bit_length() for x in list(Ma.ravel())+list(Mb.ravel())),'rhs bits',max(int(abs(x)).bit_length() for x in list(ra)+list(rb)),'dd',dd,flush=True)
    pickle.dump(dict(Ma=Ma,Mb=Mb,ra=ra,rb=rb,dd=dd,J=J,Yi=Yi,rows=rows,Y=Y,Dn=Dn,LD=LD),open('ex5a.pkl','wb'));print('%.0fs'%(time.time()-t0))

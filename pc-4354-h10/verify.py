#!/usr/bin/env python3
# Checker. Usage: python3 -I verify.py            (all claims, stored data only)
#                 python3 -I verify.py WEIGHTS    (also re-evaluates stored amplitudes from proj16x16-t0-nv4.eqx)
# Test runs may set other pass files: python3 -I verify.py --passes A B
import sys,os,csv,math,itertools,random,hashlib
from fractions import Fraction as Q
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));N=256;L=16;ER=-0.760115*N;FAIL=[]
def claim(k,ok,txt):
    print('CLAIM %d: %s  %s'%(k,'PASS' if ok else 'FAIL',txt),flush=True)
    if not ok:FAIL.append(k)
# ---------- claim 1: exact identities on a small cluster, rational arithmetic
def cluster(asym=False):
    S=6;b=set()
    for i in range(2):
        for j in range(3):s=3*i+j;b|={tuple(sorted((s,3*i+(j+1)%3))),tuple(sorted((s,3*((i+1)%2)+j)))}
    C=list(itertools.combinations(range(S),2));T={}
    for c in C:
        for p,q in list(b)+[(q,p) for p,q in b]:
            if p in c and q not in c:T[(tuple(sorted((set(c)-{p})|{q})),c)]=-(-1)**sum(min(p,q)<x<max(p,q) for x in c)
    st=[(a,c) for a in C for c in C];ix={s:k for k,s in enumerate(st)};H=[{} for _ in st]
    for (a,c),k in ix.items():
        H[k][k]=Q(8*len(set(a)&set(c)))
        for d in C:
            if (d,a) in T:H[k][ix[(d,c)]]=Q(T[(d,a)])
            if (d,c) in T:H[k][ix[(a,d)]]=Q(T[(d,c)])
    if asym:k=next(j for j in H[0] if j);H[0][k]*=2
    return H
def lemmas(H,seed):
    r=random.Random(seed);n=len(H);psi=[Q(r.choice((-1,1))*r.randint(1,40),17) for _ in range(n)];f=[Q(r.randint(-60,60),8) for _ in range(n)];F=[Q(r.randint(-9,9)) for _ in range(n)];a=Q(-3,100);Er=Q(-19,7)
    app=lambda v:[sum(x*v[j] for j,x in H[k].items())-Er*v[k] for k in range(n)]
    nn=sum(x*x for x in psi);hp=app(psi);hf=app([f[k]*psi[k] for k in range(n)]);phi=[(1+a*f[k])*psi[k] for k in range(n)]
    E=sum(x*y for x,y in zip(phi,app(phi)))/sum(x*x for x in phi)
    e=[hp[k]/psi[k] for k in range(n)];A=sum(psi[k]**2*(e[k]+2*a*f[k]*e[k]+a*a*f[k]*hf[k]/psi[k]) for k in range(n))/nn;B=sum(psi[k]**2*(1+a*f[k])**2 for k in range(n))/nn
    l2=sum(psi[k]**2*sum(x*psi[j]/psi[k]*(F[k]-F[j]) for j,x in H[k].items()) for k in range(n))/nn
    return E==A/B,l2==0
def l3(): # one amplitude goes to zero: second moment of A with one drawn neighbour against the L3 bound
    H=cluster();n=len(H);M=np.zeros((n,n))
    for k in range(n):
        for j,x in H[k].items():M[k,j]=float(x)
    w,v=np.linalg.eigh(M);rg=np.random.default_rng(0);p0=v[:,0]+0.15*rg.normal(size=n)/15;x0=int(np.argmax(np.abs(M-np.diag(np.diag(M))).sum(1)));Er=w[0]+.1;out=[]
    for eps in (1e-2,1e-4,1e-6):
        q=p0.copy();q[x0]=eps*abs(p0).max();p=q*q/(q@q);R=(M-Er*np.eye(n))*q[None]/q[:,None];e=R.sum(1);V=np.diag(R);O=R-np.diag(V);Z=np.abs(O).sum(1);a,c=-.03,2.;r=[]
        for f in (e/np.sqrt(1+(e/c)**2),e):
            A=(e+2*a*f*e)[:,None]+a*a*f[:,None]*((V*f)[:,None]+Z[:,None]*np.sign(O)*f[None]);r.append((p[:,None]*np.abs(O)/Z[:,None]*A*A).sum())
        row=np.abs(M-np.diag(np.diag(M))).sum(1).max()
        bd=3*((1+2*abs(a)*c)**2*(p@e**2)+(a*a*c*c)**2*(p@V**2)+(a*a*c*c)**2*row**2);out.append((r[0],bd,r[1]))
    return out
def check1():
    H=cluster();ok=all(lemmas(H,s)==(True,True) for s in range(5));bad=lemmas(cluster(True),0)==(False,False);t=l3()
    ok3=all(b<=c for b,c,_ in t)
    for eps,(b,c,l) in zip(('1e-2','1e-4','1e-6'),t):print('  smallest amplitude %s: second moment bounded state %.4f, L3 bound %.2f, linear state %.3e'%(eps,b,c,l))
    claim(1,ok and bad and ok3,'L1 and L2 hold exactly (rational arithmetic) on a 225-state cluster for 5 random psi and f, a non-symmetric matrix breaks both (negative control), the L3 bound holds numerically as one amplitude goes to 0. The general statements rest on proof.md')
# ---------- published series
def series():
    r=[(float(t['E_mean'])-ER,float(t['E_sqr'])-2*ER*float(t['E_mean'])+ER**2,float(t['E_sqr'])-float(t['E_mean'])**2) for t in csv.DictReader(open(os.path.join(HERE,'data','upstream_series.csv')))];r=np.array(r);return r[:,0],r[:,1],r[:,2]
def ext(E,Q2,b1,b2,bl=4):x=(b1*E+b2*Q2).reshape(-1,bl).mean(1);return x.std(ddof=1)/math.sqrt(len(x))
# ---------- stored run
def unhex(h):return np.array([int(c)>>s&1 if c.isdigit() else (ord(c)-87)>>s&1 for c in h for s in (3,2,1,0)],np.int64).reshape(2,N)
def read(fn):
    D={}
    for l in open(fn):
        t=l.split()
        if t[0]=='C':D[int(t[1])]=dict(x=unhex(t[2]),n=[])
        elif t[0]=='X':D[int(t[1])]['X']=[float(v) for v in t[2:]]
        elif t[0]=='N':D[int(t[1])]['n'].append([float(v) for v in t[2:]])
    return D
def K_(e):e=abs(e);return 1 if e<2 else 3 if e<3 else 6 if e<4 else 12 if e<6 else 20
def nn(i):a,b=divmod(i,L);return (((a+1)%L)*L+b,((a-1)%L)*L+b,a*L+(b+1)%L,a*L+(b-1)%L)
def integrity(D,rule=None):
    rule=rule or K_
    for c,d in D.items():
        x=d['x'];l0,e,V,Z,nh,npos,K,nt,na,dl=d['X']
        if list(x.sum(1))!=[112,112] or V!=8*(x[0]*x[1]).sum() or K!=rule(e) or len(d['n'])!=K or dl>1e-9:return 'chain %d header'%c
        if nh!=sum(int(x[s,i]*(1-x[s,j])) for s in (0,1) for i in range(N) for j in nn(i)):return 'chain %d hops'%c
        for sp,i,j,w,ey,Vy,Zy,ly in d['n']:
            sp,i,j=int(sp),int(i),int(j)
            if not(x[sp,i]==1 and x[sp,j]==0 and j in nn(i)):return 'chain %d neighbour'%c
            y=x.copy();y[sp,i]=0;y[sp,j]=1
            if Vy!=8*(y[0]*y[1]).sum() or abs(w)>Z or abs(math.log(abs(w))-(ly-l0))>2e-5:return 'chain %d weight'%c
    return ''
soft=lambda c:(lambda t:t/np.sqrt(1+(t/c)**2));lin=lambda t:np.asarray(t)*1.
def terms(D,F,a): # per chain A, B, e
    o=[]
    for c in sorted(D):
        d=D[c];_,e,V,Z=d['X'][:4];n=np.array(d['n']);f=float(F(e));hf=(V-ER)*f+Z*np.mean(np.sign(n[:,3])*F(n[:,4]));o.append((e+2*a*f*e+a*a*f*hf,(1+a*f)**2,e))
    return np.array(o)
def fulleloc(D): # local energies rebuilt from stored double precision amplitudes, own hop list and signs
    R={}
    for l in open(os.path.join(HERE,'data','eloc_double.txt')):
        if l[0]!='#':t=l.split();R.setdefault(int(t[0]),{})[tuple(map(int,t[1:4]))]=(int(t[4]),float(t[5]))
    mx=0
    for c,r in R.items():
        x=D[c]['x'];s0,l0=r.pop((0,-1,-1));T=Z=0.;hl=[(s,i,j) for s in(0,1) for i in range(N) if x[s,i] for j in nn(i) if not x[s,j]]
        if sorted(hl)!=sorted(r):return ' hops of chain %d'%c,9.
        for (s,i,j),(sg,l) in r.items():w=-(-1)**int(x[s,min(i,j)+1:max(i,j)].sum())*sg*s0*math.exp(l-l0);T+=w;Z+=abs(w)
        e=8*int((x[0]*x[1]).sum())+T-ER;d=e-D[c]['X'][1];mx=max(mx,abs(d));print('  chain %d: e in double precision %.6f, stored %.6f, difference %.1e, Z difference %.1e'%(c,e,D[c]['X'][1],d,Z-D[c]['X'][2+1]))
    return ('' if mx<.05 and len(R)==12 else ' local energies'),mx
def control(P,ids,F): # deviation in sigma of the zero-mean control of L2 for the function F of e
    d=np.array([[p[c]['X'][3]*np.mean(np.sign([k[3] for k in p[c]['n']])*(F(p[c]['X'][1])-F(np.array([k[4] for k in p[c]['n']])))) for c in ids] for p in P]).mean(0);return d.mean()/(d.std(ddof=1)/math.sqrt(len(d)))
def bootstrap(T,b1,b2,m1,m2,x,B=20000):
    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);b=np.mean([t[:,1] for t in T],0);g=np.random.default_rng(0);r=[]
    for _ in range(B//1000):i=g.integers(0,len(nu),(1000,len(nu)));r.append(nu[i].mean(1)/b[i].mean(1))
    r=np.concatenate(r)+x*g.normal(size=B);return (np.quantile(r,.99865)+ER)/N,((r+ER)/N>=-.7603).mean()
def estimate(T,b1,b2,m1,m2,x): # T: list of passes. The measurements of one chain are averaged first.
    nu=np.mean([t[:,0]-b1*(t[:,2]-m1)-b2*(t[:,2]**2-m2) for t in T],0);B=np.mean([t[:,1] for t in T],0);r=nu.mean()/B.mean();s=(nu-r*B).std(ddof=1)/B.mean()/math.sqrt(len(nu));return (r+ER)/N,s/N,math.hypot(s,x)/N
def up(x,k=6):return math.ceil(x*10**k-1e-9)/10**k
def main():
    arg=sys.argv[1:];pf=[os.path.join(HERE,'runs','passA.txt'),os.path.join(HERE,'runs','passB.txt')];full=True
    if arg[:1]==['--passes']:pf=arg[1:3];arg=arg[3:];full=False
    check1()
    hs=hashlib.sha256(open(os.path.join(HERE,'src','run_passAB.cpp'),'rb').read()).hexdigest();print('  sha256 of src/run_passAB.cpp, the program of passes A and B: %s, %s in log.md'%(hs[:16],'found' if hs in open(os.path.join(HERE,'log.md')).read() else 'NOT FOUND'))
    E,Q2,v=series();v=v*8192/8191;m1,m2=E.mean(),Q2.mean()
    ok=abs((m1+ER)/N+0.7601152)<5e-8 and abs(v.mean()/N-0.012872)<1e-6 and abs(v[63]/N-0.0115736)<1e-6
    claim(2,ok,'published series: E/N = %.7f, var/N = %.6f over 64 sweeps, last sweep (the public chains) %.6f, range %.4f to %.4f'%((m1+ER)/N,v.mean()/N,v[63]/N,v.min()/N,v.max()/N))
    P=[read(f) for f in pf];ids=list(range(6926,8192)) if full else sorted(P[0]);msg=[integrity(p) for p in P];same=all(sorted(p)==ids for p in P);dist=len({p[c]['x'].tobytes() for p in P for c in p})
    e=np.array([[p[c]['X'][1] for c in ids] for p in P]);n=len(ids);me=e.mean(0);z1=(me.mean()-m1)/(me.std(ddof=1)/n**.5)
    q2=(e**2).mean(0);z2=(q2.mean()-m2)/(q2.std(ddof=1)/n**.5);t4=soft(4);zz=[]
    fs=(t4,lambda t:t4(t)**2,lambda t:np.abs(t4(t)));zz=[control(P,ids,F) for F in fs];ff=(np.sign,soft(1),t4);za=[control(P,ids,F) for F in ff]
    acc=[sum(p[c]['X'][8] for c in ids)/max(1,sum(p[c]['X'][7] for c in ids)) for p in P];co=np.corrcoef(e)[0,1]
    print('  own mean energy without outside input %.6f +- %.6f, var/N %.5f, correlation of the two passes %.2f, acceptance of allowed hops %.3f and %.3f'%((me.mean()+ER)/N,me.std(ddof=1)/n**.5/N,((e-e.mean())**2).mean()/N,co,*acc))
    md='';mx=float('nan')
    if full:
        zd=[];Zs=[za];w8=[2*n]
        for fn,lo,sw in(('diag.txt',0,1),('diag2.txt',1266,3)):
            D=read(os.path.join(HERE,'runs',fn));idd=sorted(D);md+=integrity(D,lambda e:1) or ('' if idd==list(range(lo,lo+1266)) else ' chains of '+fn);z=[control([D],idd,F) for F in ff];zd.append(z);Zs.append(z);w8.append(len(idd));print('  controls for sign(e), f_1(e), f_4(e) in sigma, diagnostic run %s (%d chains, %d own sweeps): %.2f %.2f %.2f'%(fn,len(idd),sw,*z))
        print('  the same controls in the main run: %.2f %.2f %.2f, pass A %.2f %.2f %.2f, pass B %.2f %.2f %.2f'%(*za,*[control(P[:1],ids,F) for F in ff],*[control(P[1:],ids,F) for F in ff]))
        print('  joint deviation, runs weighted by the number of measurements: %.2f %.2f %.2f'%tuple(sum(math.sqrt(w)*z[k] for w,z in zip(w8,Zs))/math.sqrt(sum(w8)) for k in range(3)))
        crit=['met' if max(map(abs,z))<l else 'unresolved' if max(map(abs,z))<3 else 'FAILED' for z,l in zip(zd,(3,2))];print('  criteria fixed before the diagnostic runs (limits 3 and 2 sigma): first %s, second %s. This is reported and is not part of claim 3'%tuple(crit))
        bad,mx=fulleloc(P[1]);md+=bad
    ok=md=='' and mx<.05 and same and dist==2*n and msg==['','']and max(abs(z1),abs(z2),*map(abs,zz))<4
    claim(3,ok,'%d chains, 2 measurements each, %d distinct configurations, counts, hops and weights of the stored lines are consistent. Deviations in sigma: own mean energy against published %.2f, second moment %.2f, zero-mean controls of L2 %.2f %.2f %.2f (limit 4), largest deviation of 12 local energies from their double precision values %.4f in units of t (limit 0.05) %s'%(n,dist,z1,z2,*zz,mx,''.join(msg)+md))
    T=[terms(p,soft(8),-.03) for p in P]
    x1=ext(E,Q2,1.0263,0);r=estimate(T,1.0263,0,m1,m2,x1);bnd=r[0]+3*r[2]
    neg=estimate([terms(p,soft(8),.03) for p in P],1.0263,0,m1,m2,x1);nb=neg[0]+3*neg[2]
    def sym(D,F,a): # neighbour term in the symmetric form -(1/2) Z sign(w) (f(x)-f(y))^2 + f(x)^2 e(x), same mean under psi^2
        o=[]
        for c in sorted(D):
            _,e,V,Z=D[c]['X'][:4];n=np.array(D[c]['n']);f=float(F(e));o.append((e+2*a*f*e+a*a*(f*f*e-.5*Z*np.mean(np.sign(n[:,3])*(f-F(n[:,4]))**2)),(1+a*f)**2,e))
        return np.array(o)
    y=estimate([sym(p,soft(8),-.03) for p in P],1.0263,0,m1,m2,x1);print('  primary with the symmetric form of the neighbour term (computed after the run): %.6f +- %.6f, E + 3 sigma = %.6f'%(y[0],up(y[2]),up(y[0]+3*y[2])))
    if full:print('  drift with own sweeps: '+', '.join('%s %d: log|psi| %.2f +- %.2f, E(psi)/N %.6f +- %.6f'%(nm,sw,h[:,0].mean(),h[:,0].std()/n**.5,(h[:,1].mean()+ER)/N,h[:,1].std()/n**.5/N) for nm,sw,h in [(nm,sw,np.array([d['X'][:2] for d in D_.values()])) for nm,sw,D_ in (('diag',1,read(os.path.join(HERE,'runs','diag.txt'))),('diag2',3,read(os.path.join(HERE,'runs','diag2.txt'))),('pass A',3,P[0]),('pass B',4,P[1]))]))
    claim(4,up(bnd)<-.7603 and nb>-.7603,'PRIMARY, with the published mean energy of psi as input: E/N = %.6f +- %.6f (run %.6f), E + 3 sigma = %.6f, target -0.7603 (bound of #9755 from its own samples alone: -0.7603447). Negative control a = +0.03: %.6f, not below'%(r[0],up(r[2]),up(r[1]),up(bnd),nb))
    x2=ext(E,Q2,1.0064,-.02667);s=estimate(T,1.0064,-.02667,m1,m2,x2);b2=s[0]+3*s[2]
    claim(5,up(b2)<-.7604,'SECOND, with the published mean and second moment as input: E/N = %.6f +- %.6f (run %.6f), E + 3 sigma = %.6f, target -0.7604'%(s[0],up(s[2]),up(s[1]),up(b2)))
    # The outside samples include the start configurations of the run, so the two errors can be correlated. The estimate allows k = 3 correlated published sweeps per chain.
    for nm,q,xx,c1,c2 in (('primary',r,x1,1.0263,0),('second',s,x2,1.0064,-.02667)):
        ee=np.concatenate([t[:,2] for t in T]);o=(c1*ee+c2*ee**2).std();sr=q[1]*N*math.sqrt(len(T[0]));cv=2*3*sr*o/(64*8192)
        print('  correlation of the run with the outside input, %s: 2 cov at most %.1f percent of the variance for k = 3 (sd per chain %.2f, sd of the outside variable %.2f), E + 3 sigma then %.6f. Any correlation (errors added linearly): %.6f'%(nm,100*cv/(q[2]*N)**2,sr,o,up(q[0]+3*math.sqrt(q[2]**2+cv/N**2)),up(q[0]+3*(q[1]+xx/N))))
    for nm,b,x in(('primary',(1.0263,0),x1),('second',(1.0064,-.02667),x2)):q,fr=bootstrap(T,*b,m1,m2,x);print('  bootstrap %s: 99.865 percent quantile %.6f, share of resamples at or above -0.7603: %.1e'%(nm,up(q),fr))
    raw=estimate(T,0,0,m1,m2,0);print('  same state, no outside input: %.6f +- %.6f, E + 3 sigma %.6f'%(raw[0],up(raw[2]),up(raw[0]+3*raw[2])))
    for a,b in ((-.03,(.9707,-.08477)),(-.04,(.9493,-.12399))):
        TL=[terms(p,lin,a) for p in P];l=estimate(TL,b[0],b[1],m1,m2,ext(E,Q2,*b));l0=estimate(TL,0,0,m1,m2,0);print('  linear state a = %.2f: %.6f +- %.6f with both controls (E + 3 sigma %.6f), %.6f +- %.6f without outside input (E + 3 sigma %.6f)'%(a,l[0],up(l[2]),up(l[0]+3*l[2]),l0[0],up(l0[2]),up(l0[0]+3*l0[2])))
    def gain(a,F): # E(phi)-E(psi), paired, all measurements of a chain averaged first
        TT=[terms(p,F,a) for p in P];A=np.mean([t[:,0] for t in TT],0);B=np.mean([t[:,1] for t in TT],0);ee=np.mean([t[:,2] for t in TT],0);r=A.mean()/B.mean();q=(A-r*B)/B.mean()-(ee-ee.mean());return r-ee.mean(),q
    g1,q1=gain(-.03,soft(8));g2,q2_=gain(-.04,lin);se=lambda q:q.std(ddof=1)/math.sqrt(len(q))/N;xe=ext(E,Q2,1,0)/N
    for nm,g,q in(('bounded state',g1,q1),('linear state a = -0.04',g2,q2_)):l1=(m1+g+ER)/N;t=math.hypot(se(q),xe);print('  gain over psi from this run alone, %s: %.6f +- %.6f. Published E(psi) plus gain: %.6f +- %.6f, E + 3 sigma %.6f'%(nm,g/N,up(se(q)),l1,up(t),up(l1+3*t)))
    print('  paired difference, bounded state minus linear state a = -0.04: %.6f +- %.6f'%((g1-g2)/N,up(se(q1-q2_))))
    dv=(l[0]+.7607196)/math.hypot(l[2],.000125)
    claim(6,abs(dv)<3,'linear state a = -0.04, the state of #9755 up to the activation: %.6f +- %.6f here, -0.7607196 +- 0.0001250 there, difference %.2f sigma (limit 3)'%(l[0],up(l[2]),dv))
    g=lambda f:np.array([[float(x) for x in l.split(',')] for l in open(os.path.join(HERE,'data',f)).read().split()[1:]])
    d=g('activation_384.csv');d=d[:,2]-d[:,1];w=np.exp(d-d.mean());q=g('activation_pairs.csv');d4=q[:,2]-q[:,1];w4=np.exp(2*(d4-d4.mean()));sh=lambda i:((w4[i]*q[i,4]).sum()/w4[i].sum()-q[i,3].mean())/N;rg=np.random.default_rng(0);nq=len(q)
    print('  activation test (erf against tanh form, %d chains): infidelity %.1e, energy difference per site %.1e +- %.1e (%d chains)'%(len(d),1-w.mean()**2/(w*w).mean(),sh(np.arange(nq)),np.std([sh(rg.integers(0,nq,nq)) for _ in range(2000)]),nq))
    if arg:amplitudes(arg[0],P[-1],ids)
    else:print('NOTE: amplitudes were not re-evaluated. Give the path of proj16x16-t0-nv4.eqx as an argument to do so.')
    print('RESULT:','ALL CLAIMS PASS' if not FAIL else 'FAILED CLAIMS %s'%FAIL);sys.exit(1 if FAIL else 0)
def amplitudes(path,D,ids,m=6):
    sys.path.insert(0,os.path.join(HERE,'src'));import ref_amp as R
    h=hashlib.sha256(open(path,'rb').read()).hexdigest();ok=h=='b3f30b14f474b9ef3f20b30ab2d3e43631c8b3744048ea3ccb01de1980e2a73c';A=R.load(path);big=0
    for c in ids[::max(1,len(ids)//m)][:m]:
        d=D[c];x=d['x'].reshape(2,L,L);s0,l0=R.amp(A,x);sp,i,j,w=d['n'][0][:4];sp,i,j=int(sp),int(i),int(j);y=d['x'].copy();y[sp,i]=0;y[sp,j]=1
        s1,l1=R.amp(A,y.reshape(2,L,L));sg=(-1)**int(d['x'][sp,min(i,j)+1:max(i,j)].sum());w2=-sg*s0*s1*math.exp(l1-l0);dev=max(abs(l0-d['X'][0]),abs(w2/w-1));big=max(big,dev);print('  chain %d: log|psi| %.6f stored %.6f, neighbour weight %.6f stored %.6f'%(c,l0,d['X'][0],w2,w))
    L_=[l.split() for l in open(os.path.join(HERE,'data','eloc_double.txt')) if l[0]!='#'];bd=0
    for t in random.Random(1).sample(L_,6):
        c,sp,i,j,sg=map(int,t[:5]);y=D[c]['x'].copy()
        if i>=0:y[sp,i]=0;y[sp,j]=1
        s1,l1=R.amp(A,y.reshape(2,L,L));bd=max(bd,abs(l1-float(t[5])) if s1==sg else 9)
    print('  6 of the %d stored double precision amplitudes re-evaluated, largest deviation %.1e (limit 1e-7)'%(len(L_),bd));ok=ok and bd<1e-7
    print('AMPLITUDES: %s  file hash %s, largest deviation %.1e (limit 1e-3)'%('PASS' if ok and big<1e-3 else 'FAIL','matches' if h[:8]=='b3f30b14' else 'WRONG',big))
    if not(ok and big<1e-3):FAIL.append(0)
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Exact checker for the L(n,1) moduli equations and the rod signature. Run: python3 -I verify.py
Notation (proof.md): basis rescaled by diag(sqrt2,1,1), Y = 8 prod(k-z_j) (F_1-F_1^T), E1..E4 the four equations."""
import sys, os, json, random, time
from fractions import Fraction as Fr
from sympy import ring, field, QQ
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); RESULT={}; LOG=[]
def note(c,what,ok):
    RESULT.setdefault(c,[]).append(bool(ok)); print('   [%d] %-108s %s'%(c,what,'ok' if ok else 'FAILED'),flush=True)

# ---------- matrices, written once for any commutative ring (entries only added and multiplied) ----------
def mm(A,B): return [[sum((A[i][l]*B[l][j] for l in range(1,len(B))),A[i][0]*B[0][j]) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(r) for r in zip(*A)]
def build(one,x,k,r2=None,extra=None):
    """Returns N1..N4 (N_i = 8 prod(k-z_j) w_i), G = 8 prod(k-z_j) F_1 and z.
    extra: a dict that receives L^{-1}, P_j and P_j^{-1} (times 2(k-z_j)) for the additional checks.
    r2=None: rescaled basis (then N_2 carries a factor 2). r2=root of two: basis of the problem entry."""
    a,b,u,v,d,p,q,n=x; o=one-one; h=one-u*a-v*b; z=[o,h,h+d]
    if r2 is None: s,us,vs,Ci=2*one,u,v,[-2*one,one,-one]
    else: s,us,vs,Ci=r2,u*r2/2,v*r2/2,[-one,one,-one]
    I=[[one,o,o],[o,one,o],[o,o,one]]; L4=[[one,o,o],[o,o,one],[o,one,o]]
    L=[I,[[-us,-vs,one],[one,o,o],[o,one,o]],[[one,o,o],[o,one,o],[o,-n,one]],L4]
    Li=[I,[[o,one,o],[o,o,one],[one,us,vs]],[[one,o,o],[o,one,o],[o,n,one]],L4]
    c2=(2*a,2*b) if r2 is None else (2*r2*a,2*r2*b)
    B=lambda X,Y:(s*X,2*Y)
    c={(0,0):B(v-p,-v*a-q),(0,1):(o,o),(1,1):c2,(1,2):(o,o),(2,2):B(p,q),(2,3):B(-u+n*p,u*b-n*d-n*n*q)}
    def X(i,j):  X_,Y_=c[(j,i)]; return mm(mm(L[i],[[-one,o,X_],[o,-one,Y_],[o,o,2*(k-z[j])]]),Li[i])
    def Xi(i,j): X_,Y_=c[(j,i)]; f=2*(k-z[j]); return mm(mm(L[i],[[-f,o,X_],[o,-f,Y_],[o,o,one]]),Li[i])   # f*inverse
    P=[mm(Xi(j,j),X(j+1,j)) for j in range(3)]; PI=[mm(Xi(j+1,j),X(j,j)) for j in range(3)]
    def pair(l,r): return -sum((l[0][m]*Ci[m]*r[0][m] for m in range(1,3)),l[0][0]*Ci[0]*r[0][0])
    N=[]
    for i in range(4):
        l=[Li[i][2]]; r=[Li[i][2]]
        for j in range(i-1,-1,-1): l=mm(l,PI[j])
        for j in range(i,3): r=mm(r,P[j])
        N.append(pair(l,r))
    M=mm(mm(P[0],P[1]),P[2]); G=[[-Ci[i]*M[j][i] for j in range(3)] for i in range(3)]
    if extra is not None: extra.update(Li=Li,P=P,PI=PI,Ci=Ci)
    return N,G,z
def prod(Ms):
    M=Ms[0]
    for A in Ms[1:]: M=mm(M,A)
    return M
def f4(ex):       # 8 prod(k-z_j) F_4, F_4 = -(P_1P_2P_3)^{-1} C^{-1}
    M=prod([ex['PI'][2],ex['PI'][1],ex['PI'][0]]); return [[-M[i][j]*ex['Ci'][j] for j in range(3)] for i in range(3)]
def gauges(one,x):
    """last row, first two columns of the residue of the native matrix L^{-1} F L^{-T} at the lower end of rods H and D"""
    h=one-x[2]*x[0]-x[3]*x[1]; o=one-one; out=[]
    for i,z in ((1,o),(2,h)):
        ex={}; build(one,x,z,None,ex); left=[ex['Li'][i]]+[ex['PI'][j] for j in range(i-1,-1,-1)]; right=[ex['Li'][i]]+[ex['P'][j] for j in range(i,3)]
        l,r=prod(left),prod(right); out+=[-sum((l[2][m]*ex['Ci'][m]*r[c][m] for m in range(1,3)),l[2][0]*ex['Ci'][0]*r[c][0]) for c in (0,1)]
    return out
def eqs(one,x):
    a,b,u,v,d,p,q,n=x; A=b+n*a; B0=n+b*(u-n*v); T=u-n*p
    De=(one-u*a)*(one-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-one)*q)*B0
    return [a-(u-u*b*(v-p)+(d+n*q)*T), b-(-p+(one-u*a)*(v-p)-q*T), p*De-d*(A-B0*T), q*De+B0*d*d], A,B0,T,De
def quad(fun):   # exact coefficients of a quadratic from three rational values
    y0,y1,y2=fun(Fr(0)),fun(Fr(1)),fun(Fr(-1)); return (y0,(y1-y2)/2,(y1+y2)/2-y0)
def sgn(t): return (t>0)-(t<0)
def one_sign(c,lo,hi,s):
    """exact test that c0+c1 k+c2 k^2 has sign s on the whole open interval (None = infinite end)"""
    f=lambda t:c[0]+c[1]*t+c[2]*t*t
    def at_inf(d): return sgn(c[2]) or sgn(c[1])*d or sgn(c[0])
    es=[sgn(f(lo)) if lo is not None else at_inf(-1), sgn(f(hi)) if hi is not None else at_inf(1)]
    if any(e==-s for e in es): return False
    if c[2]!=0:
        t=-c[1]/(2*c[2])
        if (lo is None or t>lo) and (hi is None or t<hi) and sgn(f(t))!=s: return False
    m=(lo+hi)/2 if lo is not None and hi is not None else hi-1 if lo is None else lo+1
    return sgn(f(m))==s
def exact_point(x):
    """x: Fractions (a,b,u,v,d,p,q,n). Returns equations, lengths, six residues in the required order, whole-rod signs, symmetry defect."""
    x=[Fr(t) for t in x]; one=Fr(1); E=eqs(one,x)[0]; h=one-x[2]*x[0]-x[3]*x[1]; d=x[4]; z=[Fr(0),h,h+d]
    C=[quad(lambda k,i=i:build(one,x,k)[0][i]/(8*(2 if i==1 else 1))) for i in range(4)]
    val=lambda i,k:C[i][0]+C[i][1]*k+C[i][2]*k*k
    den=[h*(h+d),-h*d,(h+d)*d]
    r=[val(0,z[0])/den[0],val(1,z[0])/den[0],val(1,z[1])/den[1],val(2,z[1])/den[1],val(2,z[2])/den[2],val(3,z[2])/den[2]]
    okres=[sgn(t) for t in r]==[-1,-1,1,1,-1,1]
    # prod(k-z_j) is <0 on L, >0 on H, <0 on D, >0 on R ; wanted w: +,-,+,+
    whole=[one_sign(C[0],None,z[0],-1),one_sign(C[1],z[0],z[1],-1),one_sign(C[2],z[1],z[2],-1),one_sign(C[3],z[2],None,1)]
    Y=[]
    for k in (Fr(-1),Fr(-2),Fr(-3)):
        G=build(one,x,k)[1]; Y+=[G[0][1]-G[1][0],G[0][2]-G[2][0],G[1][2]-G[2][1]]
    return dict(E=E,h=h,d=d,res=r,okres=okres,whole=whole,sym=all(t==0 for t in Y),Y=Y)

# ================= claim 1: exact relation between the four equations and the symmetry of F_1 =================
def claim1():
    R,k,a,b,u,v,d,p,q,n,r2=ring('k,a,b,u,v,d,p,q,n,r2',QQ); one=R(1); x=[a,b,u,v,d,p,q,n]
    N,G,z=build(one,x,k)
    def modr(f):  # r2^2 = 2
        o=R(0)
        for e,c in f.terms(): o+=R({e[:-1]+(e[-1]%2,):c*2**(e[-1]//2)})
        return o
    No,Go,_=build(one,x,k,r2); sc=[r2,one,one]
    note(1,'rescaled basis agrees with the basis of the problem entry (exact, sqrt2 kept as an algebraic number)',
         all(modr(sc[i]*Go[i][j]*sc[j]-G[i][j])==0 for i in range(3) for j in range(3)) and all(modr(No[i]*(2 if i==1 else 1)-N[i])==0 for i in range(4)))
    S={}
    for i,j in ((0,1),(0,2),(1,2)):
        for e,c in (G[i][j]-G[j][i]).terms(): S.setdefault((i,j,e[0]),R(0)); S[i,j,e[0]]+=R({(0,)+e[1:]:c})
    (E1,E2,E3,E4),A,B0,T,De=eqs(one,x); m=d+n*q; h=one-u*a-v*b
    E34=p*B0*d+q*(A-B0*T); beta,gam=S[0,2,0],S[1,2,1]; sig=u+(u-n*v)*m; ch=u*b-n*m
    note(1,'defect Y has exactly the seven coefficients (12)k^2,k,1  (13)k,1  (23)k,1',set(S)=={(0,1,2),(0,1,1),(0,1,0),(0,2,1),(0,2,0),(1,2,1),(1,2,0)})
    note(1,'coefficient (12)k^2 = -16 E1 and (13)k = 8 E2',S[0,1,2]==-16*E1 and S[0,2,1]==8*E2)
    note(1,'Delta*E34 = B0 d E3 + (A-B0 T) E4',De*E34==B0*d*E3+(A-B0*T)*E4)
    # modulo E1 the variable a is explicit: a = u - u b (v-p) + (d+nq) T, and T does not contain a
    aa=u-u*b*(v-p)+m*T
    def el(f):
        pw=[one]; o=R(0)
        for e,c in f.terms():
            while len(pw)<=e[1]: pw.append(pw[-1]*aa)
            o+=pw[e[1]]*R({(e[0],0)+e[2:]:c})
        return o
    note(1,'coefficient (12)k = -16 E34 modulo E1',el(S[0,1,1]+16*E34)==0)
    cert=json.load(open(os.path.join(HERE,'certificates.json'))); nm=dict(b=b,u=u,v=v,d=d,p=p,q=q,n=n)
    targets={'8E3-beta+T*gam':8*E3-beta+T*gam,'8E4-gam+sig*beta':8*E4-gam+sig*beta,'S010-2chat*beta':S[0,1,0]-2*ch*beta,
      'S120+h*gam+sig*beta':S[1,2,0]+h*gam+sig*beta,'8bE4+(d+nq)B0 beta':8*b*E4+m*B0*beta,'8bdE3-(d+nq)(A-B0T)beta':8*b*d*E3-m*(A-B0*T)*beta}
    e2,e34=el(E2),el(E34)
    def parse(s):   # sum of monomials with integer coefficients
        o=R(0)
        for t in s.replace(' - ',' + -').split(' + '):
            neg=t.startswith('-'); w=one
            for f in t.lstrip('-').split('*') if '**' not in t else t.lstrip('-').replace('**','^').split('*'):
                g=f.split('^'); w*= (nm[g[0]]**int(g[1]) if len(g)==2 else nm[f] if f in nm else R(int(f)))
            o+=-w if neg else w
        return o
    for key,t in targets.items():
        c2,c3=parse(cert[key]['E2']),parse(cert[key]['E34'])
        note(1,'certificate: %s = c*E2 + c\'*E34 (after eliminating a)'%key,el(t)==c2*e2+c3*e34)
    key='8E3-beta+T*gam'; t=el(targets[key]+beta)   # negative control: drop beta
    note(1,'negative control: the first certificate fails when beta is dropped',t!=parse(cert[key]['E2'])*e2+parse(cert[key]['E34'])*e34)
    # residue of w_3 at z_2 is Delta/(2hd); partial-fraction sums
    at=lambda f,s:f.compose(k,s)
    note(1,'residue of w_3 at z_2 equals Delta/(2 h d) for all parameters',at(N[2],h)==-4*De)
    note(1,'numerator of w_4 at z_3 minus 4bqu is divisible by d+nq (used on the exceptional branch, any b)',at(N[3],h+d)==4*b*q*u+4*(d+n*q)*(d+one-b*v))
    lead=[sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==2),R(0)) for f in N]
    note(1,'k^2 coefficients of w_i*prod: -1/2, (u^2-v^2)/4, (n^2-1)/2, 1/2',lead==[R(-4),4*(u*u-v*v),4*(n*n-one),R(4)] and all(max(e[0] for e,_ in f.terms())<=2 for f in N))
    # tt block: (F_1)_11 = 1 + 1/k + ..., (F_1)_13 = O(1/k^2)
    g11=G[0][0]; pr=8*k*(k-h)*(k-h-d); top=lambda f,j:sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==j),R(0))
    note(1,'(F_1)_11 = 1 + 1/k + O(1/k^2) (mass coefficient m=1)',top(g11-2*pr,3)==0 and top(g11-2*pr,2)==16)
    note(1,'Delta at n=0, b=0 equals (1-ua)^2 (Delta=0 is impossible, proof of Theorem 1(b))',De.compose([(n,R(0)),(b,R(0))])==(one-u*a)**2)
    g=gauges(one,x)
    note(1,'comparison: the two lower-gauge equations of rod D are -8E3=0 and -8E4=0, those of rod H are not multiples of any E_i',
         g[2]==-8*E3 and g[3]==-8*E4 and all(t.div(e)[1]!=0 for t in g[:2] for e in (E1,E2,E3,E4)))

# ================= claim 2: whole-rod signs for symmetric F_1, any rod list with one horizon =================
def claim2():
    # exact static members of the symmetric branch, n=0..5: a=b=u=v=p=0, n(n^2-1)q^2+(1+2n^2 d)q+n d^2=0
    pts=[]; found={}
    for n in range(0,6):
        for num in range(1,400):
            if len(found.setdefault(n,[]))>=6: break
            t=Fr(num,37)
            if n==0: d,q=t,Fr(0)
            elif n==1: d=t; q=-d*d/(1+2*d)
            else:       # 1+4n^2 d+4n^2 d^2 = (2 n d + t)^2
                if 4*n*(n-t)==0: continue
                d=(t*t-1)/(4*n*(n-t)); 
                if d<=0: continue
                q=(-(1+2*n*n*d)+(2*n*d+t))/(2*n*(n*n-1))
            P=exact_point([0,0,0,0,d,0,q,n])
            if P['okres']: found[n].append(P)
    pts=[P for l in found.values() for P in l]
    note(2,'%d exact static points (n=0..5): equations, symmetry, residue signs and whole-rod signs'%len(pts),
         all(len(l)==6 for l in found.values()) and all(P['sym'] and not any(P['E']) and all(P['whole']) for P in pts))
    sumrules(pts)
    sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(HERE,'src')); import multirod as mr
    rng=np.random.default_rng(7); tot=0; bad=0; worst=0.; mn=9.
    cases=[({2:(n,1)},1,3) for n in (0,1,2,3,-4)]+[c for c in mr.CASES if c[2]>3]
    kinds=set()
    for vecs,c,N in cases:
        S=mr.Rods(vecs,c,N); stat=np.zeros(S.np)
        for i in range(N-1,S.np-2,2): stat[i+1]=1
        stat[N-1+4+2*(c-1)+1]=0; got=0; t0=time.time()
        while got<25 and time.time()-t0<25:
            x=stat*rng.normal(size=S.np)*3; x[:N-1]=np.exp(.6*rng.normal(size=N-1)); x=S.newton(x,stat)
            if x is None: continue
            mar,ms,_=S.check(x)
            if mar<1e-3 or ms<=0: continue
            for _ in range(12):
                U,s,V=np.linalg.svd(S.jac(x)); nul=V[np.sum(s>1e-8*s[0]):]
                y=S.newton(x+(rng.normal(size=len(nul))@nul)*rng.choice([.05,.15,.4]))
                if y is None or (y[:N-1]<.02).any() or np.abs(y).max()>50: continue
                mar,ms,w=S.check(y)
                if mar<1e-3 or ms<=0: continue
                x=y; got+=1; tot+=1; bad+=w<=0; mn=min(mn,w); worst=max(worst,ident(mr,S,y,ms)); kinds.add((N+1,c+1))
    note(2,'%d rotating symmetric points, (rods,horizon) in %s, no sign violation (float test, smallest scaled w %.2g)'%(tot,sorted(kinds),mn),bad==0 and tot>150 and len(kinds)>=5)
    note(2,'identities of the proof hold at these points (largest error %.1e)'%worst,worst<1e-4)
    # negative control: drop the residue conditions, then symmetric points with a wrong sign inside a rod exist
    S=mr.Rods({2:(2,1)},1,3); stat=np.zeros(S.np); stat[[3,5,9]]=1; viol=0
    for _ in range(60):
        x=stat*rng.normal(size=S.np)*3; x[:2]=np.exp(.6*rng.normal(size=2)); x=S.newton(x,stat)
        if x is not None: mar,ms,w=S.check(x); viol+=(mar<0 and w<0)
    note(2,'negative control: without the residue conditions the sign test does fail (%d cases)'%viol,viol>0)
def sumrules(pts):
    """exact form of the sum rules in the proof of Theorem 2 for the lens, as polynomial identities in all parameters.
    Every correction term is linear in F_1-F_1^T or F_4-F_4^T, so it vanishes when F_1 is symmetric."""
    R,k,a,b,u,v,d,p,q,n=ring('k,a,b,u,v,d,p,q,n',QQ); one=R(1); o=R(0); x=[a,b,u,v,d,p,q,n]; ex={}
    N,G,z=build(one,x,k,None,ex); G4=f4(ex); h=z[1]; L=z[2]; r3=range(3)
    at=lambda f,s:f.compose(k,s) if f else f
    minors=lambda Z:[Z[r][s]*Z[r2][s2]-Z[r][s2]*Z[r2][s] for r in r3 for r2 in range(r) for s in r3 for s2 in range(s)]
    ev=lambda M,s:[[at(t,s) for t in r] for r in M]; deg=lambda f:max(e[0] for e,_ in f.terms())
    co=lambda f,j:sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==j),o)
    note(2,'lens, all parameters: the residues of F_1 and F_4 at the three endpoints have rank one (54 minors vanish)',all(t==0 for M in (G,G4) for s in z for t in minors(ev(M,s))))
    note(2,'negative control: at k=1, which is not an endpoint, none of the 9 minors of F_1 vanishes',all(t!=0 for t in minors(ev(G,one))))
    note(2,'lens: (F_1)_11 and (F_1)_13 have no pole at z_3, and (F_1)_13, (F_1)_31, (F_4)_12, (F_4)_21 are O(1/k^2) (rule (6) and its mirror)',
         at(G[0][0],z[2])==0 and at(G[0][2],z[2])==0 and all(deg(t)<=1 for t in (G[0][2],G[2][0],G4[0][1],G4[1][0])))
    pr=8*k*(k-h)*(k-L)
    note(2,'lens: (F_4)_11 = 1 - 1/k + O(1/k^2), so with claim 1 the mass terms in rule (7) and its mirror are exact',co(G4[0][0]-2*pr,3)==0 and co(G4[0][0]-2*pr,2)==-16)
    Li2=[ex['Li'][1][2]]; l=mm(Li2,ex['PI'][0])[0]; r=mm(mm(Li2,ex['P'][1]),ex['P'][2])[0]
    c1=sum((at(l[i],h)*at(G[i][0]-G[0][i],h) for i in r3),o); c4=sum((at(r[i],o)*at(G4[i][0]-G4[0][i],o) for i in r3),o)
    note(2,'lens: res w_2 * res (F_1)_11 at z_2 equals 1/4 plus a term linear in F_1-F_1^T (tau_c = -1/H)',at(N[1],h)*at(G[0][0],h)==64*h**2*d**2+4*d*c1 and c1!=0)
    note(2,'lens: res w_2 * res (F_4)_11 at z_1 equals 1/4 plus a term linear in F_4-F_4^T (mirror)',at(N[1],o)*at(G4[0][0],o)==64*h**2*L**2+2*c4 and c4!=0)
    H=[2*P['res'][2] for P in pts]; Hm=[-2*P['res'][1] for P in pts]
    note(2,'exact static points: H = 2res w_2 at z_2 and H_- = -2res w_2 at z_1 lie in (0,1/2], as rule (7) requires (max %s, %s)'%(max(H),max(Hm)),all(0<t<=Fr(1,2) for t in H+Hm))
def ident(mr,S,x,m):
    """error in: tau_j=0 for j>c, (y_c)_1=-1/H, sum U tau^2=1/H-2m, sum_j U_j tau_j a_j + g = 0 (rods left of the horizon)"""
    c,N=S.c,S.N; z=np.concatenate([[0.],np.cumsum(x[:N-1])]); e=1e-6
    def R1(j): 
        G=S.F1(x[None],np.array([z[j]+e,z[j]-e]))[0]; return (G[0]-G[1])*e/2
    def row(a,j):
        P,I,_=S.P(x[None],np.array([z[j]])+1e-9); l=S.L[a][1][2][None]
        for i in range(a-1,-1,-1): l=l@I[i][0,0]
        return l[0]
    up=S.w(x,z-e); wu=S.w(x,z+e); err=0.
    H=2*(wu[c][c]-up[c][c])*e/2
    err=max([err]+[np.abs(R1(j)[0]).max() for j in range(c+1,N)])
    RH=R1(c); err=max(err,abs(2*RH[0,0]-1/H))
    err=max(err,abs(2*sum(R1(j)[0,0] for j in range(c))+1/H-2*m)/(1+1/H))
    for a in range(c): err=max(err,abs(sum(row(a,j)@R1(j)[:,0] for j in range(a,c+1))))
    return err

# ================= the exceptional branch in the chart (u,n,nu,B): d+nq=0, u(u-np)=1 =================
class Ex: pass
def chart():
    K,u,n,nu,B=field('u,n,nu,B',QQ); X=Ex(); X.K=K; X.g=(u,n,nu,B); one=K(1); W=u*u; NN=n*n; w=one-W
    Q=W*nu; h=nu*w; d=(one-Q)*(W*(one-nu)/B-2)-(NN-1)*B; b=-n*B/u; a=u*nu+B/u; v=(one-nu-B)/b; p=(W-1)/(n*u); q=-d/n
    X.x=[a,b,u,v,d,p,q,n]; X.W,X.N,X.w,X.Q,X.h,X.d,X.one,X.nu,X.B=W,NN,w,Q,h,d,one,nu,B
    z=[one-one,h,h+d]; X.R={}
    for j in range(3):
        N,_,_=build(one,X.x,z[j]); den=one
        for l in range(3):
            if l!=j: den*=z[j]-z[l]
        for i in range(4): X.R[i+1,j+1]=2*N[i]/(8*(2 if i==1 else 1)*den)
    X.D=one-nu; X.e=B/(W*X.D); X.s=(one-X.e)**2; X.y=W*(NN*X.e**2-X.s); return X
def claim3(X):
    one,W,N,w,Q,h,d,nu,B,R,D,e=X.one,X.W,X.N,X.w,X.Q,X.h,X.d,X.nu,X.B,X.R,X.D,X.e
    a,b,u,v,_,p,q,n=X.x; E,A,B0,T,De=eqs(one,X.x)
    note(3,'chart: E1=E2=E3=E4=0, d+nq=0, u(u-np)=1, h+pA=0, h=1-ua-vb, Delta=n^2 nu d identically',
         all(t==0 for t in E) and d+n*q==0 and u*T==1 and h+p*A==0 and h==one-u*a-v*b and De==N*nu*d)
    L=h+d
    note(3,'2res w_1: z1 -(1-Q)(Bw+WL)/(Q w L), z3 -B(Wd+w)/(WdL), L=h+d',R[1,1]==-(one-Q)*(B*w+W*L)/(Q*w*L) and R[1,3]==-B*(W*d+w)/(W*d*L))
    note(3,'2res w_4: z1 -(Bw+WL)/(wL), z2 1/w, z3 B/L (sum 1)',R[4,1]==-(B*w+W*L)/(w*L) and R[4,2]==1/w and R[4,3]==B/L)
    note(3,'2res w_3 at z2 = n^2/w; sums of 2res are -1, (u^2-v^2)/2, n^2-1, 1',R[3,2]==N/w and [sum((R[i,j] for j in (2,3)),R[i,1]) for i in (1,2,3,4)]==[-one,(u*u-v*v)/2,N-1,one])
    note(3,'L rod: derivative at 0 of 2 w_1 prod(k-z_j) equals h+(1-Q-B)+d',-R[1,1]*(h+L)-R[1,2]*L-R[1,3]*h==h+(one-Q-B)+d)
    J=W*D*((N-1)*B*e*W+e*(one+W-2*W*Q)-(one+nu-2*Q)-d*(one-2*e*W))
    note(3,'2res w_2 at z3 = -(Wd+w) J/(2 B n^2 W d L) with J as in the proof',R[2,3]==-(W*d+w)*J/(2*B*N*W*d*L))
    note(3,'slack at e=0 is w+nu w^2 and at e=1/2 is w(1+2 nu w)/2',
         (one+nu-2*Q)-(one-Q)*W==w+nu*w*w and 2*(one+nu-2*Q)-(one+W-2*W*Q)==w*(one+2*nu*w))
    # exact random points of the branch with all six residue signs
    rnd=random.Random(5); cnt={}; bad=0
    for n in (3,-3,4,5,-7,12):
        tr_=0
        while cnt.get(n,0)<12 and tr_<20000:
            tr_+=1; uu=Fr(rnd.randint(300,999),1000)*rnd.choice([1,-1]); ee=Fr(rnd.randint(1,499),1000); DD=Fr(rnd.randint(1,1000),1000*rnd.choice([1,10,100,1000]))
            if DD>=1: continue
            x=chart_point(uu,n,ee,DD)
            if x[4]<=0 or not quick(x): continue
            P=exact_point(x); cnt[n]=cnt.get(n,0)+P['okres']
            if P['okres']: bad+=(any(P['E']) or P['sym'] or not all(P['whole']))
    note(3,'exact random branch points with six correct residues %s: equations hold, whole rods have the right sign, F_1 not symmetric'%cnt,bad==0 and all(cnt.get(n,0)>=5 for n in (3,-3,4,5,-7,12)))
def chart_point(u,n,e,D):
    W=u*u; nu=1-D; B=e*W*D; Q=W*nu; d=(1-Q)*(1-2*e)/e-(n*n-1)*B; b=-n*B/u
    return [u*nu+B/u,b,u,(1-nu-B)/b,d,(W-1)/(n*u),-d/n,n]
def quick(x):   # float prefilter for w_2 only, never used as evidence
    f=[float(t) for t in x]; h=1-f[2]*f[0]-f[3]*f[1]; return build(1.,f,0.)[0][1]<1e-9 and build(1.,f,h)[0][1]<1e-9

# ================= claim 4: where the exceptional branch is admissible =================
def claim4(X):
    one,W,N,w,Q,h,d,nu,B,R,D,e,s,y=X.one,X.W,X.N,X.w,X.Q,X.h,X.d,X.nu,X.B,X.R,X.D,X.e,X.s,X.y
    u,n=X.g[0],X.g[1]
    Phi=w*(s*e+2*w*s*(one-e)-y*(one-2*e))+D*D*w*y+D*(y*y-y*(e*(one-e)+w*(2-2*e+e*e))-s*w*w)
    note(4,'2res w_2 at z2 = -Phi/(2 e^3 n^2 W nu d)',R[2,2]==-Phi/(2*e**3*N*W*nu*d))
    U=D*y/w
    note(4,'d e = w(1-2e) - D y',d*e==w*(one-2*e)-D*y)
    note(4,'Phi/w = se - y(1-2e-U) + D^2 y - U e(1-e) + w[s(2-2e-D) - U(2-2e+e^2)], U=Dy/w',
         Phi/w==s*e-y*(one-2*e-U)+D*D*y-U*e*(one-e)+w*(s*(2-2*e-D)-U*(2-2*e+e*e)))
    K,ee,UU,DD,ww=field('e,U,D,w',QQ); o=K(1); ss=(o-ee)**2; Y0=(o-ww)*ss*ee/(o-2*ee)
    lhs=(ss*ee-Y0*(o-2*ee-UU)+DD*ww*UU-UU*ee*(o-ee)+ww*(ss*(2-2*ee-DD)-UU*(2-2*ee+ee**2)))/ww
    inv=o/ww-(o+UU*(o-2*ee)/(DD*ss*ee))   # >= 0
    note(4,'lower bound: with y=y_max, Phi/w^2 = (2-e-D)(s-U)+U^2 e/(D(1-e)) + U e^2(1-e)/(1-2e) * (nonnegative slack)',
         lhs==(2-ee-DD)*(ss-UU)+UU**2*ee/(DD*(o-ee))+UU*ee**2*(o-ee)/(o-2*ee)*inv)
    note(4,'4(1-e)^3 - 27 e^2 (1-2e) = (2-5e)^2 (1+2e)',4*(o-ee)**3-27*ee**2*(o-2*ee)==(2-5*ee)**2*(o+2*ee))
    # asymmetry: beta on the branch
    ks=[one,one+one]; Y=[]
    for k in ks: G=build(one,X.x,k)[1]; Y.append(G[0][2]-G[2][0])
    t=one-e-U; bh=w*t*(t-D*e)+D*e*(one-e)*(t*(one-w)+w*e)
    note(4,'beta = -8 D^2 W^3 w th/(B^2 n u^3), th = w t(t-De) + De(1-e)[t(1-w)+we], t=1-e-U',Y[0]==Y[1] and Y[0]==-8*D*D*W**3*w*bh/(B*B*n*u**3))
    # an explicit admissible point for every n^2 >= 9: u=39/40, e=2/5, D=1/(100 n^2)
    K,mv=field('m',QQ); o=K(1); Nn=9+mv
    def ev(f):  # f in chart field, substitute; n only through n^2 (all quantities below are even in n)
        num,den=f.numer,f.denom; uu=o*39/40; D_=o/(100*Nn); nu_=o-D_; B_=o*2/5*uu*uu*D_
        def pe(P):
            par={e_[1]%2 for e_,_ in P.terms()}; assert len(par)==1
            return sum((c*uu**e_[0]*Nn**(e_[1]//2)*(nu_**e_[2] if e_[2] else 1)*(B_**e_[3] if e_[3] else 1) for e_,c in P.terms()),K(0)),par.pop()
        (A_,i),(C_,j)=pe(num),pe(den); assert i==j; return A_/C_
    def pos(f):   # rational function of m positive for all m>=0
        cs=[[c for _,c in P.terms()] for P in (f.numer,f.denom)]; const=[P.coeff(1) for P in (f.numer,f.denom)]
        s_=[1 if c[0]>0 else -1 for c in cs]
        return all(all(t*z_>0 for t in c) for c,z_ in zip(cs,s_)) and all(t!=0 for t in const) and s_[0]==s_[1]
    want={'h':h,'d':d,'w1@z1':-R[1,1],'w2@z1':-R[2,1],'w2@z2':R[2,2],'w3@z2':R[3,2],'w3@z3':-R[3,3],'w4@z3':R[4,3]}
    st={nm:pos(ev(f)) for nm,f in want.items()}
    note(4,'u=39/40, e=2/5, D=1/(100 n^2) is admissible for every n^2=9+m, m>=0 (all coefficients of one sign): %s'%all(st.values()),all(st.values()))
    note(4,'negative control: the same family at n^2=4 violates the sign of w_2 at z2',not exact_point(chart_point(Fr(39,40),2,Fr(2,5),Fr(1,400)))['okres'])
    rng=np.random.default_rng(3); hits=0; M=2000000
    for NN_ in (1.,4.,6.7):
        u2=rng.uniform(0,1,M)**rng.choice([.1,1.,3.],M); ee=rng.uniform(0,.5,M); DD=rng.uniform(0,1,M)**rng.choice([1,4,8],M); w_=1-u2
        s_=(1-ee)**2; y_=u2*(NN_*ee**2-s_); ok=w_*(1-2*ee)>DD*y_
        ph=w_*(s_*ee+2*w_*s_*(1-ee)-y_*(1-2*ee))+DD**2*w_*y_+DD*(y_**2-y_*(ee*(1-ee)+w_*(2-2*ee+ee**2))-s_*w_**2)
        hits+=int((ok&(ph<=0)).sum())
    note(4,'float scan of 6 million points at n^2=1, 4, 6.7: Phi>0 everywhere (hits %d)'%hits,hits==0)

# ================= claim 5: counterexamples to part (i) that satisfy even the full signature conditions =================
def claim5():
    for n in (3,-3,4,5,50):
        x=chart_point(Fr(39,40),n,Fr(2,5),Fr(1,100*n*n)); P=exact_point(x)
        note(5,'n=%d: lengths, four equations, six residues, whole-rod signs exact, and F_1 != F_1^T'%n,P['h']>0 and P['d']>0 and not any(P['E']) and P['okres'] and all(P['whole']) and not P['sym'])
        if n==3: print('       (a,b,u,v,d,p,q) = (%s)'%', '.join(str(t) for t in x[:7])); print('       h = %s, residues %s'%(P['h'],['%.4g'%float(t) for t in P['res']]))
        if n==3: g=gauges(Fr(1),x); note(5,'comparison: at this point E1=...=E4=0, but the two lower-gauge equations of the horizon rod fail',g[0]!=0 and g[1]!=0 and g[2]==g[3]==0)
    x=[Fr(949943,1000000),Fr(-57,500000),Fr(19,20),Fr(-213,380),Fr(1940253,40000000),Fr(-13,380),Fr(-646751,40000000),3]; P=exact_point(x)
    note(5,'the public n=3 point of J. Brofos: equations, six residues, F_1 != F_1^T, and it also has the full signature',not any(P['E']) and P['okres'] and not P['sym'] and all(P['whole']))
    # float search for asymmetric solutions of the four equations with |n|<=2 under the residue conditions
    rng=np.random.default_rng(11); tot=0; asym=0; Hmax=0.
    for n in (0,1,-1,2,-2):
        for _ in range(4000):
            x=rng.normal(size=7)*rng.choice([.2,.5,1.]); x[4]=abs(x[4])
            for it in range(30):
                f=lambda y:np.array(eqs(1.,list(y)+[n])[0]); r=f(x)
                if not np.isfinite(r).all() or np.abs(r).max()<1e-12: break
                J=np.array([(np.array(eqs(1.,list(x+1e-20j*e_)+[n])[0])).imag for e_ in np.eye(7)]).T/1e-20
                dx=-np.linalg.pinv(J,rcond=1e-12)@r; x=x+dx*min(1,1/(1e-300+np.abs(dx).max()))
            if not np.isfinite(x).all() or np.abs(f(x)).max()>1e-11: continue
            y=list(x)+[n]; h=1-x[2]*x[0]-x[3]*x[1]; d=x[4]
            if h<1e-2 or d<1e-2 or np.abs(x).max()>30: continue
            n0,n1,n2=[build(1.,y,t)[0] for t in (0.,h,h+d)]; q1,q2,q3=h*(h+d),-h*d,(h+d)*d
            if min(-n0[0]/q1,-n0[1]/q1,n1[1]/q2,n1[2]/q2,-n2[2]/q3,n2[3]/q3)<1e-3: continue
            Hmax=max(Hmax,n1[1]/q2/8,-n0[1]/q1/8)   # doubled residue of w_2 (N_2 = 16 prod w_2)
            G=np.array(build(1.,y,-1.)[1]); tot+=1; asym+=np.abs(G-G.T).max()>1e-6*(1+np.abs(G).max())
            if tot%60==0: break
    note(5,'|n|<=2: %d admissible solutions of the four equations found by a float search, asymmetric ones: %d'%(tot,asym),tot>=100 and asym==0)
    note(5,'the same solutions: largest |2res w_2| at z_1 and z_2 is %.9f, at most 1/2 as rule (7) requires (float test)'%Hmax,Hmax<=.5+1e-9)

NAMES={1:'four equations versus symmetry: exact identities',2:'whole-rod signs when F_1 is symmetric (one horizon, any rod list)',3:'whole-rod signs on the exceptional branch',
       4:'exceptional branch: admissible points iff |n| >= 3, never symmetric',5:'part (i) true for |n|<=2, false for every |n|>=3 even with the full signature conditions'}
if __name__=='__main__':
    claim1(); claim2(); X=chart(); claim3(X); claim4(X); claim5()
    allok=True
    for c in sorted(NAMES): ok=all(RESULT[c]); allok&=ok; print('CLAIM %d: %s  %s'%(c,'PASS' if ok else 'FAIL',NAMES[c]))
    print('time %.0f s'%(time.time()-T0)); sys.exit(0 if allok else 1)

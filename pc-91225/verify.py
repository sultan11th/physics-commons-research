"""Checker for: no perfect quantum protractor for spin 4 (and the further spins with a certificate).
Run inside out/:  python3 -I verify.py      needs numpy, sympy, mpmath. Exit code 0 only if all claims pass.
Certificates are checked in integer and rational arithmetic, explicit points in interval arithmetic (50 digits). No search or optimisation is repeated here."""
import sys, os, json, gzip, copy
from math import comb, isqrt, lcm
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
HERE=os.path.dirname(os.path.abspath(__file__)); mp.mp.dps=50
ok_all=True
def claim(n,ok,text):
    global ok_all; ok_all&=bool(ok); print('CLAIM %s: %s  %s'%(n,'PASS' if ok else 'FAIL',text),flush=True)
def note(ok,text): print('   %-4s %s'%('ok' if ok else 'BAD',text),flush=True); return bool(ok)

def K(n,r,k): return sum((-1)**i*comb(k,i)*comb(n-k,r-i) for i in range(r+1))
def eigenbasis_ok(n):
    """integer identities: v_r(k)=K_r(k) sqrt(B_k) is an eigenvector of J_x with eigenvalue n/2-r and squared norm 2^n B_r,
    and J_y = D J_x D^-1 with D=diag(i^k), so the y amplitudes carry the factor (-i)^k."""
    for r in range(n+1):
        for k in range(n+1):
            a=(n-k)*K(n,r,k+1) if k<n else 0
            b=k*K(n,r,k-1) if k>0 else 0
            if a+b!=(n-2*r)*K(n,r,k): return False
        if sum(comb(n,k)*K(n,r,k)**2 for k in range(n+1))!=2**n*comb(n,r): return False
    I=(1,1j,-1,-1j)
    return all(I[k%4]*I[-(k+1)%4]==-1j for k in range(n))

# ---------------------------------------------------------------- claim 1: algebra of the written proof
def claim1():
    r=[]; q=sp.sqrt; n=8
    r.append(note(eigenbasis_ok(8),'Lemma 1: eigenvectors of J_x and J_y (integers)'))
    c=lambda a,k: K(8,a,k)*q(comb(8,k))/(16*q(comb(8,a)))
    u=sp.symbols('u0:9'); s=[u[k]+u[8-k] for k in range(4)]; d=[u[k]-u[8-k] for k in range(4)]; I=sp.I
    r7,r2,r70=q(7),q(2),q(70)
    Ex={0:(s[0]+2*r7*s[2]+r70*u[4])/16,1:(d[0]+r7*d[2])/(4*r2),2:(7*s[0]+2*r7*s[2]-r70*u[4])/(8*r7),3:(r7*d[0]-d[2])/(4*r2),4:(70*s[0]-20*r7*s[2]+6*r70*u[4])/(16*r70)}
    Ox={0:r2*(s[1]+r7*s[3])/8,1:(3*d[1]+r7*d[3])/8,2:r2*(r7*s[1]-s[3])/8,3:(r7*d[1]-3*d[3])/8,4:0}
    Ey={0:(s[0]-2*r7*s[2]+r70*u[4])/16,1:(d[0]-r7*d[2])/(4*r2),2:(7*s[0]-2*r7*s[2]-r70*u[4])/(8*r7),3:(r7*d[0]+d[2])/(4*r2),4:(70*s[0]+20*r7*s[2]+6*r70*u[4])/(16*r70)}
    Oy={0:-I*r2*(d[1]-r7*d[3])/8,1:-I*(3*s[1]-r7*s[3])/8,2:-I*r2*(r7*d[1]+d[3])/8,3:-I*(r7*s[1]+3*s[3])/8,4:0}
    good=True
    for E,O,w in ((Ex,Ox,1),(Ey,Oy,-I)):
        for a in range(5):
            for row,sg in ((a,1),(8-a,-1)):
                diff=sp.expand(sum(c(row,k)*w**k*u[k] for k in range(9))-(E[a]+sg*O[a]))
                good&=all(sp.nsimplify(sp.simplify(diff.coeff(z)))==0 for z in u)
    r.append(note(good,'Lemma 1: amplitudes r and 8-r equal E+O and E-O for x and y'))
    # Lemma 2, squares written with X_k=|s_k|^2, |d_k|^2=4-X_k, S=Re s0 s2*, D=Re d0 d2*, S'=Re s1 s3*, D'=Re d1 d3*, P_k=Re s_k
    X0,X1,X2,X3,S,D,S1,D1,P0,P2=sp.symbols('X0 X1 X2 X3 S D S1 D1 P0 P2')
    def sq(a,b,x,y,z): return a*a*x+b*b*y+2*a*b*z
    x1=sq(1,r7,4-X0,4-X2,D)/32+sq(3,r7,4-X1,4-X3,D1)/64-1; x3=sq(r7,-1,4-X0,4-X2,D)/32+sq(r7,-3,4-X1,4-X3,D1)/64-1
    y1=sq(1,-r7,4-X0,4-X2,D)/32+sq(3,-r7,X1,X3,S1)/64-1; y3=sq(r7,1,4-X0,4-X2,D)/32+sq(r7,3,X1,X3,S1)/64-1
    e4=lambda sg:(4900*X0+2800*X2+2520-sg*2800*r7*S+840*r70*P0-sg*240*q(490)*P2)/17920-1
    z=lambda e: sp.simplify(sp.expand(e))==0
    r.append(note(z(x1+x3-(8-X0-X1-X2-X3)/4) and z(y1+y3-(X1+X3-X0-X2)/4),'Lemma 2: rows 1 and 3 give X0+X2 = X1+X3 = 4'))
    r.append(note(z((e4(1)-e4(-1))+sp.Rational(5,16)*r7*(S+3*r70/35*P2)),'Lemma 2: row 4, x minus y, gives S = -(3 sqrt70/35) P2'))
    r.append(note(z((e4(1)+e4(-1)).subs(X2,4-X0)-sp.Rational(840,8960)*r70*(P0-r70*(2-X0)/28)),'Lemma 2: row 4, x plus y, gives P0 = sqrt70 (2-X0)/28'))
    a1,b1,a3,b3=sp.symbols('c1 s1 c3 s3')
    row=lambda e0,e2,o1,o3:[e0*o1,e2*o1,e0*o3,e2*o3]
    M=sp.Matrix([row(1,r7,3*b1,r7*b3),row(r7,-1,r7*b1,-3*b3),row(1,-r7,3*a1,-r7*a3),row(r7,1,r7*a1,3*a3)])
    r.append(note(z(M.det()-448*(9*a1**2*b3**2+2*a1*a3*b1*b3+9*a3**2*b1**2)),'Lemma 3: determinant 448(9 c1^2 s3^2 + 2 c1 c3 s1 s3 + 9 c3^2 s1^2)'))
    A,B=sp.symbols('A B')
    r.append(note(all(z(9*A**2+e*2*A*B+9*B**2-8*(A**2+B**2)-(A+e*B)**2) for e in (1,-1)),'Lemma 3: 9A^2 +- 2AB + 9B^2 = 8(A^2+B^2) + (A +- B)^2 > 0'))
    s0=-3*r70/35
    r.append(note(sp.simplify(s0**2-sp.Rational(18,35))==0 and s0<0 and r70*(2-sp.Rational(18,35))/28>0,'Case s_2 not 0: s0 = -3 sqrt70/35 < 0 but row 4 needs s0 > 0'))
    r.append(note(sp.Rational(70,196)<4 and r70*(2-4)/28==-r70/14,'Case s_2 = 0 (then X0 = 4): |s0| = 2 but P0^2 = 5/14 < 4. Lemma 4, d_2 = 0 (then X0 = 0): s0 = 0 but P0 = sqrt70/14'))
    return all(r)

# ---------------------------------------------------------------- certificates
OPS={'i':lambda e:e,'r':lambda e:e[...,::-1],'n':lambda e:-e,'rn':lambda e:-e[...,::-1]}
def target(d,Den=10**40):
    """F = sum over x,y and r of (d p(r)-1)^2 as exact rational multiples of square roots of integers, by monomial.
    Returns lower approximations and the total rounding slack."""
    n=d-1; B=[comb(n,k) for k in range(d)]; w=[16**i for i in range(d)]; l=lcm(*B); T={}
    kr=[[K(n,r,k) for k in range(d)] for r in range(d)]
    for a in range(d):
        for b in range(d):
            if a==b: continue
            for m in range(d):
                for q in range(d):
                    if m==q: continue
                    s=sum(kr[r][a]*kr[r][b]*kr[r][m]*kr[r][q]*(l//B[r])**2 for r in range(d))
                    e=(b-a+q-m)%4            # y part = x part times i^e
                    if e%2: 
                        if s: raise ValueError('odd term')
                        continue
                    if s and e==0:
                        key=(w[a]-w[b]+w[m]-w[q],B[a]*B[b]*B[m]*B[q]); T[key]=T.get(key,0)+2*s
    den=(l*2**n)**2; F={}
    for (k,P),s in T.items(): F[k]=F.get(k,0)+s*isqrt(P*Den*Den)
    return {k:Fr(v,den*Den) for k,v in F.items()}, Fr(sum(abs(s) for s in T.values()),den*Den)
def lower_bound(cert,tgt):
    """F = g0 - S + (sum of squares) with |S| <= l1 + slack on the torus. Returns the exact lower bound g0-l1-slack."""
    F,slack=tgt; d=cert['d']; W=np.array([16**i for i in range(d)],dtype=np.int64); allk=[];allv=[]
    for B in cert['blocks']:
        R=np.array(B['reps'],dtype=np.int64); L=np.array(B['L'],dtype=np.int64).reshape(-1,len(R))
        if not ((R.sum(1)==0).all() and np.abs(R).sum(1).max()<=4 and all(x in (1,-1) for x in B['signs'])): raise ValueError('bad block')
        if L.size and int(np.abs(L).max())**2*L.shape[0]>=2**62: raise ValueError('overflow')
        G=L.T@L                                  # exact in int64 by the test above
        for f in (('i','n') if B['charge']==1 else ('i',)):
            for h,s in zip(B['group'],B['signs']):
                e=OPS[f](OPS[h](R))@W
                for g,t in zip(B['group'],B['signs']):
                    allk.append(((OPS[f](OPS[g](R))@W)[None,:]-e[:,None]).ravel()); allv.append((s*t*G).ravel())
    if sum(len(x) for x in allv)>=2**30: raise ValueError('too many terms')   # then both sums below stay under 2^30 * 2^32
    U,inv=np.unique(np.concatenate(allk),return_inverse=True); V=np.concatenate(allv); inv=inv.ravel()
    lo=np.zeros(len(U),np.int64); hi=lo.copy(); np.add.at(lo,inv,V&((1<<30)-1)); np.add.at(hi,inv,V>>30)
    S4=4**cert['bits']; sos={int(k):Fr((int(h)<<30)+int(l),S4) for k,h,l in zip(U,hi,lo)}
    g0=F.get(0,Fr(0))-sos.get(0,Fr(0)); l1=sum((abs(F.get(k,Fr(0))-sos.get(k,Fr(0))) for k in set(F)|set(sos) if k),Fr(0))
    return g0-l1-slack
iv=mp.iv; iv.dps=50
def amplitudes(d,u,y):
    """intervals for |sum_k c(r,k) q^k u_k|, r = 0..d-1, with q = 1 (x axis) or q = -i (y axis). u is a list of (real, imaginary) intervals."""
    n=d-1; v=[]
    for k,(a,b) in enumerate(u): v.append([(a,b),(b,-a),(-a,-b),(-b,a)][k%4] if y else (a,b))      # times (-i)^k
    out=[]
    for r in range(d):
        c=[K(n,r,k)*iv.sqrt(iv.mpf(comb(n,k))/iv.mpf(2**n*comb(n,r))) for k in range(d)]
        re=sum((c[k]*v[k][0] for k in range(d)),iv.mpf(0)); im=sum((c[k]*v[k][1] for k in range(d)),iv.mpf(0))
        out.append(iv.sqrt(re**2+im**2))
    return out
def Fval(d,u):
    """interval that contains F at the phase vector u"""
    return sum(((a**2-1)**2 for y in (0,1) for a in amplitudes(d,u,y)),iv.mpf(0))
def success(z):
    """intervals for S_x, S_y, S_z of a spin-4 probe given by decimal strings (real, imaginary), normalised here"""
    w=[(iv.mpf(a),iv.mpf(b)) for a,b in z]; N=sum((a**2+b**2 for a,b in w),iv.mpf(0))
    mod=[amplitudes(9,w,0),amplitudes(9,w,1),[iv.sqrt(a**2+b**2) for a,b in w]]
    return [sum(m,iv.mpf(0))**2/(9*N) for m in mod]
def error_bound(d,g):
    """interval for the constant of Theorem 3 (average error over the three axes) from F >= g"""
    g=iv.mpf(g.numerator)/iv.mpf(g.denominator); k=iv.sqrt(1+iv.sqrt(g))-1; tau=k**2/(2*d)
    return (2-2*iv.sqrt(1-tau*(2-tau)/2))/3
def enclosures_ok():
    """the interval functions against plain 50-digit arithmetic (up to 1e-45) at fixed pseudo-random phases and at the phases 0"""
    rng=np.random.default_rng(1); tiny=mp.mpf(10)**-45; good=True
    for case in range(4):
        x=[int(t) for t in rng.integers(0,10**6,9)] if case else [0]*9
        u=[mp.expjpi(mp.mpf(t)/10**6) for t in x]; tot=mp.mpf(0)
        for q in (mp.mpc(1),mp.mpc(0,-1)):
            for r in range(9): tot+=(abs(mp.fsum(K(8,r,k)*mp.sqrt(mp.mpf(comb(8,k))/(256*comb(8,r)))*q**k*u[k] for k in range(9)))**2-1)**2
        I=Fval(9,phases(['%d/1000000'%t for t in x])); good&=bool(mp.mpf(I.a)-tiny<=tot<=mp.mpf(I.b)+tiny and mp.mpf(I.delta)<tiny)
    return good
def phases(x):
    """(cos pi t, sin pi t) as intervals, t = decimal strings or fractions"""
    out=[]
    for t in x:
        t=Fr(t); t=iv.pi*iv.mpf(t.numerator)/iv.mpf(t.denominator); out.append((iv.cos(t),iv.sin(t)))
    return out
def load(name): return json.load(gzip.open(os.path.join(HERE,name)))

if __name__=="__main__":
    claim(1,claim1(),'algebra of the written proof that no spin-4 vector is uniform on x, y, z (logic of the cases: proof.md)')
    T9=target(9); C9=load('cert_spin4.json.gz'); g9=lower_bound(C9,T9)
    claim(2,g9>=Fr(7494,10000) and eigenbasis_ok(8),'exact sum-of-squares certificate: F >= 0.7494 on the whole spin-4 phase torus (F = 0 is needed)')
    pt=json.load(open(os.path.join(HERE,'points.json')))
    r=[note(enclosures_ok(),'interval functions agree with plain 50-digit arithmetic')]
    v=Fval(9,phases(pt['spin4_minimum_angles_over_pi']))
    claim(3,all(r) and v.b<iv.mpf('0.749481').a and g9>=Fr(7494,10000),'the minimum of F lies in [0.7494, 0.749481] (upper end: interval evaluation at an explicit point)')
    e9=error_bound(9,g9); worst=[1-t for t in success(pt['spin4_probe'])]; avg=1-sum(success(pt['spin4_average_probe']),iv.mpf(0))/3
    r=[note(all(t.b<=iv.mpf('0.006114').a for t in worst),'first listed probe: error <= 0.006114 for each axis (interval)'),
       note(avg.b<=iv.mpf('0.005865').a,'second listed probe: error averaged over the axes <= 0.005865 (interval)')]
    claim(4,all(r) and e9.a>=iv.mpf('0.0024').b,'error constant from claim 2 is >= 0.0024, listed probes reach 0.006114 (worst) and 0.005865 (average) (inequality chain: proof.md)')
    res=[]
    for name,d,b in json.load(open(os.path.join(HERE,'points.json')))['further_certificates']:
        g=lower_bound(load(name),target(d)); res.append(note(g>=Fr(b) and eigenbasis_ok(d-1),'spin %s: F >= %s'%(Fr(d-1,2),b)))
    claim(5,len(res)>0 and all(res),'exact certificates exclude perfect protractors for the further spins listed above')
    # controls
    r=[]
    bad=copy.deepcopy(C9); bad['blocks'][0]['L'][0][0]+=2**bad['bits']; r.append(note(lower_bound(bad,T9)<=0,'control: a changed certificate proves nothing'))
    # published spin-3 example, order m = 3..-3, theta = atan(sqrt15)/2, so cos theta = sqrt(5/8), sin theta = sqrt(3/8)
    ct,st,h=iv.sqrt(iv.mpf(5)/8),iv.sqrt(iv.mpf(3)/8),iv.sqrt(iv.mpf(1)/2); one=(iv.mpf(1),iv.mpf(0))
    def ph(sg,m): 
        a,b={1:(h,h),3:(-h,h),-1:(h,-h),-3:(-h,-h)}[m]; return (a*ct-b*sg*st,a*sg*st+b*ct)      # exp(i(sg theta + m pi/4))
    good=[ph(-1,-1),(h,h),ph(1,3),one,ph(-1,1),(h,-h),ph(1,-3)]
    r.append(note(Fval(7,good).b<mp.mpf(10)**-40,'control: the published spin-3 protractor has F = 0 (below 1e-40)'))
    c,q=iv.cos(iv.mpf(1)/10),iv.sin(iv.mpf(1)/10); a,b=good[0]
    r.append(note(Fval(7,[(a*c-b*q,a*q+b*c)]+good[1:]).a>mp.mpf('1e-3'),'control: the same vector with one phase moved has F > 0'))
    c7=copy.deepcopy(C9); c7['bits']+=1; r.append(note(lower_bound(c7,T9)<=0,'control: a certificate with the wrong scale proves nothing'))
    claim(6,all(r),'negative controls behave as they must')
    sys.exit(0 if ok_all else 1)

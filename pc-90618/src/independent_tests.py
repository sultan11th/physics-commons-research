"""Independent sampling tests (floating point, not part of the proof). Shares no code with verify.py.
usage: python3 -I independent_tests.py pieces.csv seed
A: fraction of parameters with an attracting cycle in sampled pieces, against the loss bound.
B: complex parameters: branches of the return map stay in V_a and have diameter <= theta.
C: level change: true size r' of the new central domain against the formula of the proof.
D: the same for complex parameters: the sets Z_mu, Q_mu and the central domain of Proposition 1."""
import sys, random, cmath, math, csv
rnd=random.Random(int(sys.argv[2])); rows=list(csv.DictReader(open(sys.argv[1])))
def consts(a): al=(1-cmath.sqrt(1+4*a))/2; return al,cmath.sqrt(a-cmath.sqrt(a-al))
def regular(a,N=6000,P=400):
    x=0.
    for _ in range(N): x=x*x-a
    y=x; d=1.
    for p in range(1,P+1):
        d*=2*y; y=y*y-a
        if abs(y-x)<1e-9 and abs(d)<1: return True
        if abs(d)>1e12: d=1e12
    return False
# A
tot=0; reg=0; worst=(-1,'',0,'')
for row in rnd.sample(rows,12):
    p,q=float(row['a_left']),float(row['a_right']); n=1200; c=sum(regular(rnd.uniform(p,q)) for _ in range(n))/n
    tot+=1; worst=max(worst,(c/float(row['loss_bound']),row['K']+row['w'],c,row['loss_bound']))
print("A largest ratio (sampled regular fraction)/(loss bound) = %.3f at %s: %.4f vs %s"%worst)
# B
def preimage(a,word,z):          # word: signs, applied from the last to the first
    for e in reversed(word): z=e*cmath.sqrt(a+z)
    return z
def crit_word(K,w): return [-1]+[1]*K+sum(([e,-1] for e in w),[])
def solve(K,w,target,a0):         # -a = preimage(a, word, target*y_a*...) by Newton with numerical derivative
    W=crit_word(K,w); f=lambda a:a+preimage(a,W,target(a)); a=a0
    for _ in range(60):
        h=1e-7*(1+0j)*1e-2; d=(f(a+h)-f(a-h))/(2*h); s=f(a)/d; a-=s
        if abs(s)<1e-16: break
    return a
def coord(a,Ls,z): # w-coordinate of z
    al,y=consts(a); c=cmath.log(4*al*al)/Ls; q=z/y; return cmath.log((1+q)/(1-q))/(2*c)
def inv(a,Ls,w): al,y=consts(a); c=cmath.log(4*al*al)/Ls; return y*cmath.tanh(c*cmath.atanh(w))
nb=0; viol=0; md=0; thv=0; coll=0
for _ in range(150):
    row=rnd.choice(rows); K=int(row['K']); w=[] if row['w']=='0' else [1 if c=='+' else -1 for c in row['w']]
    a0=(float(row['a_left'])+float(row['a_right']))/2; al=(1-math.sqrt(1+4*a0))/2; Ls=math.log(4*al*al)
    def rp(): r=rnd.choice([.3,.9,.999])**.5; return cmath.rect(r,rnd.uniform(0,2*math.pi))
    t=rp(); a=solve(K,w,lambda a:inv(a,Ls,t),a0)
    if abs(preimage(a,crit_word(K,w),inv(a,Ls,t))+a)>1e-12: continue
    k=rnd.randint(1,K); u=[rnd.choice([1,-1]) for _ in range(rnd.randint(0,12))]
    if rnd.random()<.4: u=[-1]*rnd.randint(0,14)+u[:3]       # words that accumulate at the corner
    pts=[]
    if k==K:                                                 # need the good side of the critical value (real test)
        yr=consts(a0)[1].real; mn=min((a0--preimage(a0,crit_word(K,u),s*yr).real) for s in(-.999,.999))
        if u==w or mn<=0: continue
    for _ in range(12):
        z=inv(a,Ls,cmath.rect(1,rnd.uniform(0,2*math.pi))); v=-preimage(a,crit_word(k,u),z)
        x=cmath.sqrt(a-v)
        if pts and abs(x-pts[-1])>abs(x+pts[-1]): x=-x
        pts.append(x); om=coord(a,Ls,x); nb+=1; viol+=not abs(om.imag)<math.pi/4
        md=max(md,abs(om.imag)/(math.pi/4))
    ws=[cmath.tanh(coord(a,Ls,x)) for x in pts]
    dm=max(abs(s-t_)/abs(1-s.conjugate()*t_) for s in ws for t_ in ws); thv+=dm>float(row['theta'])
print("B %d boundary points of pulled back domains: %d outside V_a, max |Im|/(pi/4)=%.4f, %d diameters above theta"%(nb,viol,md,thv))
# C  (real parameters): follow returns of the critical orbit to V until it enters W
def dl(s,t): return abs(s-t)/abs(1-s*t)
nc=0; bad=0; mr=0; mg=0
for _ in range(4000):
    row=rnd.choice(rows); K=int(row['K']); w=[] if row['w']=='0' else [1 if c=='+' else -1 for c in row['w']]
    p,q=float(row['a_left']),float(row['a_right']); a=rnd.uniform(p,q); al,y=[c.real for c in consts(a)]; n=K+2+2*len(w)
    x=0.
    for _ in range(n): x=x*x-a
    chi=x/y; X=x; Pi=1.; th=float(row['theta']); r=float(row['r'])*1.01; W=[a+preimage(a,crit_word(K,w),s*y).real for s in(-1,1)]
    e0=math.sqrt(max(W))/y; words=[]; steps=0
    if abs(x)<e0*y: continue
    ok=False
    while steps<9:
        s=[]; z=X
        while True:
            s.append(1 if z>0 else -1); z=z*z-a
            if abs(z)<y or len(s)>60: break
        if len(s)>60: break
        J=[preimage(a,s,t*y).real/y for t in(-1,1)]; Pi*=dl(*J); words+=s; X=z; steps+=1
        if abs(X)<e0*y: ok=True; break
    if not ok or Pi>.3 or Pi<1e-7: continue
    # new central domain: points whose image z=Q(x) lies in psi_lambda(W); u^2=|tanh((artanh z-artanh chi)/(1-eps))|
    eps=4*math.atanh(Pi)/math.pi; us=[]
    for t in(-e0,e0):
        z=preimage(a,words,t*y).real/y; us.append(math.sqrt(abs(math.tanh((math.atanh(z)-math.atanh(chi))/(1-eps)))))
    D0=2*r/(1+r*r); Y1=math.atanh(D0*Pi)/(1-eps); r1=math.sqrt(Y1/math.cos(2*Y1)); nc+=1; bad+=max(us)>r1; mr=max(mr,max(us)/r1)
print("C %d level changes: %d violations of the bound for r', largest ratio %.3f"%(nc,bad,mr))
# D  (complex parameters): Proposition 1. For a in P_lambda with random boundary data compare the true diameters with the bounds.
import mpmath as mp
mp.mp.dps=60
def central60(a0,Ls,C,fl,n,r,eps):
    def pre(a,ws,z):
        for e in reversed(ws): z=e*mp.sqrt(a+z)
        return z
    def con(a): al=(1-mp.sqrt(1+4*a))/2; return mp.log(4*al*al)/Ls,mp.sqrt(a-mp.sqrt(a-al))
    def W(a,x): c,y=con(a); return mp.tanh(mp.log((1+x/y)/(1-x/y))/(2*c))
    def inv60(a,v): c,y=con(a); return y*mp.tanh(c*mp.atanh(v))
    v=rnd.uniform(0,r)*cmath.exp(1j*rnd.uniform(0,6.2832)); a=mp.mpc(a0); x=mp.mpc(0)
    for _ in range(140): a=-pre(a,C+fl,inv60(a,v))
    for _ in range(n): x=x*x-a
    ch=W(a,x); u=cmath.rect(.9999,rnd.uniform(0,6.2832)); S=mp.tanh((1-eps)*mp.atanh(u)+mp.atanh(ch))
    z=W(a,pre(a,fl,inv60(a,W(a,mp.sqrt(a+pre(a,C,inv60(a,S))))))); return float(abs(mp.tanh((mp.atanh(z)-mp.atanh(ch))/(1-eps))))
n60=0; nD=0; vg=0; vG=0; vr=0; mG=mg=mr=0
def dc(s,t): return abs(s-t)/abs(1-s.conjugate()*t)
for _ in range(150):
    row=rnd.choice(rows); K=int(row['K']); w=[] if row['w']=='0' else [1 if c=='+' else -1 for c in row['w']]; n=K+2+2*len(w)
    a0=(float(row['a_left'])+float(row['a_right']))/2; al=(1-math.sqrt(1+4*a0))/2; Ls=math.log(4*al*al); r=float(row['r'])*1.03; C=crit_word(K,w)
    def letter(): return [rnd.choice([1,-1])]+crit_word(rnd.randint(1,K-1),[rnd.choice([1,-1]) for _ in range(rnd.choice([0,0,1,2,5]))])
    lam=[letter() for _ in range(rnd.randint(1,3))]; mu=[letter() for _ in range(rnd.randint(0,2))]; fl=sum(lam,[]); fm=sum(mu,[]); th=float(row['theta'])
    def para(v):
        a=a0+0j
        for _ in range(80): a=-preimage(a,C+fl,inv(a,Ls,v))
        return a
    def W(a,x): return cmath.tanh(coord(a,Ls,x))
    def psi(a,ws,v): return W(a,preimage(a,ws,inv(a,Ls,v))) if ws else v
    # Pi: product of the measured diameters of the letters (complex parameters), enlarged by 2 percent to compensate the finite sample
    As=[para(cmath.rect(.9999,rnd.uniform(0,6.2832))) for _ in range(14)]; Pi=1.
    P0=[]
    for _ in range(14):
        v=cmath.rect(.9999,rnd.uniform(0,6.2832)); a=a0+0j
        for _ in range(80): a=-preimage(a,C,inv(a,Ls,v))
        P0.append(a)
    for l in lam:
        pts=[psi(a,l,cmath.rect(.9999,rnd.uniform(0,6.2832))) for a in P0 for _ in range(6)]; Pi*=min(th,1.02*max(dc(s,t) for s in pts for t in pts))
    if Pi>.3: continue
    def chi(a):
        x=0j
        for _ in range(n): x=x*x-a
        return W(a,x)
    iota=math.atanh(Pi); eps=4*iota/math.pi; D0=2*r/(1+r*r); G=D0+th*Pi/(1-th)
    if G>=.45: continue
    Y=(math.atanh(G)+iota)/(1-eps)
    if Y>=.6: continue
    Y1=math.atanh(D0*Pi)/(1-eps); gp=math.tanh(Y/math.cos(2*Y)); r2=Y1/math.cos(2*Y1); zs=[]; ts=[]; tc=[]
    def tcoord(a,z): return cmath.tanh((cmath.atanh(z)-cmath.atanh(chi(a)))/(1-eps))
    for a in As:
        sg=rnd.choice([1,-1]); u=cmath.rect(.9999,rnd.uniform(0,6.2832)); S=cmath.tanh((1-eps)*cmath.atanh(u)+cmath.atanh(chi(a)))
        Tu=sg*W(a,cmath.sqrt(a+preimage(a,C,inv(a,Ls,S)))); z=psi(a,fm,Tu); zs.append(z); ts.append(tcoord(a,z))
    if r2>1e-7:
        ar=[para(rnd.uniform(0,r)*cmath.exp(1j*rnd.uniform(0,6.2832))) for _ in range(6)]
        for a in ar:
            u=cmath.rect(.9999,rnd.uniform(0,6.2832)); S=cmath.tanh((1-eps)*cmath.atanh(u)+cmath.atanh(chi(a)))
            tc.append(abs(tcoord(a,psi(a,fl,W(a,cmath.sqrt(a+preimage(a,C,inv(a,Ls,S))))))))
    else:                      # below the resolution of double precision: 60 digits
        n60+=1
        for _ in range(4): tc.append(central60(a0,Ls,C,fl,n,r,eps))
    x=max(dc(s,t) for s in zs for t in zs); y=max(dc(s,t) for s in ts for t in ts); c=max(tc); nD+=1
    vG+=x>G; vg+=y>gp; vr+=c>r2; mG=max(mG,x/G); mg=max(mg,y/gp); mr=max(mr,c/r2)
print("D %d level changes at complex parameters (%d with 60 digits): violations G %d, g' %d, r'^2 %d. Largest ratios %.3f %.3f %.3f"%(nD,n60,vG,vg,vr,mG,mg,mr))

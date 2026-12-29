#!/usr/bin/env python3
"""Independent test of the certificates. It shares no code with verify.py.
usage: python3 -I crosscheck.py CERTIFICATES SEED NUMBER_OF_SAMPLES
Blocks are computed in the z frame (powers |z|^(D+n) P_j) with 60 digits from the recursion
 [n(2D+n-3)+(j-l)(j+l+1)] A_nj = (E+j-2)^2 j/(2j-1) A_(n-1,j-1) + (E-j-3)^2 (j+1)/(2j+3) A_(n-1,j+1),   E=D+n,
and summed directly at z=1/2 or by a Pade approximant at the target. verify.py works in the rho frame with another recursion.
Each sample takes a random functional, a random Delta_sigma in its interval, a random point of its cell, a random (D,l), and tests
  D<=Ec: h-alpha.V>=0,   D>Ec: -alpha.V>=0   (signs reversed for upper bounds), and the final inequality for G and Q."""
import json,random,sys
from mpmath import mp,mpf,mpc,sqrt,exp,cos,binomial,pi,pade,polyval,log,legendre
mp.dps=60; N=90
C=json.load(open(sys.argv[1])); rnd=random.Random(int(sys.argv[2])); ns=int(sys.argv[3])
rs=3-2*sqrt(mpf(2)); a_=[binomial(2*k,k)/mpf(4)**k for k in range(400)]
def coeffs(D,l):
    A=[{l:mpf(1)}]
    for n in range(1,N+1):
        E=D+n; r={}
        for j in range(max(l-n,(l+n)%2),l+n+1,2):
            s=mpf(0); p=A[-1]
            if j-1 in p: s+=(E+j-2)**2*mpf(j)/(2*j-1)*p[j-1]
            if j+1 in p: s+=(E-j-3)**2*mpf(j+1)/(2*j+3)*p[j+1]
            r[j]=s/(n*(2*D+n-3)+(j-l)*(j+l+1))
        A.append(r)
    return A
def functional_vector(A,D,l,L,x):
    "V_mn = [y^m yb^n] ((1-y)(1-yb))^x g(z,zb)/(4 r*)^D, z=(1+y)/2"
    cm=[(-1)**i*binomial(x,i) for i in range(L+1)]; V={(m,n):mpf(0) for m in range(1,L+1) for n in range(m) if (m+n)%2 and m+n<=L}; cache={}
    def e(p):
        k=int(round(float(2*(p-D/2))))
        if k not in cache:
            b=[mpf(1)]
            for i in range(1,L+1): b.append(b[-1]*(p-i+1)/i)
            cache[k]=[sum(b[i]*cm[m-i] for i in range(m+1)) for m in range(L+1)]
        return cache[k]
    for n,r in enumerate(A):
        E=D+n; w=(1/(8*rs))**D*mpf(2)**(-n); S={}
        for j,v in r.items():
            for k in range(j+1): S[j-2*k]=S.get(j-2*k,0)+v*a_[k]*a_[j-k]     # z^((E-d)/2) zb^((E+d)/2)
        for d,v in S.items():
            if d<0: continue
            p,q=e((E-d)/2),e((E+d)/2); v=v*w*(1 if d==0 else 2)/2
            for (m,k) in V: V[m,k]+=v*(p[m]*q[k]+q[m]*p[k])
    return V
def block(A,D,z):
    az=abs(z); c=z.real/az; P=[mpf(1),c]
    for j in range(1,N+60): P.append(((2*j+1)*c*P[j]-j*P[j-1])/(j+1))
    t=[sum(v*P[j] for j,v in r.items())*az**n for n,r in enumerate(A)]
    if az<mpf('.45'): s=sum(t)
    else:
        p,q=pade(t[:87],43,43); s=polyval(p[::-1],1)/polyval(q[::-1],1)
        p,q=pade(t[:83],41,41); s2=polyval(p[::-1],1)/polyval(q[::-1],1); assert abs(s-s2)<mpf(10)**-12*max(1,abs(s)),(D,z,s-s2)
    return s*(az/(4*rs))**D
def order(L): return [(m,n) for m in range(L+1) for n in range(m) if (m+n)%2 and m+n<=L]
def dot(a,V,L): return sum(mpf(c)*V[k] for c,k in zip(a,order(L)))
def ident(L,x): return {(m,n):(-1)**(m+n)*binomial(x,m)*binomial(x,n) for m,n in order(L)}
def spectrum(gap):
    l=rnd.choice([0,0,0,2,2,4,6,8,10,14,18,24,30]); u=rnd.random()
    if l==0:
        if gap and u<.4: return mpf(rnd.uniform(1.41205,1.41315)),0
        lo=3 if gap else .5+1e-6
    else: lo=l+1
    return mpf(lo+rnd.choice([rnd.random()*.05,rnd.random()*2,rnd.random()*8,rnd.random()*22])),l
worst={}; bad=0; items=[]
for c in C['points']: items.append(('point',c,None))
for t in C['tiles']:
    if t.get('upper'): items.append(('point',t['upper'],None))
    for c in t['cells']: items.append(('cell',c,t))
for i in range(ns):
    kind,c,t=rnd.choice(items) if rnd.random()<.7 else rnd.choice([z for z in items if z[0]=='point'])
    I=(t or c)['x']; x=mpf(I[0])+(mpf(I[1])-mpf(I[0]))*rnd.choice([0,1,rnd.random()]); L=c['L']; gap=(t or c)['gap']
    if kind=='cell':
        s0,s1,f0,f1=[mpf(v)/64 for v in c['cell']]
        while 1:
            p,q=[mpf(rnd.choice([0,1,rnd.random(),rnd.random()])) for _ in '12']; s=s0+(s1-s0)*p; f=f0+(f1-f0)*q; r=rs*exp(s)
            if r*r-2*(2+cos(f))*r+1>-.3: break                                # stay near the domain, where the Pade approximant is accurate
        a=[((1-p)*(1-q)*u00+p*(1-q)*u10+(1-p)*q*u01+p*q*u11)/mpf(2)**c['bits'] for u00,u10,u01,u11 in zip(*c['a'])]; sg=1; Ec=14
    else:
        a=[mpf(v)/mpf(2)**c['bits'] for v in c['a']]; sg=c['sense']; Ec=1000 if c['where']=='half' else 18; r,f=(rs,mpf(0)) if c['where']=='half' else (2-sqrt(mpf(3)),pi/2)
    rho=r*mpc(cos(f),mp.sin(f)); z=4*rho/(1+rho)**2
    D,l=spectrum(gap); A=coeffs(D,l); V=functional_vector(A,D,l,L,x); h=block(A,D,z) if D<=Ec else mpf(0)
    m=sg*(h-dot(a,V,L)); key=(kind,(t or {}).get('name') or c.get('where'),'block'); worst[key]=min(worst.get(key,9),m)
    # truncation of h at level 22 in the rho frame changes h by less than 1e-9 on the domain
    if m<-mpf(10)**-9: bad+=1; print('VIOLATION',key,mp.nstr(m,5),float(D),l,float(x),float(s) if kind=='cell' else '',float(f))
    if kind=='cell':
        u=abs(z)**2; v=abs(1-z)**2; W=1+u**x+(u/v)**x; m=1-dot(a,ident(L,x),L)-mpf(t['t'])*W; key=(kind,t['name'],'final'); worst[key]=min(worst.get(key,9),m)
        if m<=0: bad+=1; print('VIOLATION',key,mp.nstr(m,5))
    else:
        b=1-dot(a,ident(L,x),L); w=dict(half=2+mpf(4)**-x,tet=mpf(3))[c['where']]
        if not gap:   # the generalised free field has G=W for every Delta_sigma, so the upper bound must be at least W
            if b<w: bad+=1; print('VIOLATION GFF',float(b),float(w))
        key=('bound',c['where'],sg,'gap' if gap else I[1]); worst[key]=min(worst.get(key,9),b) if sg>0 else max(worst.get(key,-9),b)
for k in sorted(worst,key=str): print(k,mp.nstr(worst[k],10))
print('samples',ns,'violations',bad); sys.exit(bad>0)

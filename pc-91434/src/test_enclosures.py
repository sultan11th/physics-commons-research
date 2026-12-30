"""Tests of every enclosure used by verify.py against mpmath (50 digits), on random and extreme arguments.
Usage: python3 -I src/test_enclosures.py PART  with PART = ops, neg, strong, billiard. Prints the number of violations (must be 0)."""
import sys, os, json; H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,H)
from verify import *
import mpmath as mp, random
mp.mp.dps=50; rnd=random.Random(5)
def ops():
    bad=n=0
    def num(): return rnd.choice([-1,1])*rnd.random()*10.**rnd.randint(-40,40)
    def itv():
        a=num(); b=a+abs(a)*rnd.choice([0,1e-15,1e-3,3])
        return I(np.array([a]),np.array([b]))
    pt=lambda x:Fr(float(x.lo[0]))+(Fr(float(x.hi[0]))-Fr(float(x.lo[0])))*Fr(rnd.randint(0,16),16)
    inn=lambda v,x:Fr(float(x.lo[0]))<=v<=Fr(float(x.hi[0]))
    for _ in range(20000):
        x,y=itv(),itv(); p,q=pt(x),pt(y); L=[(p+q,x+y),(p-q,x-y),(p*q,x*y),(p*p,x.sq())]
        if not (y.lo[0]<=0<=y.hi[0]): L.append((p/q,x/y))
        for v,z in L: n+=1; bad+=not inn(v,z)
        if x.lo[0]>=0:
            z=x.sqrt(); n+=1; bad+=not (Fr(float(z.lo[0]))**2<=p<=Fr(float(z.hi[0]))**2)
    print('interval operations',n,'violations',bad); tot=bad
    v=np.array([num() for _ in range(1500)]+[rnd.uniform(-3,3) for _ in range(1500)]+[0.,1.,-1.,1e300,-1e300,5e-324,1+2**-52,1-2**-53]); z=atan_iv(I(v))
    bad=sum(not (mp.mpf(float(l))<=mp.atan(mp.mpf(float(x)))<=mp.mpf(float(h))) for x,l,h in zip(v,z.lo,z.hi)); w=np.max((z.hi-z.lo)/np.maximum(1e-20,abs(z.hi)))
    print('atan',len(v),'violations',bad,'max relative width %.1e'%w,'pi ok',PI.lo<=mp.pi<=PI.hi); return tot+bad
def geo(name):
    T=json.load(open(os.path.join(H,'certificate.json')))['tanks'][name]; al,be,ga=[mp.mpf(T[k]) for k in ('alpha','beta','gamma')]
    o=geometry(T['alpha'],T['beta'],T['gamma'],T['k'],T['m']); m=o['m']; s1,s2=halfangle(o,True),halfangle(o,False); A,B=outer(s1,T['poles'],m),outer(s2,T['poles'],m)
    # closed form geometry, independent of the cell sums
    t=mp.mpc(-al,be); z1=(1+1j*t)/(1-1j*t); z2=-1j*mp.conj(z1); rho=(1-ga)/(1+ga); z3=rho*mp.expjpi(mp.mpf(3)/4); w3=abs(z1+z2)/rho; K=[(z1,1),(z2,1),(z3,w3)]
    def cur(z): return sum(w*(-mp.log(1-mp.conj(c)*z)/mp.conj(c)+c*mp.log(1-c/z)) for c,w in K)
    xr,xl,yt,yb=cur(mp.mpc(1)).real,cur(mp.mpc(-1)).real,cur(mp.mpc(0,1)).imag,cur(mp.mpc(0,-1)).imag
    th=[mp.mpf(0),mp.pi/2,3*mp.pi/4]; pol=[(q[0],mp.mpc(q[1],q[2]),q[2]*mp.mpc(q[3],q[4])) for q in T['poles']]
    pp=[[(p if c==k else -1/p, r if c==k else r/p**2) for c,p,r in pol] for k in (0,1)]; con=[sum(r/(-1j-p) for p,r in pp[k]) for k in (0,1)]
    def V(c,u): return sum(r/(u-p) for p,r in pp[c])-con[c]
    bad=n=0; js=[o['i0'],o['i0']+1,o['i0']-1,o['i1'],o['i1']+1,o['i1']-1,0,o['N']-1]+rnd.sample(range(o['N']),60); slack=0
    lo=lambda x,j:mp.mpf(float(x.lo[j])); hi=lambda x,j:mp.mpf(float(x.hi[j]))
    for j in js:
        c0=int(o['ch'][j]); cx=mp.mpf(float(o['cx'][j])); S=mp.mpf(2)**mp.ceil(mp.log(mp.mpf(float((o['h'][j]))) ,2)) # h/S<=1, S recovered below
        E=cells(T['alpha'],T['beta'],T['gamma'],T['k'])[c0]; off=int(np.sum(o['ch']<c0)); a,b=E[j-off],E[j-off+1]; S=float(2.**np.ceil(np.log2(max((I(cx_:=float(cx))-a).hi,(b-I(cx_)).hi))))
        for q in range(3):
            tt=mp.mpf(rnd.uniform(-float(o['hl'].lo[j]),float(o['hr'].lo[j]))) if q else mp.mpf(0)
            ph=th[c0]+2*mp.atan(cx+S*tt); z=mp.expj(ph); g=cur(z); Iv,Jv,Mv,Nv=xr-g.real,g.real-xl,yt-g.imag,g.imag-yb
            if q==0:
                for key,v in (('I',Iv),('J',Jv),('M',Mv),('Nn',Nv)):
                    x=o[key][0]; n+=1; bad+=not (lo(x,j)-mp.mpf(10)**-45<=v<=hi(x,j)+mp.mpf(10)**-45)
            r=sum(w*(1-abs(c)**2)/abs(z-c)**2 for c,w in K); dph=2*S/(1+(cx+S*tt)**2); vals=[]
            for sd,(p,qv),d,zero in ((s1,(Iv,Jv),mp.sin(ph),j==o['i0']),(s2,(Mv,Nv),mp.cos(ph),j==o['i1'])):
                sg=(1 if ((ph>0) if sd is s1 else (ph>mp.pi/2)) else -1)
                w=sg*mp.sqrt(max(p,0)/qv)                      # tan(s/2) or tan(t/2)
                pi_=bool(sd['pi'][j]); u=(w if not pi_ else -1/w) if sd is s1 else (-w if pi_ else 1/w)
                pol_=sum(mp.mpf(float(sd['U'][k].mid()[j]))*tt**k for k in range(m)); wid=sum(mp.mpf(float(sd['U'][k].hi[j]-sd['U'][k].lo[j]))*abs(tt)**k for k in range(m))
                n+=2; bad+=not abs(u-pol_)<=wid+mp.mpf(float(sd['MU'][m][j]))*abs(tt)**m+mp.mpf(10)**-40; bad+=not lo(sd['CU'],j)-mp.mpf(10)**-40<=u<=hi(sd['CU'],j)+mp.mpf(10)**-40
                if q and abs(tt)>1e-3:
                    d1=r*abs(d)*dph/mp.sqrt(p*qv); n+=1; bad+=not mp.mpf(float(sd['dlo'][j]))<=d1<=mp.mpf(float(sd['dhi'][j]))
                vals.append((pi_,u))
            # full residual R=D+V*(s)+V*(s~) minus its Taylor polynomial of order m-1
            (c1,u1),(c2,u2)=vals; s=2*mp.atan(u1)+(mp.pi if c1 else 0); st=2*mp.atan(u2); t_=-st if c2 else (-st-mp.pi if ph<mp.pi/2 else -st+mp.pi)
            R=s-t_+V(c1,u1)+V(c2,u2)
            if q==0: R0=R; cen=mp.mpc(float((A[0][0]+B[0][0]).mid()[j]),float((A[1][0]+B[1][0]).mid()[j]))+s-t_; n+=1; bad+=not abs(R-cen)<=mp.mpf('1e-12')
            else:
                P=R0+sum(mp.mpc(float((A[0][k]+B[0][k]).mid()[j]),float((A[1][k]+B[1][k]).mid()[j]))*tt**k for k in range(1,m)); w=sum(mp.mpf(float((A[0][k]+B[0][k]).hi[j]-(A[0][k]+B[0][k]).lo[j]+(A[1][k]+B[1][k]).hi[j]-(A[1][k]+B[1][k]).lo[j]))*abs(tt)**k for k in range(1,m))
                rem=mp.mpf(float(A[2][j]+B[2][j]))*abs(tt)**m; n+=1; bad+=not abs(R-P)<=w+rem; slack=max(slack,abs(R-P)/(w+rem))
    print(name,'geometry, half-angle, derivative and residual enclosures',n,'violations',bad,'largest used fraction of the residual bound %.2e'%slack); return bad
def billiard_part(q):
    """One alpha in the bracket: true images and derivatives of b^3, b^-3 (closed form, 40 digits) against the arcs and bounds of the checker."""
    frac,seed=q; rnd=random.Random(seed); mp.mp.dps=40; a0,a1=Fr('3.65e-13'),Fr('3.75e-13'); al=a0+(a1-a0)*Fr(frac); al=mp.mpf(al.numerator)/al.denominator; be=al/10; ga=mp.mpf('1e-10')
    n,S,T,cube=billiard('3.65e-13','3.75e-13','1e-10',.1,12); al2=Q(a0,a1); E=cells(al2,al2*Fr(1,10),'1e-10',.1); N=n//2
    ph=[]
    for e,c in zip(E,(mp.mpf(0),mp.pi/2,3*mp.pi/4)): ph+=[c+2*mp.atan(mp.mpf(float(v))) for v in e.mid()[:-1]]
    ph.append(3*mp.pi/4); ph=ph+[3*mp.pi/2-v for v in ph[::-1][1:]]; P2=2*mp.pi; assert len(ph)==n+1
    t=mp.mpc(-al,be); z1=(1+1j*t)/(1-1j*t); z2=-1j*mp.conj(z1); rho=(1-ga)/(1+ga); z3=rho*mp.expjpi(mp.mpf(3)/4); K=[(z1,1),(z2,1),(z3,abs(z1+z2)/rho)]
    def cur(p): z=mp.expj(p); return sum(w*(-mp.log(1-mp.conj(c)*z)/mp.conj(c)+c*mp.log(1-c/z)) for c,w in K)
    xr,xl,yt,yb=cur(mp.mpf(0)).real,cur(mp.pi).real,cur(mp.pi/2).imag,cur(-mp.pi/2).imag
    def other(p,first):
        e=mp.mpf(0) if first else mp.pi/2; p=e+mp.fmod(mp.fmod(p-e,P2)+P2,P2); f=lambda q:(cur(q).real if first else cur(q).imag); v=f(p); a,b=(e+mp.pi,e+P2) if p<e+mp.pi else (e,e+mp.pi); u=f(b)>f(a)
        for _ in range(110):
            c=(a+b)/2
            if (f(c)<v)==u: a=c
            else: b=c
        return (a+b)/2
    def dtds(p): g=cur(p); return abs(mp.cos(p))/mp.sqrt((yt-g.imag)*(g.imag-yb))*mp.sqrt((xr-g.real)*(g.real-xl))/abs(mp.sin(p))
    def keyof(p,first):   # key 2c+v in [-1,3)
        g=cur(p); a,b=(xr-g.real,g.real-xl) if first else (yt-g.imag,g.imag-yb); d=mp.fmod(mp.fmod(p-(0 if first else mp.pi/2),P2)+P2,P2); sg=1 if d<mp.pi else -1
        return sg*mp.sqrt(a/b) if a<=b else 2-sg*mp.sqrt(b/a)
    bad=cnt=0; near=[89,92,95,738,1264,673,1199,1845]; cs=near+[rnd.randrange(n) for _ in range(32)]
    for c in cs:
        lam=mp.mpf(rnd.random()); p0=ph[c]+(ph[c+1]-ph[c])*lam
        for V,first in ((S,True),(T,False)):
            x=keyof(ph[c],first); cnt+=1; bad+=not any(mp.mpf(float(V.lo[c]))<=x+4*w+mp.mpf(10)**-30 and x+4*w-mp.mpf(10)**-30<=mp.mpf(float(V.hi[c])) for w in range(-1,3))
        for inv in (False,True):
            p=p0; d=mp.mpf(1)
            for _ in range(3):
                q1=other(p,not inv); p=other(q1,inv); d*=dtds(q1)/dtds(p) if not inv else dtds(p)/dtds(q1)
            i,j,bd=cube(c,c+1,inv); lif=lambda e:ph[e%n]+P2*(e//n); cnt+=2
            bad+=not (j-i>=n or any(lif(i)<=p+P2*w<=lif(j) for w in range(int(i//n)-2,int(j//n)+4))); bad+=not d<=bd
    return cnt,int(bad),mp.nstr(al,8)
def bil():
    from multiprocessing import Pool
    with Pool(6) as p: r=p.map(billiard_part,[('0',1),('1',2),('0.470650525',3),('0.13',4),('0.71',5),('0.9',6)])
    for q in r: print('billiard alpha=%s, edge keys, image arcs and derivative bounds of b^3 and b^-3: %d, violations %d'%(q[2],q[0],q[1]))
    return sum(q[1] for q in r)
if __name__=='__main__': sys.exit(1 if (ops() if sys.argv[1]=='ops' else bil() if sys.argv[1]=='billiard' else geo(sys.argv[1])) else 0)

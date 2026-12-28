# independent mpmath check of conditions (I),(II),(U1),(U2) at sample points straight from proof.md formulas
import mpmath as mp, random
mp.mp.dps=25; random.seed(3)
def base(d,z):
    b=mp.mpf(1)/(d-1); a=1/(1+mp.exp(z)); c=1-a; S=a**(1+b)+c**(1+b); w=S**(1-d); gm=(c**b-a**b)/(2*S)
    acgp=-(b/2)*(c**b*a+a**b*c)/S+2*(1+b)*gm**2*a*c
    return b,a,c,S,w,gm,acgp
def om(d): return mp.mpf(d-1)**2/d*(mp.gamma(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d)/2))**2
def hG(d,z):
    o=om(d); b,a,c,S,w,gm,_=base(d,z); L=lambda x:2*mp.log(2*mp.cosh(x/2))
    F=lambda x: mp.exp(-mp.mpf(d)/2*(L(x)-L(z)))*(o-base(d,x)[4])
    h=mp.mpf(d)/2*mp.quad(F,[z,z+.1,z+.4,z+1,z+3,z+10,z+40]); hp=d/(2*a*c)*(o-w-(1-2*a)*h); return h,2*d*gm*h-hp
def test(d,z,K,th,kap):
    b,a,c,S,w,gm,acgp=base(d,z); h,G=hG(d,z); u=c**b/S; v=a**b/S; e=c*u-a*v; j=4*kap*gm**2
    acD=8*kap*gm*acgp-(2*d+4)*gm*j*a*c; LH=K-th*d*c*h; LJ=K+th*d*a*h; CT=K*d*(d-1)*gm**2-th*mp.mpf(d)/2*G
    if LH<=0: return None
    kH=d*u*u/(4*(d-1)*a); kJ=d*v*v/(4*(d-1)*c); best=None
    for f in (.0001,.001,.01,.05,.2):
        for f2 in (.0001,.003,.05,.2):
            c0=(1-f)*LH*kH+(1-f2)*LJ*kJ-CT
            if c0<=0: continue
            for q in ((1,) if th==1 else (.003,.03)):
                l=0 if th==1 else ((1-th)*G)**2/(4*(1-q)*c0)
                cp=2*G/d-4*K*(d-1)/mp.mpf(d)*gm**2+e*j-2*abs(acD)/d-j*j*c*c*a/(f*LH)-j*j*a*a*c/(f2*LJ)-acD**2/(16*q*c0)+l
                if cp>0: best=min(best,l*a*c) if best is not None else l*a*c
    return best
kst=lambda d,x: (1-mp.exp(-x/d))/(1-mp.exp(-2*x/d**2))
for d in (5,9,23,48,72,73,74,75):
    x1={73:.06,74:.025,75:.02}.get(d,.12); st=[(x1,{73:.7,74:.85,75:.9}.get(d,.5),{73:.816,74:.888,75:.95}.get(d,.72))]+([(.12,.5,.72)] if d>72 else [])
    zs=[random.uniform(0,9) for _ in range(25)]+[4.8,5.2,5.6,6]; o=om(d); fac=o*d/(d-1)
    r1=all(test(d,mp.mpf(z),fac*kst(d,mp.mpf(x)),1,d-2)==0 for z in zs for x in (-.2199,x1)); out=[]
    for i,(x,th,k) in enumerate(st):
        es=[test(d,mp.mpf(z),mp.mpf(k)*d,mp.mpf(th),mp.mpf(k)*d) for z in zs]; bad=None in es; eta=max(q for q in es if q is not None)
        xe=st[i+1][0] if i+1<len(st) else d*mp.log(o)
        out.append((bad,mp.nstr(min(d*(o*(1-mp.exp(-y/d))-eta-k*(d-1)*(1-mp.exp(-2*mp.mpf(y)/d**2))) for y in (x,xe)),4)))
    print(d,'(I)',r1,'(II) failures/min dF',out,flush=True)

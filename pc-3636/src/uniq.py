import itertools
from sympy import symbols,Matrix,factor,Poly,gcd,ZZ,together,cancel
from sympy.polys.matrices import DomainMatrix
z=symbols('z')
NINE=['PPNP<PPPP','PNPP<PPPP','PPPN<PPPN','PNPN<PPPN','PNPP<PPNP','PPPP<PNPP','PNPP<PNPP','PPPN<PNPN','PNPN<PNPN']
def ring(L): return [s for s in map(''.join,itertools.product('PN',repeat=L)) if all(not(s[i]=='N'==s[i-1]) for i in range(L))]
den=z**2*(z**2-1)
a=2*z**2/(1-z**2); b=-(1+z**2)/z; c=(1-7*z**4+2*z**6)/(z**2*(z**2-1))
h={'PPPP<PPPP':z*z-1+a,'PPPP<PPNP':z,'PPNP<PPPP':z,'PNPP<PPPP':b+z,'PPPP<PNPP':b+z,'PPNP<PNPP':1,'PNPP<PPNP':1,'PNPP<PNPP':c,'PPPN<PPPN':z*z-1,'PNPN<PPPN':b,'PPPN<PNPN':b,'PNPN<PNPN':c}
def tot(op,S,ix,L):
    M={}
    for s in S:
        for j in range(L):
            for k,v in op.items():
                o,i=k.split('<')
                if all(s[(j+m)%L]==i[m] for m in range(4)):
                    t=list(s)
                    for m in range(4): t[(j+m)%L]=o[m]
                    t=''.join(t); assert t in ix; M[ix[t],ix[s]]=M.get((ix[t],ix[s]),0)+v
    return M
def rows(L):
    S=ring(L);ix={s:i for i,s in enumerate(S)}; H=tot({k:cancel(v*den) for k,v in h.items()},S,ix,L)
    bycol={};byrow={}
    for (i,j),v in H.items(): bycol.setdefault(j,[]).append((i,v)); byrow.setdefault(i,[]).append((j,v))
    R={}
    for n,k in enumerate(NINE):
        for (i,j),v in tot({k:1},S,ix,L).items():
            for m,w in bycol.get(i,[]): e=R.setdefault((m,j),[0]*9); e[n]+=v*w
            for m,w in byrow.get(j,[]): e=R.setdefault((i,m),[0]*9); e[n]-=v*w
    out={tuple(Poly(x,z) for x in e) for e in R.values()}
    return [r for r in out if any(not x.is_zero for x in r)]
if __name__=='__main__':
    import random
    for L in (4,5,6,7):
        R=rows(L); g=None; import numpy as np
        print(L,'distinct rows',len(R),'rank at z=1.7,.6:',[np.linalg.matrix_rank(np.array([[float(x.eval(v)) for x in r] for r in R])) for v in (1.7,.6)])
        random.seed(1)
        for tr in range(40):
            sub=random.sample(R,min(9,len(R)))
            if len(sub)<9: break
            dt=DomainMatrix([[ZZ.poly_ring(z).from_sympy(x.as_expr()) for x in r] for r in sub],(9,9),ZZ.poly_ring(z)).charpoly()[-1] if 0 else Matrix([[x.as_expr() for x in r] for r in sub]).to_DM().det()
            dt=Poly(dt.as_expr() if hasattr(dt,'as_expr') else dt,z)
            if not dt.is_zero: g=dt if g is None else gcd(g,dt)
        print('  gcd of minors',factor(g.as_expr()) if g is not None else None)

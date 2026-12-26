# exact iteration of the large-Nc&Nf equations (10) of 2508.00195, n=Nf/Nc symbolic, with or without the extra term E on Gt, Gb, G2 neighbours
import sympy as sp, sys
from sympy import Rational as R
s,t,e,a,b,w,n,W,z=sp.symbols('s t e a b w n W z')
def I(f,v,lo,hi):
    F=sp.integrate(sp.expand(f),v); return sp.expand(F.subs(v,hi)-F.subs(v,lo))
S=lambda x,**k: sp.expand(x.subs({globals()[q]:v for q,v in k.items()},simultaneous=True)) if hasattr(x,'subs') else x
def E(x):
    H=I(S(x,s=a,t=w,e=b),a,s,w)-(w-s)*S(x,t=w,e=b)
    return I(sp.expand(H).subs(w,t-e+b),b,e-t+s,e)
def run(N,extra):
    o=sp.Integer(0);u=sp.Integer(1)
    Q,Gb,G,Gt,G2,Gm2,Qt=[o],[o],[o],[o],[u],[u],[o]
    uv=lambda K:(lambda k:I(I(k,b,a,e-t+a),a,s,t)+I(I(k,b,a,e),a,t,e))(S(K,t=a,e=b))
    for i in range(N):
        q,gb,g,gt,g2,gm2,qt=Q[-1],Gb[-1],G[-1],Gt[-1],G2[-1],Gm2[-1],Qt[-1]
        at=lambda x:S(x,s=t)
        KQ=2*at(g)+2*gt+at(q)-gb+2*gm2+2*at(g2)
        KG=3*at(g)+gt+2*at(g2)+(2-n/2)*gm2-n/4*gb-n/2*at(qt)
        LQ=S(q+2*g2,s=a,e=b); LG=S(g+2*g2,s=a,e=b)
        ngb=uv(KQ)+R(1,2)*(I(I(LQ,b,a,e-t+a),a,0,t)+I(I(LQ,b,a,e),a,t,e))
        ngt=uv(KG)-n/4*I(I(LQ,b,a,e-t+a),a,0,s)
        ngm2=2*I(I(LG,b,a,e-t+a),a,0,s)
        ng2=S(ngm2,t=s); nqt=-I(I(LQ,b,a,e-s+a),a,0,s)
        if extra: ngb+=E(gb);ngt+=E(gt);ngm2+=E(gm2)
        ngb,ngt,ngm2=map(sp.expand,(ngb,ngt,ngm2))
        Q.append(S(ngb,t=s));Gb.append(ngb);G.append(S(ngt,t=s));Gt.append(ngt);G2.append(ng2);Gm2.append(ngm2);Qt.append(nqt)
    return G2
def invariants(G2):
    # omega*Laplace_W G2 = (exp(Gamma s))_{GG};  z=1/omega^2, Gamma=omega*M(z)
    N=len(G2)-1; c={}
    for k in (1,2,3):
        c[k]=0
        for i in range(k if k>1 else 1,N+1):
            p=sp.Poly(S(G2[i],e=W+s),s,W)
            if 2*i-k>=0: c[k]+=p.coeff_monomial(s**k*W**(2*i-k))*sp.factorial(2*i-k)*z**i*sp.factorial(k)
    gg=sp.expand(c[1]); P=sp.expand(c[2]-gg**2)              # P=gam_Gq gam_qG
    # (M^3)_GG = gg^3+2 gg P + P qq
    tr=lambda f,m: sum(sp.expand(f).coeff(z,i)*z**i for i in range(m+1))
    num=tr(c[3]-gg**3-2*gg*P,N); 
    qq=sp.series(sp.cancel(sp.together(num/z**2))/sp.cancel(P/z**2),z,0,N-1).removeO()
    return [sp.factor(gg.coeff(z,i)) for i in range(1,N+1)],[sp.factor(P.coeff(z,i)) for i in range(2,N+1)],[sp.factor(sp.simplify(sp.expand(qq).coeff(z,i))) for i in range(1,N-1)]
def ber(N):
    M0=sp.Matrix([[4,-n],[1,R(1,2)]]);M8=sp.Matrix([[2,-n/2],[1,0]]);G0=sp.diag(1,R(1,2))
    X=[M8]                                            # X=sum X_k /omega^(2k+1)
    for k in range(1,N): X.append((-(2*k-1)*X[k-1]+sum((X[i]*X[k-1-i] for i in range(k)),sp.zeros(2))).expand())
    g=[]                                              # gamma=sum g_k/omega^(2k+1)
    for k in range(N): g.append(((M0 if k==0 else -4*G0*X[k-1])+sum((g[i]*g[k-1-i] for i in range(k)),sp.zeros(2))).expand())
    return [[sp.factor(m[0,0]) for m in g],[sp.factor(sum(g[i][0,1]*g[k-i][1,0] for i in range(k+1))) for k in range(N-1)],[sp.factor(m[1,1]) for m in g]]
def TD(gg,P,qq):
    m=len(qq); T=[sp.factor(gg[i]+qq[i]) for i in range(m)]
    D=[sp.factor(sum(gg[i]*qq[k-i] for i in range(k+1))-P[k]) for k in range(m)]
    return T,D
if __name__=='__main__':
    N=int(sys.argv[1])
    B=ber(N); print('BER  T,D',TD(B[0],B[1],B[2][:N-2])); print('BER gg',B[0])
    for x in (False,True):
        r=invariants(run(N,x)); print('extra',x,'T,D',TD(*r)); print('   gg',r[0],flush=True)

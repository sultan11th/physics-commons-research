"""Second computation of Lemma 6.3. Direct coordinate curvature of the spike metric (6.1) with rational exponents and
exact numbers, for full 0 < N < 1. Shares no code with verify.py. Usage: python3 -I check_q.py [number of cases]"""
import sys, itertools
import sympy as sp
s,z=sp.symbols('s z',real=True); R=sp.Rational; r4=range(4)
def case(u,k,swap):
    """u rational, N=k^2/(1+k^2), so that sqrt(N(1-N)) is rational. swap: r is the largest exponent (as for the golden orbit)"""
    d=1+u+u*u; pm=-u/d; r,pk=(1+u)/d,u*(1+u)/d
    if swap: r,pk=pk,r
    N=k*k/(1+k*k); w=2*k/(1+k*k)*(r-pm); q=N*r+(1-N)*pm
    # Taylor polynomials of the exponentials up to order 4 (the curvature needs two derivatives, one more for the gradient)
    ex=lambda a:sum((a*s)**i/sp.factorial(i) for i in range(5))
    Eb,Em,Ek=ex(-2*r),ex(-2*pm),ex(-2*pk)
    lam=N*Eb+(1-N)*Em; F=lam**2+w**2*z**2; A=w*z**2*sp.diff(lam,s)/lam+w*Eb*Em/(2*(r+pm))
    # coordinates (s,x,y,z), jets at s=z=0 as polynomials truncated at total degree 3
    def tr(e): return sum(c*s**i*z**j for (i,j),c in sp.Poly(sp.expand(e),s,z).terms() if i+j<=3)
    def inv(e):
        e=tr(e); a=e.subs({s:0,z:0}); x=tr(1-e/a); o=1; t=1
        for _ in range(3): t=tr(t*x); o+=t
        return tr(o/a)
    li=inv(lam); Fi=inv(F); F=tr(F); lam=tr(lam); A=tr(w*z**2*tr(sp.diff(N*Eb+(1-N)*Em,s))*li+w*Eb*Em/(2*(r+pm)))
    a=tr(lam*Fi); G=sp.zeros(4)
    G[0,0]=tr(-F*ex(-2)); G[1,1]=a; G[1,2]=G[2,1]=tr(a*A); G[2,2]=tr(tr(a*A)*A+tr(F*tr(Eb*Em))*li); G[3,3]=tr(F*Ek)
    b=tr(G[1,1]*G[2,2]-G[1,2]**2); bi=inv(b); H=sp.zeros(4)
    H[0,0]=inv(G[0,0]); H[3,3]=inv(G[3,3]); H[1,1]=tr(G[2,2]*bi); H[2,2]=tr(G[1,1]*bi); H[1,2]=H[2,1]=tr(-G[1,2]*bi)
    X=(s,None,None,z); D=lambda e,i:sp.diff(e,X[i]) if X[i] is not None else sp.Integer(0)
    Gam=[[[tr(sum(H[i,l]*(D(G[l,j],m)+D(G[l,m],j)-D(G[j,m],l)) for l in r4)/2) for m in r4] for j in r4] for i in r4]
    Rm=[[[[0]*4 for _ in r4] for _ in r4] for _ in r4]
    lin=lambda e:sum(c*s**i*z**j for (i,j),c in sp.Poly(sp.expand(e),s,z).terms() if i+j<=1)
    for i,j,m,l in itertools.product(r4,r4,r4,r4):
        if m<l:
            v=lin(D(Gam[i][j][l],m)-D(Gam[i][j][m],l)+sum(Gam[i][m][t]*Gam[t][j][l]-Gam[i][l][t]*Gam[t][j][m] for t in r4))
            Rm[i][j][m][l]=v; Rm[i][j][l][m]=-v
    ric=all(lin(sum(Rm[t][j][t][l] for t in r4))==0 for j in r4 for l in r4)
    # M[a][b][m][n] = R^a_b_mn is used as a matrix valued two-form: K2 = (1/2) eps^{mnpq} tr(R_mn R_pq) up to sign
    tr2=lambda m,n,p,t:sum(Rm[i][j][m][n]*Rm[j][i][p][t] for i in r4 for j in r4)
    K2=lin(4*(tr2(0,1,2,3)-tr2(0,2,1,3)+tr2(0,3,1,2))); g0=G.subs({s:0,z:0}); vol=sp.sqrt(-g0.det())
    dz=abs(K2.coeff(z,1)/vol) if K2!=0 else 0
    c0=(K2.subs({s:0,z:0}) if K2!=0 else 0)
    Q=N**2*(108*pm**4+108*pm**3*r-36*pm**3-108*pm**2*r-72*pm**2-36*pm*r+36*pm+36*r)+N*(-129*pm**4-87*pm**3*r+57*pm**3+87*pm**2*r)+21*pm**4+13*pm**3+2*pm**2
    H0=sp.diff(sp.log(sp.sqrt(G[1,1]*G[2,2]-G[1,2]**2)*sp.sqrt(G[3,3])),s).subs({s:0,z:0})
    return ric, c0==0, sp.simplify(dz-32*w*abs(Q))==0 and dz!=0, sp.simplify(abs(H0)-(1+2*q))==0, sp.nsimplify(dz), g0[3,3]==1
if __name__=="__main__":
    cs=[(R(7,5),R(1,3),0),(R(7,5),R(2),0),(R(5,3),R(1),0),(R(8,5),R(1,2),1),(R(13,8),R(3,2),1),(R(12,5),R(1,4),0),(R(17,10),R(5),0)]
    ok=True
    for u,k,sw in cs[:int(sys.argv[1]) if len(sys.argv)>1 else len(cs)]:
        c=case(u,k,sw); ok&=all(c[i] for i in(0,1,2,3,5))
        print("u=%s N=%s golden order=%d: Ricci one-jet zero %s, K2=0 %s, |dK2/dz|=32 w |Q(N)| %s, trK=1+2q %s, value %s"%(u,k*k/(1+k*k),sw,c[0],c[1],c[2],c[3],c[4]),flush=True)
    print("ALL EXACT" if ok else "MISMATCH"); sys.exit(0 if ok else 1)

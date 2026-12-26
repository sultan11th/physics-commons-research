# exact iteration of the large-Nc shock-wave equations (11) of 2304.06161 as polynomials
# optional extra terms E[X](s,t,e)=int_{e-t+s}^{e} db int_s^{w} da [cr X(a,w,b) - cv X(s,w,b)], w=t-e+b
import sympy as sp, sys
s,t,e,a,b,w=sp.symbols('s t e a b w')  # s=s10, t=s21, e=eta'
I=lambda f,v,lo,hi: (lambda F: F.subs(v,hi)-F.subs(v,lo))(sp.integrate(sp.expand(f),v))
def E(x,cr,cv):
    H=cr*I(x.subs({s:a,t:w,e:b},simultaneous=True),a,s,w)-cv*(w-s)*x.subs({t:w,e:b},simultaneous=True)
    return I(sp.expand(H).subs(w,t-e+b),b,e-t+s,e)
def run(N,mG=(0,0),mG2=(0,0)):
    G=[sp.Integer(0)];Gm=[sp.Integer(0)];G2=[sp.Integer(1)];Gm2=[sp.Integer(1)]
    for n in range(N):
        g,gm,g2,gm2=G[-1],Gm[-1],G2[-1],Gm2[-1]
        K=sp.expand(gm+3*g.subs(s,t)+2*g2.subs(s,t)+2*gm2)
        Kab=K.subs({t:a,e:b},simultaneous=True)
        ngm=I(I(Kab,b,a,e-t+a),a,s,t)+I(I(Kab,b,a,e),a,t,e)
        if any(mG): ngm+=E(gm,*mG)
        L=sp.expand(g+2*g2).subs({s:a,e:b},simultaneous=True)
        ng2=2*I(I(L,b,a,e-s+a),a,0,s); ngm2=2*I(I(L,b,a,e-t+a),a,0,s)
        if any(mG2): ngm2+=E(gm2,*mG2)
        ngm=sp.expand(ngm)
        G.append(sp.expand(ngm.subs(t,s)));Gm.append(ngm);G2.append(sp.expand(ng2));Gm2.append(sp.expand(ngm2))
    return G2
def gammas(G2):
    W=sp.symbols('W');out=[]
    for n in range(1,len(G2)):
        p=sp.Poly(sp.expand(G2[n].subs(e,W+s)),s,W)
        out.append(p.coeff_monomial(s*W**(2*n-1))*sp.factorial(2*n-1))
    return out
if __name__=='__main__':
    N=int(sys.argv[1])
    for m in (((0,0),(0,0)),((1,1),(1,1)),((0,0),(1,1)),((1,1),(0,0))):
        print(m,gammas(run(N,*m)),flush=True)

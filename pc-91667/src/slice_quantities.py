import sympy as sp
r,x,th,B=sp.symbols('r x theta B',positive=True); v,ph=sp.symbols('v phi')
s=sp.sin(th); S=r**2+sp.cos(th)**2; D=(r-1)**2; A=(r**2+1)**2-D*s**2
g=sp.Matrix([[-(1-2*r/S),1,0,-2*r*s**2/S],[1,0,0,-s**2],[0,0,S,0],[-2*r*s**2/S,-s**2,0,A*s**2/S]])
gi=sp.Matrix([[s**2,r**2+1,0,1],[r**2+1,D,0,1],[0,0,1,0],[1,1,0,1/s**2]])/S
print('inverse ok',sp.simplify(g*gi-sp.eye(4))==sp.zeros(4))
X=[v,r,th,ph]
G=[[[sum(gi[i,l]*(g[l,j].diff(X[k])+g[l,k].diff(X[j])-g[j,k].diff(X[l])) for l in range(4))/2 for k in range(4)] for j in range(4)] for i in range(4)]
# k=grad T, T_flat=-N(dv-w dr), w(r) with w(1)=B
w=sp.Function('w')(r); df=sp.Matrix([1,-w,0,0]); N=1/sp.sqrt(-(df.T*gi*df)[0])
T=-N*df
def cov(i,j): return T[j].diff(X[i])-sum(G[l][i][j]*T[l] for l in range(4))
at=lambda e: sp.simplify(e.doit().subs(w.diff(r),sp.Symbol('wp')).subs(w,B).subs(r,1))
Tu=gi*T
K=sp.Matrix([1,0,0,sp.Rational(1,2)])   # dv+ dphi/2
lam=1/N  # L=lam K ; nu=L-T
nu=(lam*K-Tu)
nu1=sp.simplify(nu.subs(w,B).subs(r,1))
print('nu.nu',sp.simplify((nu1.T*g.subs(r,1)*nu1)[0]),'nu.T',sp.simplify((nu1.T*T.subs(w,B).subs(r,1))[0]),'nu^r',sp.simplify(nu1[1]))
kk=lambda Y,Z: sp.simplify(sum(Y[i]*Z[j]*at(cov(i,j)) for i in range(4) for j in range(4)))
eth=[0,0,1,0]; eph=[0,0,0,1]
trS=sp.simplify(kk(eth,eth)/S.subs(r,1)+kk(eph,eph)/g[3,3].subs(r,1)); print('tr_S k',trS,' h=',sp.simplify(nu1[1]))
zt=kk(nu1,eth); zp=kk(nu1,eph); print('zeta_th',zt,'| diff to d ln',sp.simplify(zt+s*sp.cos(th)/(4*B-s**2)),sp.simplify(zt-s*sp.cos(th)/(4*B-s**2)))
print('zeta_ph',sp.simplify(zp),'|.|^2',sp.simplify(zp**2/g[3,3].subs(r,1)))

import sympy as sp
t,r,th,ph=X=sp.symbols('t r theta phi',positive=True)
m,w,A=[sp.Function(n)(r) for n in('m','w','A')]
B=1-2*m/r;s=sp.sin(th)
sub=[(sp.diff(A,r,2),sp.diff(A*m/(r*(r-2*m)),r)),(sp.diff(A,r),A*m/(r*(r-2*m)))]
g=sp.zeros(4);g[0,0]=-A**2+r**2*s**2*w**2;g[0,3]=g[3,0]=-r**2*s**2*w;g[3,3]=r**2*s**2;g[1,1]=1/B;g[2,2]=r**2
gi=g.inv().applyfunc(sp.simplify);d=lambda e,i:sp.diff(e,X[i])
Gm=[[[sum(gi[a,e]*(d(g[e,b],c)+d(g[e,c],b)-d(g[b,c],e)) for e in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Rc=sp.Matrix(4,4,lambda b,c:sum(d(Gm[a][b][c],a)-d(Gm[a][b][a],c) for a in range(4))+sum(Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in range(4) for e in range(4)))
Rs=sum(gi[a,b]*Rc[a,b] for a in range(4) for b in range(4));G=Rc-g*Rs/2
e=[sp.Matrix([1,0,0,w])/A,sp.Matrix([0,sp.sqrt(B),0,0]),sp.Matrix([0,0,1/r,0]),sp.Matrix([0,0,0,1/(r*s)])]
P=r*s*sp.sqrt(B)*sp.diff(w,r)/A
j=sp.sqrt(B)*s/(2*r**3)*sp.diff(r**4*sp.sqrt(B)*sp.diff(w,r)/A,r)
K=2*sp.diff(m,r)/r**2;p=K*m/(2*(r-2*m))
fin=lambda e:sp.simplify(e.subs(sub[0][0],sub[0][1]).subs(sub[1][0],sub[1][1]).doit().subs(sub[1][0],sub[1][1]))
T=lambda i,k:(e[i].T*G*e[k])[0]
print(fin(T(0,0)-K+P**2/4),fin(T(1,1)-P**2/4),fin(T(2,2)-p+P**2/4),fin(T(3,3)-p+3*P**2/4))
print('j',fin(T(0,3)-j)); print([fin(T(a,b)) for a,b in((0,1),(0,2),(1,2),(1,3),(2,3))])

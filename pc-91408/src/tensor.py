# general reduction: g = e^{2l}(dx^2+dy^2) + R^2 b (bb + h b), b=dphi-W dt, bb=dphi+W dt, W=A/R; l,A,R,h functions of x,y
import sympy as sp
t,x,y,ph=X=sp.symbols('t x y phi',real=True)
f=lambda n:sp.Function(n)(x,y)
l,LA,LR,h=f('l'),f('LA'),f('LR'),f('h')   # A=e^LA,R=e^LR
A=sp.exp(LA);R=sp.exp(LR);W=A/R
g=sp.zeros(4)
g[0,0]=-A**2+R**2*h*W**2;g[0,3]=g[3,0]=-R**2*h*W;g[3,3]=R**2*(1+h);g[1,1]=g[2,2]=sp.exp(2*l)
det=-A**2*R**2
gi=sp.zeros(4);gi[0,0]=g[3,3]/det;gi[3,3]=g[0,0]/det;gi[0,3]=gi[3,0]=-g[0,3]/det;gi[1,1]=gi[2,2]=sp.exp(-2*l)
gi=gi.applyfunc(sp.simplify)
d=lambda e,i:sp.diff(e,X[i])
Gm=[[[sp.simplify(sum(gi[a,e]*(d(g[e,b],c)+d(g[e,c],b)-d(g[b,c],e)) for e in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c):
    return sp.simplify(sum(d(Gm[a][b][c],a)-d(Gm[a][b][a],c) for a in range(4))+sum(Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in range(4) for e in range(4)))
Rc=sp.zeros(4)
for b in range(4):
    for c in range(b,4): Rc[b,c]=Rc[c,b]=Ric(b,c)
Rs=sp.simplify(sum(gi[a,b]*Rc[a,b] for a in range(4) for b in range(4)))
G=Rc-g*Rs/2
k=sp.Matrix([1,0,0,W])/A;n=sp.Matrix([1,0,0,-W])/(2*A)+h/2*k
s=sp.exp(2*l)
q=lambda u,v:sp.expand(sp.simplify(s*(u.T*G*v)[0]))
print('norms',[sp.simplify((u.T*g*v)[0]) for u,v in((k,k),(k,n),(n,n))])
out=dict(a=q(k,k),c=q(k,n),b=q(n,n),S11=sp.expand(sp.simplify(G[1,1])),S22=sp.expand(sp.simplify(G[2,2])),S12=sp.expand(sp.simplify(G[1,2])))
for i in range(4):
    for j in range(4):
        if (i in(1,2))!=(j in(1,2)): assert sp.simplify(G[i,j])==0
for K,v in out.items(): print(K,'=',v); print()

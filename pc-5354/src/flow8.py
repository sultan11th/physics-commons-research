# Order-d^2 flow of the 8-field chiral model, projected at zero field.  L=(sigma,pi) indices 0-3, H=(eta,-a) indices 4-7.
import numpy as np, itertools
from math import pi
NL=4; N=8
PL=np.diag([1.]*4+[0.]*4); PH=np.eye(8)-PL
X=PL.copy(); Y=PH.copy()            # x=phi.X.phi/2, y=phi.Y.phi/2
S=np.zeros((8,8)); 
for i in range(4): S[i,i+4]=S[i+4,i]=1.   # L.H = phi.S.phi/2
def symten(mats):
    """full derivative tensor of prod_i (phi.M_i.phi/2)"""
    m=len(mats); r=2*m; T=np.zeros((8,)*r); base=mats[0]
    for M in mats[1:]: base=np.multiply.outer(base,M)
    # derivative tensor = sum over all perms of base / 2^m
    seen={}
    for p in itertools.permutations(range(r)):
        q=[tuple(sorted(p[2*i:2*i+2])) for i in range(m)]; key=tuple(q)
        if key in seen: continue
        seen[key]=1
        flat=[a for pr in q for a in pr]; inv=np.argsort(flat); T+=np.transpose(base,inv)
    return T
# quartic basis in x,y,s: V4 = q x^2 + h x y + c y^2 + s2 (L.H)^2 ;  sextic: x^3,x^2y,xy^2,y^3,s^2 x,s^2 y
B4=[symten(m) for m in ([X,X],[X,Y],[Y,Y],[S,S])]
B6=[symten(m) for m in ([X,X,X],[X,X,Y],[X,Y,Y],[Y,Y,Y],[S,S,X],[S,S,Y])]
# conversion from (g1,g2,a2,b1) to (x2,xy,y2,s2): I1=x+y, D=x-y, I2=2xy-s^2/2
C4=np.array([[1,0,1,1],[2,2,-2,0],[1,0,1,-1],[0,-.5,0,0]],float)
# (l1,l2,a3,b2,b3,b4) -> (x3,x2y,xy2,y3,s2x,s2y)
C6=np.array([[1,0,1,1,1,0],[3,2,-3,1,-1,2],[3,2,3,-1,-1,-2],[1,0,-1,-1,1,0],[0,-.5,0,0,0,-.5],[0,-.5,0,0,0,.5]],float)
# derivative invariants K(phi;dphi) quadratic in phi and dphi:  sum of (A_cd phi phi)(B_ab dphi dphi) or (A_ca phi dphi)(B_db phi dphi)
e=np.einsum
SL=np.zeros((8,8)); SL[:4,4:]=np.eye(4)         # v.SL.w = L_v.H_w
KT=[]
def addff(A,B): KT.append(e('cd,ab->abcd',A,B))
def addfd(A,B): KT.append(e('ca,db->abcd',A,B))
addff(PL,PL); addfd(PL,PL)                      # 0: L^2(dL)^2   1: (L.dL)^2
addff(PH,PL); addff(PL,PH); addff(PH,PH); addfd(PH,PH)   # 2..5
addfd(PL,PH)                                    # 6 (L.dL)(H.dH)
addfd(SL.T,SL.T)                                # 7 (H.dL)^2 : phi_c SL.T_{ca} dphi_a
addfd(SL,SL)                                    # 8 (L.dH)^2
addfd(SL.T,SL)                                  # 9 (H.dL)(L.dH)
addff(SL,SL)                                    # 10 (L.H)(dL.dH)
def symK(K): K=(K+K.transpose(1,0,2,3))/2; K=(K+K.transpose(0,1,3,2))/2; return 2*K
KT=[symK(K) for K in KT]                        # Z_{ab,cd}
class Reg:
    """r(y)=alpha*y/(exp(y)-1); R=k^2 r, first and second derivative in y"""
    def __init__(s,alpha=2.,n=70,qmax=5.5):
        t,w=np.polynomial.legendre.leggauss(n); s.q=(t+1)*qmax/2; w=w*qmax/2
        s.w=w*s.q**2/(2*pi**2); y=s.q**2; s.y=y; E=np.exp(y); m=np.expm1(y)
        s.r=alpha*y/m; s.r1=alpha*(m-y*E)/m**2
        s.r2=alpha*(-2*E/m**2 - y*E/m**2 + 2*y*E*E/m**3)
def mul(A,B,n):
    return [sum((A[i]@B[k-i] for i in range(k+1) if A[i] is not None and B[k-i] is not None),np.zeros((A[0] if A[0] is not None else B[0]).shape,dtype=complex)) for k in range(n+1)]
def inv(D,n):
    G0=np.linalg.inv(D[0]); G=[G0]
    for k in range(1,n+1):
        s=np.zeros_like(G0)
        for i in range(1,k+1):
            if i<len(D) and D[i] is not None: s=s+D[i]@G[k-i]
        G.append(-G0@s)
    return G
rng=np.random.default_rng(5)
DIR=rng.normal(size=(14,8)); DIR/=np.linalg.norm(DIR,axis=1)[:,None]
def inv4(n):
    x=n[:4]@n[:4]/2; y=n[4:]@n[4:]/2; s=n[:4]@n[4:]; return x,y,s
A2=np.array([[inv4(n)[0],inv4(n)[1]] for n in DIR]); 
A4=np.array([[x*x,x*y,y*y,s*s] for x,y,s in map(inv4,DIR)])
A6=np.array([[x**3,x*x*y,x*y*y,y**3,s*s*x,s*s*y] for x,y,s in map(inv4,DIR)])
AZ=np.concatenate([np.stack([e('abcd,c,d->ab',K,n,n)/2 for K in KT],-1).reshape(64,11) for n in DIR])
LIN=dict(p2=np.linalg.pinv(A2),p4=np.linalg.pinv(A4),p6=np.linalg.pinv(A6),pZ=np.linalg.pinv(AZ))
def loops(reg,c,eta,Pinf=False,dirs=None):
    """c: dict mL,mH,c4[4],c6[6],ZL,ZH,z[11]. returns loop parts in the same layout and the max projection residual"""
    y=reg.y; Rd=-eta*reg.r-2*y*reg.r1+2*reg.r; n6=6
    lp=slice(0,4) if Pinf else slice(0,8); nl=4 if Pinf else 8
    S4=sum(a*T for a,T in zip(c['c4'],B4)); S6=sum(a*T for a,T in zip(c['c6'],B6)); Z4=sum(a*T for a,T in zip(c['z'],KT))
    M=np.diag([c['mL']]*4+[c['mH']]*4).astype(complex); Z0=np.diag([c['ZL']]*4+[c['ZH']]*4).astype(complex)
    I=np.eye(nl); ys=y[:,None,None]; out=[];ZZ=[];Z00=None
    for n in DIR:
        S6nn=e('abcdef,e,f->abcd',S6,n,n) ; S4nn=e('abcd,c,d->ab',S4,n,n); S6n4=e('abcd,c,d->ab',S6nn,n,n)
        Znn=e('abcd,c,d->ab',Z4,n,n)/2
        D=[None]*5
        D[0]=(M[lp,lp]+ys*Z0[lp,lp]+reg.r[:,None,None]*I); D[2]=(S4nn[lp,lp]/2+ys*Znn[lp,lp]); D[4]=np.broadcast_to(S6n4[lp,lp]/24,D[0].shape)
        D=[None if d is None else d.astype(complex) for d in D]
        G=inv(D,6); tr=[e('q,qaa->',reg.w*Rd/2,G[k]) for k in (2,4,6)]; out.append(tr)
        # Gamma^(2) at order p^2, orders eps^0 and eps^2
        W=[None]*3; z=np.zeros_like(G[0])
        g=[G[0],z,G[2]]
        GRG=[None]*3; GRG[0]=G[0]@G[0]; GRG[1]=z; GRG[2]=G[0]@G[2]+G[2]@G[0]
        wR=reg.w*Rd
        # tadpole: -1/2 GRG_cd Z_ab,cd p^2
        Zl=Z4[:,:,lp,lp]
        T0=-.5*e('q,qcd,abcd->ab',wR,GRG[0],Zl); T2=-.5*e('q,qcd,abcd->ab',wR,GRG[2],Zl)
        # bubble at eps^2: vertices are O(eps), propagators at eps^0
        V3=e('abcd,d->abc',S4,n)[:,lp,lp]; Z3=e('abcd,d->abc',Z4,n)   # Z3[a,b,c]=Z_{ab,c}
        Zcd_a=Z3.transpose(2,0,1)[:,lp,lp]; Zac_d=Z3[:,lp,lp]; Zad_c=Zac_d.transpose(0,2,1)
        U1=-Zac_d+Zad_c+Zcd_a; U2=Zad_c
        Dp=Z0[lp,lp]+reg.r1[:,None,None]*I; Dpp=reg.r2[:,None,None]*I
        G0=G[0]; G1=-G0@Dp@G0; G2=2*G0@Dp@G0@Dp@G0-G0@Dpp@G0
        U0=V3[None]+y[:,None,None,None]*Zcd_a[None]
        def bub(Ua,Ub,g,w):
            Ua=np.broadcast_to(Ua,U0.shape);Ub=np.broadcast_to(Ub,U0.shape)
            t=e('qacd,qce->qaed',Ua,GRG[0]); t=e('qaed,qdf->qaef',t,g); return e('q,qaef,qbef->ab',wR*w,t,Ub)
        one=np.ones_like(y)
        T2=T2+bub(U0,U2,G0,one)+bub(U2,U0,G0,one)+bub(U1,U1,G0,y/3)+bub(U0,U0,G1,one)+bub(U0,U1,G1,2*y/3)+bub(U1,U0,G1,2*y/3)+bub(U0,U0,G2,2*y/3)
        ZZ.append(T2.reshape(64)); Z00=T0
    out=np.array(out); ZZ=np.concatenate(ZZ)
    m=LIN['p2']@out[:,0]; q4=LIN['p4']@out[:,1]; q6=LIN['p6']@out[:,2]; zz=LIN['pZ']@ZZ
    res=max(abs(A2@m-out[:,0]).max(),abs(A4@q4-out[:,1]).max(),abs(A6@q6-out[:,2]).max(),abs(AZ@zz-ZZ).max(),
            abs(Z00-np.diag([Z00[0,0]]*4+[Z00[4,4]]*4)).max())
    return dict(mL=m[0],mH=m[1],c4=q4,c6=q6,ZL=Z00[0,0],ZH=Z00[4,4],z=zz,res=res)

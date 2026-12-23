import sys,json,os; sys.path.insert(0,sys.argv[1]); outd=sys.argv[2]; sys.path.insert(0,outd)
from one import *; import verify as v; from fractions import Fraction as Fr
fl=lambda M:np.array([[float(x) for x in r] for r in M])
Bf=tuple(map(fl,v.B)); Af=tuple(map(fl,v.A)); p=.01
# two copies, solve in flag sectors then assemble in sym / antisym of C^6
def twocert(sc):
    B_=(Bf[0],Bf[1],Bf[2]*sc); A_=(Af[0],Af[1],Af[2]*sc); k=1/(20*sc)
    # w-scaled solver: D2 = Dhat2/sqrt(w)
    h=lambda m:(m[0],m[1],m[2]*k)
    r,a,C,ms,st=two_copy(h(A_),p,k*k,B=h(B_)); print('C2',C,r,{x:float(y[1]) for x,y in ms.items()},a)
    al=a@np.diag([1,k])   # T_i = a_i1 D1 + a_i2 Dhat2 = a_i1 D1 + a_i2 k D2
    # full operators on C^6 x C^6
    e=np.eye(6); IB=e[:2]; IA=e[2:]; sB,aB=symanti(2); sA,aA=symanti(4); K=np.kron
    X=[np.zeros((36,36)) for _ in range(3)]
    sw=np.eye(36).reshape(6,6,36).transpose(1,0,2).reshape(36,36)
    for nm,V,wt in (('BBs',sB@K(IB,IB),(1-p)**2),('BBa',aB@K(IB,IB),(1-p)**2),('BA',K(IB,IA),p*(1-p)),('BA',K(IB,IA)@sw,p*(1-p)),('AAs',sA@K(IA,IA),p*p),('AAa',aA@K(IA,IA),p*p)):
        for q in range(3): X[q]+=V.T@st[nm][q]@V*(wt if q==2 else 1)
    secs=[]
    for sg in (1,-1):
        V=[]
        for i in range(6):
            for j in range(i,6):
                if i==j and sg<0: continue
                M=np.zeros((6,6)); M[i,j]+=1; M[j,i]+=sg; V.append(M.ravel()/np.linalg.norm(M))
        V=np.array(V); n=len(V); iu=np.triu_indices(n); ia=np.triu_indices(n,1)
        Y=[V@x@V.T for x in X]; Y[2][abs(Y[2])<1e-17]=0
        secs.append(dict(X1=Y[0][iu].tolist(),X2=Y[1][iu].tolist(),N=Y[2][ia].tolist()))
    return dict(a=al.tolist(),sectors=secs)
json.dump(twocert(1.),open(outd+'/cert_two_copies.json','w'))
json.dump(twocert(.25),open(outd+'/control_two_copies.json','w'))
# one copy
h=lambda m:(m[0],m[1],m[2]/20)
C1,al,x=one_copy(h(Af),p,1/400,B=h(Bf)); print('C1',C1,al)
S,D1,D2=map(fl,(v.S,v.D1,v.D2)); X=[]
for i in range(2):
    c=x[13*i:13*i+13]; M=np.zeros((6,6)); M[:2,:2]=np.tensordot(c[:3],bas(2)[0],1); M[2:,2:]=np.tensordot(c[3:],bas(4)[0],1); X.append(M)
# X_i -> physical: constraint Tr Dhat_j X_i = sw_i delta, W=(1,1/400).  D2 = 20 Dhat2, X2_phys(W=I)= X2
Q=10**10
Xr=[[[Fr(round(float(t)*Q),Q) for t in r] for r in M] for M in X]
Ds=(v.D1,v.D2,v.S)
G=np.array([[float(v.tr2(a_,b_)) for b_ in Ds] for a_ in Ds])
import itertools
def solve3(G,b):
    G=[list(r)+[t] for r,t in zip(G,b)]
    for k in range(3):
        G[k]=[t/G[k][k] for t in G[k]]
        for i in range(3):
            if i!=k: G[i]=[s-G[i][k]*t for s,t in zip(G[i],G[k])]
    return [r[3] for r in G]
Gx=[[v.tr2(a_,b_) for b_ in Ds] for a_ in Ds]
for i in range(2):
    b=[Fr(int(i==j))-v.tr2(D,Xr[i]) for j,D in enumerate(Ds)]; print('defect',[float(t) for t in b])
    for t,D in zip(solve3(Gx,b),Ds): Xr[i]=v.add(Xr[i],v.scal(t,D))
Xf=[fl(M) for M in Xr]; w,U=np.linalg.eigh(S); s=(U*np.sqrt(w))@U.T; si=(U/np.sqrt(w))@U.T
K=1j*s@(Xf[0]@Xf[1]-Xf[1]@Xf[0])@s; l,V=np.linalg.eigh(K); De=np.real(si@((V*abs(l))@V.conj().T)@si)/2
De=(De+De.T)/2+2e-6*np.eye(6); De=[[Fr(round(float(t)*10**9),10**9) for t in r] for r in De]
a=al@np.diag([1,1/20]); a=[[Fr(round(float(t)*10**8),10**8) for t in r] for r in a]; af=fl(a)
Ys={}
for nm,m,sl in (('YB',Bf,1e-5),('YA',Af,2e-3)):
    T=[af[i,0]*m[1]+af[i,1]*m[2] for i in range(2)]; lo,ub,Y=f_mi(T[0],T[1],m[0],iters=40,tol=1e-8); n=len(Y)
    Y=Y+((ub-np.trace(Y))/n+sl)*np.eye(n); print(nm,lo,ub,np.trace(Y)); Ys[nm]=[[str(Fr(round(float(t)*10**8),10**8)) for t in r] for r in Y]
st=lambda M:[[str(t) for t in r] for r in M]
json.dump(dict(X1=st(Xr[0]),X2=st(Xr[1]),Delta=st(De),a=st(a),**Ys),open(outd+'/cert_one_copy.json','w'),indent=0)

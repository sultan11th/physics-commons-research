import sys,os;sys.path.insert(0,sys.argv[1]);os.environ['OMP_NUM_THREADS']='1'
import build as B;from build import *;from ipm import ipm
B.V=V
MF,MP,b,a=setup();n3=int((abs(MP).sum(1)>0).sum())
w=np.exp(2j*np.pi/3);bas=[np.eye(3,dtype=complex)]+[np.array([[w**(b_*r*r+a_*r) for r in range(3)] for a_ in range(3)]).T/np.sqrt(3) for b_ in range(3)]
J=[(0,j,k,l) for j in range(3) for k in range(3) for l in range(3)]
def al(cc):
    VM=np.array([np.stack([bas[x][:,j[x]] for x in range(4)],1) for j in J]);VM=VM.conj() if cc else VM
    return evmon(mons,VM)[:,:,0,0].sum(1).real
al1=(al(0)+al(1))/2
A=ri(evmon(mons,V));g=A@A.T;w_,Q=np.linalg.eigh(g);k=w_>1e-11*w_[-1];Pinv=(Q[:,k]/w_[k])@(Q[:,k].T@A)
O4=orbits(S4);a4=(O4/O4.sum(1,keepdims=True)).T
B.MF=np.vstack([MF[n3:],((al1@a4)@O4)@Pinv]);T3=[(2,0),(1,1),(0,2)]
jobs=[('F',ty) for ty in itertools.product(T3,repeat=4) if list(ty)==sorted(ty)]
with mp.get_context('fork').Pool(12) as p: R=[x for y in p.imap_unordered(work,jobs,chunksize=1) for x in y]
m=len(B.MF)-1;Ts=[r['T'][:m] for r in R];G=sum(T.reshape(m,-1)@T.reshape(m,-1).T for T in Ts);w_,U=np.linalg.eigh(G);k=w_>1e-13*w_[-1];W=(U[:,k]/np.sqrt(w_[k])).T;print('rows',m,k.sum())
X,y,Z=ipm([np.tensordot(W,T,1) for T in Ts],W@b[n3:],[-r['T'][m] for r in R],tol=1e-8,itmax=45)
print('alpha at MUB',-sum((r['T'][m]*-x).sum() for r,x in zip(R,X)),'c',(3+5**.5)/8)

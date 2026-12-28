# Packs a ring state from dmrg_ring.py for verify.py. Usage: python3 pack_state.py in.npz out.npz X step
# Reflection times complex conjugation is a symmetry of the ring, so the right half is the conjugate mirror image of the
# left half and only the left N/2 tensors and the centre matrix are stored. Each right bond state is weighted with its
# Schmidt value and rounded to a multiple of `step`. verify.py measures the energy of the rounded state itself.
import sys,numpy as np
z=np.load(sys.argv[1]);B=z['B'].astype(complex);N,Q,D=map(int,z['info']);X0=B.shape[-1];X=int(sys.argv[3]);st=float(sys.argv[4]);n=N//2
def left(B):                               # left-canonical tensors: list of dict (l,p)->matrix, remainder C[l]
    C={0:np.eye(1,X0,dtype=complex)};A=[]
    for i in range(n):
        new={};T={}
        for r in range(5):
            bl=[(l,(r-l)%5) for l in C];M=np.vstack([C[l]@B[i,l,p] for l,p in bl]);q,R=np.linalg.qr(M);o=0
            for l,p in bl: k=C[l].shape[0];T[l,p]=q[o:o+k];o+=k
            new[r]=R
        A.append(T);C=new
    return A,C
A,C=left(B)
# mirror: site i -> N-1-i, bond charge l -> Q-l, tensors transposed. Mirrored tensor at i takes (l,p) to l+p.
BM=np.zeros_like(B)
for i in range(N):
    for l in range(5):
        for p in range(5): BM[i,l,p]=B[N-1-i,(Q-l-p)%5,p].T.conj()
A2,C2=left(BM)
# state = sum A(l) C[l] C2[Q-l]^dagger. Bond matrix between left half (charge l) and mirrored right half (charge Q-l)
M={l:C[l]@C2[(Q-l)%5].conj().T for l in C}
nr=np.sqrt(sum(np.linalg.norm(m)**2 for m in M.values()));U={};S={}
for l in M: u,s,v=np.linalg.svd(M[l]/nr);U[l]=u;S[l]=s
allS=np.sort(np.concatenate([s for s in S.values()]))[::-1]
print('N Q D',N,Q,D,'lead Schmidt',allS[:4],'charge weights',[round(float((S[l]**2).sum()),6) for l in S],'pair',max(abs(S[l][:10]-S[(Q-l)%5][:10]).max() for l in S))
# push U back through the left half with truncation to X states per charge, tensors weighted with Schmidt values
G={l:U[l][:,:X] for l in U};W={l:S[l][:X] for l in U};out=np.zeros((n,5,5,X,X,2),np.int32);wt=np.zeros((n,5,X))
for i in range(n-1,-1,-1):
    T={(l,p):A[i][l,p]@G[(l+p)%5]*W[(l+p)%5] for l,p in A[i]};ls=sorted({l for l,_ in T});G2={};W2={}
    for l in ls:
        m=np.hstack([T[l,p] for p in range(5)]);u,s,v=np.linalg.svd(m,full_matrices=False);k=min(X,len(s)) if i else 1
        G2[l]=u[:,:k];W2[l]=s[:k]
    for l in ls:
        for p in range(5):
            t=G2[l].conj().T@T[l,p];t=np.rint(np.stack([t.real,t.imag],-1)/st).astype(np.int32);out[i,l,p,:t.shape[0],:t.shape[1]]=t
    for l in W: wt[i,l,:len(W[l])]=W[l]
    G,W=G2,W2
# centre matrix in the basis (left state i of charge l) x (conjugate mirror of left state j of charge Q-l)
# right half vectors: psi = sum_l A_l M_l (mirror A2_{Q-l})^*. Expand the mirrored basis A2 in the basis A: overlap O[l]=A^dagger A2
E={0:np.eye(1,dtype=complex)}
for i in range(n):
    F={}
    for (l,p),a in A[i].items(): r=(l+p)%5;F[r]=F.get(r,0)+a.conj().T@E[l]@A2[i][l,p]
    E=F
Cn=np.zeros((5,X,X),complex)
for l in M:
    m=U[l][:,:X].conj().T@(M[l]/nr)@E[(Q-l)%5].conj().T@U[(Q-l)%5][:,:X];Cn[l,:m.shape[0],:m.shape[1]]=m
print('weight kept by mirror basis',(abs(Cn)**2).sum())
np.savez_compressed(sys.argv[2],T=out,w=wt.astype(np.float32),C=Cn.astype(np.complex64),info=np.array([N,Q,D]),step=np.array(st))

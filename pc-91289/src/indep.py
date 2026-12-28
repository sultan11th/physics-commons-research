"""independent tests, own code for M(P). compares with verify.gram"""
import sys,itertools,numpy as np; sys.path.insert(0,'.'); import verify as v
rng=np.random.default_rng(int(sys.argv[1])); 
def ru(): a=rng.normal(size=4); a/=np.linalg.norm(a); return np.array([[a[0]+1j*a[1],a[2]+1j*a[3]],[-a[2]+1j*a[3],a[0]-1j*a[1]]])
V=np.linalg.qr(rng.normal(size=(16,3))+1j*rng.normal(size=(16,3)))[0]; P=V@V.conj().T; N=v.gram(V,P)
rel=lambda A,B: max(np.abs(a-b).max() for a,b in zip(A,B))/max(np.abs(a).max() for a in A)
re=[a for a,b in N]; im=[b for a,b in N]
u=ru()
for _ in range(3): u=np.kron(u,ru())
N2=v.gram(u@V,u@P@u.conj().T); print('LU invariance',rel(re,[a for a,b in N2]),rel(im,[b for a,b in N2]))
pm=np.arange(16).reshape(2,2,2,2).transpose(2,0,3,1).ravel(); N3=v.gram(V[pm],P[np.ix_(pm,pm)]); print('S4 invariance',rel(re,[a for a,b in N3]),rel(im,[b for a,b in N3]))
J=np.kron(np.kron(np.kron(*[np.array([[0,1],[-1,0]])]*2),np.array([[0,1],[-1,0]])),np.array([[0,1],[-1,0]])); N4=v.gram(J@V.conj(),J@P.conj()@J.T); print('flip',rel(re,[a for a,b in N4]),rel(im,[-b for a,b in N4]))
print('PSD',min(np.linalg.eigvalsh(a+1j*b)[0]/np.abs(a).max() for a,b in N))
# brute force: entry <w_s|M|w_s'> summed over magnetic indices, with explicit 5-body tensors
def cg_vec(j,s,k): return v.TT[v.OFF[j]+s*(j+1)+k].astype(float).reshape((2,)*5)
from math import comb
def brute(t,s,s2):
    tot=0
    R=(P@J.T).reshape((2,)*8)  # indices i(4) j(4)
    VV=V.reshape(2,2,2,2,3)
    for ks in itertools.product(*[range(j+1) for j in t]):
        amp=[]
        for S in (s,s2):
            w=[cg_vec(t[q],S[q],ks[q]) for q in range(4)]
            amp.append(np.einsum('aeimq,bfjnr,cgkos,dhlpt,abcdu,efghijkl,mnopqrst->u',*w,VV,R,R,optimize='greedy') if False else np.einsum(w[0],[0,4,8,12,16],w[1],[1,5,9,13,17],w[2],[2,6,10,14,18],w[3],[3,7,11,15,19],VV,[0,1,2,3,20],R,[4,5,6,7,8,9,10,11],R,[12,13,14,15,16,17,18,19],[20],optimize='greedy'))
        f=np.prod([v.LC[j]//comb(j,k) for j,k in zip(t,ks)]); tot+=f*np.vdot(amp[1],amp[0])   # <w_s|M|w_s'> = amp_s conj(amp_s')
    return tot
k=int(sys.argv[2])
if k<0: sys.exit()
cases=[((1,1,1,3),(0,3,2,1),(4,1,0,3)),((1,1,3,3),(2,1,3,0),(1,0,2,0)),((1,1,1,5),(2,1,3,0),(1,0,2,0)),((1,3,3,3),(2,1,3,0),(1,0,2,3))]
t,s,s2=cases[k%4]; ti=v.TYPES.index(t); m=[v.MU[j] for j in t]; a=np.ravel_multi_index(s,m); b=np.ravel_multi_index(s2,m)
from multiprocessing import Pool
def g(pi): return brute(tuple(t[p] for p in pi),tuple(s[p] for p in pi),tuple(s2[p] for p in pi))
with Pool(4) as p: tot=sum(p.map(g,v.PERM,chunksize=1))
print('brute',t,tot,'gram',N[ti][0][a,b]+1j*N[ti][1][a,b],flush=True)

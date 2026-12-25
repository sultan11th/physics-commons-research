"""Float exploration of the d = 4 dual certificates: minimum Frobenius norm Y for each 4-set of labels."""
import numpy as np, itertools
X=np.roll(np.eye(4),1,axis=0); Z=np.diag([1,1j,-1,-1j])
B=np.array([[1,0],[0,1],[1+1j,0],[0,1+1j]])/np.sqrt(3)
Q=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)@B for a in range(4) for b in range(4)]
P2=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
H=[]
for i in range(4):
    E=np.zeros((4,4),complex);E[i,i]=1;H.append(E)
    for j in range(i):
        E=np.zeros((4,4),complex);E[i,j]=E[j,i]=1/np.sqrt(2);H.append(E)
        E=np.zeros((4,4),complex);E[i,j]=1j/np.sqrt(2);E[j,i]=-1j/np.sqrt(2);H.append(E)
row=np.array([[[np.trace(q.conj().T@h@q@p).real/2 for h in H] for p in P2] for q in Q]) # 16x4x16
tr=np.array([np.trace(h).real for h in H])
inc=[];con=[]
for S in itertools.combinations(range(16),4):
    A=np.concatenate([row[g] for g in S])
    x,*_=np.linalg.lstsq(A.T,tr,rcond=1e-9); r=tr-A.T@x
    if np.linalg.norm(r)>1e-8:
        y=r/(r@tr); Y=sum(c*h for c,h in zip(y,H)); inc.append((np.linalg.norm(Y,2),np.linalg.norm(y),S))
    else:
        assert np.linalg.matrix_rank(A,1e-9)==16
        Ai=np.linalg.inv(A); ks=[];ki=[]
        for g in range(4):
            y=Ai[:,4*g]; ki.append(np.linalg.norm(sum(c*h for c,h in zip(y,H)),2)); ks.append(np.linalg.norm(Ai[:,4*g+1:4*g+4],2))
        con.append((max(ki),max(ks),S))
print(len(inc),len(con)); print(max(inc),max(i[1] for i in inc)); print(max(c[0] for c in con),max(c[1] for c in con))

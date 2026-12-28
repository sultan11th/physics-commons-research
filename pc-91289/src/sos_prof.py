import numpy as np
sg=np.array([np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])],dtype=complex)
wt4=np.sum(np.indices((4,)*4)>0,axis=0)
def pauli(P):
    t=P.reshape((2,)*8)
    for k in range(4): t=np.tensordot(t,sg,axes=([0,4-k],[2,1]))
    return t.real
def prof(r): return np.array([np.sum(r[wt4==j]**2) for j in range(5)])

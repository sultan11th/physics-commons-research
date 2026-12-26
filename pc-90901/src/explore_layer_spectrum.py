import numpy as np, itertools, math
def layer(L,J):
    w=math.exp(-J); K=J/2; Ks=math.atanh(w)
    N=1<<L
    st=np.array(list(itertools.product([1,-1],repeat=L)))
    eq=(st==np.roll(st,-1,1)).sum(1)
    v1=np.exp(-J*eq/2)
    ham=(st[:,None,:]!=st[None,:,:]).sum(2)
    T=v1[:,None]*w**ham*v1[None,:]
    return st,T,K,Ks
for L,J in((3,1.7),(5,1.7),(7,2.5)):
    st,T,K,Ks=layer(L,J); w=math.exp(-J)
    pw=1<<np.arange(L-1,-1,-1)
    idx=lambda s:((1-s)//2)@pw
    flip=idx(-st); shift=idx(np.roll(st,1,1))
    A=np.cosh(2*K)*np.cosh(2*Ks); eps=lambda q:np.arccosh(A-np.cos(q))
    kap=(1-w*w)**(L/2)*math.exp(-K*L)
    for p in(1,-1):
        q=2*np.pi/L*(np.arange(L)+(0 if p==1 else .5))
        pred=[]
        for occ in itertools.product([0,1],repeat=L):
            if sum(occ)%2: pred.append(kap*math.exp(sum(eps(q)*(.5-np.array(occ)))))
        P=np.zeros((1<<L,1<<L)); P[np.arange(1<<L),flip]=1
        proj=(np.eye(1<<L)+p*P)/2
        ev=np.sort(np.linalg.eigvalsh(proj@T@proj))[::-1][:1<<(L-1)]
        pred=np.sort(pred)[::-1]
        print(L,p,'max rel err',np.max(np.abs(ev/pred-1)))
        # momentum check of the band
        U=np.zeros_like(P); U[shift,np.arange(1<<L)]=1
        for m in range(L):
            k=2*np.pi*m/L
            Pk=sum(np.exp(-1j*k*j)*np.linalg.matrix_power(U,j) for j in range(L))/L
            M=Pk@proj@T@proj; M=(M+M.conj().T)/2
            top=np.linalg.eigvalsh(M)[-1]
            Lam=kap*math.exp(eps(q).sum()/2)
            qq=k-(0 if p==1 else np.pi)
            if L<7: print('   mom',m,top/(Lam*math.exp(-eps(qq))))

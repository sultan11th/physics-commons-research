import sys; sys.path.insert(0,'src'); from reduce1 import *
R=pickle.load(open('runs/red_new.pkl','rb')); BL=[(k,w) for k in range(15) for w,_ in R[k]]
def one(seed):
    rng=np.random.default_rng(seed); V,v,P,p=rand_proj(rng); s=symM(evalM(V,v,P,p)); c=2.**-(2*v+4*p)/24
    s=[(a*c/np.outer(n,n)/np.prod([LC[j] for j in t]),b*c/np.outer(n,n)/np.prod([LC[j] for j in t])) for (a,b),n,t in zip(s,NRM,TYPES)]
    re=np.concatenate([(w.T@s[k][0]@w).ravel() for k,w in BL]); im=np.concatenate([(w.T@s[k][1]@w).ravel() for k,w in BL])
    return re,im,pauliA(P/2**p)
if __name__=='__main__':
    t=time.time(); N=int(sys.argv[1])
    with Pool(12) as p: r=p.map(one,range(N),chunksize=5)
    X,Y,A=(np.array([x[i] for x in r]) for i in range(3)); np.save('runs/X.npy',X); np.save('runs/Y.npy',Y); np.save('runs/A.npy',A); print('time',time.time()-t,X.shape)
    ns=[w.shape[1] for _,w in BL]; o=0; 
    for nm,Z in (('even',X),('odd',Y)):
        o=0; G=0; Gn=0
        for n in ns:
            b=Z[:,o:o+n*n]; o+=n*n; sc=np.sqrt(np.mean(np.sum(X[:,o-n*n:o]**2,1))); G=G+b@b.T/sc**2
        e=np.linalg.eigvalsh(G)[::-1]/np.linalg.eigvalsh(G)[-1]; rk=(e>1e-13).sum(); print(nm,'rank',rk,'around',e[rk-3:rk+3],flush=True)

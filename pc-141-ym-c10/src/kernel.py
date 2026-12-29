# Gaussian values: K on the torus (no zero mode) or a large torus; c0 of the cubic observable
import numpy as np, sys, itertools
def Kfun(L):
    k=2*np.pi*np.arange(L)/L; g=np.meshgrid(k,k,k,k,indexing='ij'); D=[np.exp(1j*q)-1 for q in g]; lam=sum(abs(x)**2 for x in D); lam[0,0,0,0]=1
    T={}
    for a in itertools.combinations(range(4),2):
        for b in itertools.combinations(range(4),2):
            col=lambda p,j:D[p[0]]*(j==p[1])-D[p[1]]*(j==p[0])
            s=sum(col(a,j)*np.conj(col(b,j)) for j in range(4))*np.ones_like(lam)/lam; s[0,0,0,0]=0
            T[a,b]=np.fft.ifftn(s).real   # K((x,a),(0,b)) at x
    return lambda p,q:T[p[1],q[1]][tuple((p[0][i]-q[0][i])%L for i in range(4))]
def c0(K,c=(0,1,2)):
    e=lambda i:tuple(int(i==j) for j in range(4)); o=(0,)*4; i,j,k=c
    p=[(o,(i,j)),(e(j),(i,k)),(o,(j,k)),(e(i),(j,k)),(o,(i,k)),(e(k),(i,j))]
    w=[(0,1,1),(0,2,1),(1,2,1),(3,4,-1),(3,5,-1),(4,5,-1)]
    G=np.array([[K(a,b) for b in p] for a in p]); v=np.array([1,1,1,-1,-1,-1])
    return sum(s*t*(G[a,x]*G[b,y]-G[b,x]*G[a,y]) for a,b,s in w for x,y,t in w), abs(G@v).max(), G
if __name__=='__main__':
    for L in (4,6,8,16,24,32):
        K=Kfun(L); o=(0,)*4; f,g,h=(o,(0,1)),(o,(0,2)),(o,(1,2)); print(L,'Kff %.6f Kfg %.6f Kfh %.6f'%(K(f,f),K(f,g),K(f,h)),'c0 %.7f null %.1e'%c0(K)[:2])

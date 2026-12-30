"""Independent test: backward scalar recurrence u_{j-1} = (E u_j - a_j u_{j+1})/a_{j-1}, matching to plane waves.
One chirp F = cos with width 1/4 at B = sqrt(2 log 2): T should be 1/2 where 2p/pi mod 1 is in the two arcs, else 1.
Second test: random allowed contacts obey the finite form of the lower bound. Shares no code with verify.py."""
import numpy as np, sys
def T_back(q,k):
    n=len(q); a=np.concatenate([[1.0],np.exp(-q),[1.0]])
    up=np.exp(-1j*k*(n+2)); u=np.exp(-1j*k*(n+1)); E=2*np.cos(k)     # u_{n+2}, u_{n+1}
    for j in range(n+1,0,-1):
        up,u=u,(E*u-a[j]*up)/a[j-1]
    # now u=u_0, up=u_1 on the left lead (a_0=1): u_j = A e^{-ikj} + C e^{ikj}
    A=(up-u*np.exp(1j*k))/(np.exp(-1j*k)-np.exp(1j*k)); return 1/abs(A)**2
B=np.sqrt(2*np.log(2)); p=np.pi*(np.arange(800)+.5)/800; f=(2*p/np.pi)%1
c0=0.3; w=0.25
for n in (4096,32768,262144):
    N=n//2; m=np.arange(N); F=np.cos(2*np.pi*(c0*m+N*w*(m/N-.5)**2/2)); q=np.empty(n); q[::2]=B/2*(1+F)/np.sqrt(n); q[1::2]=B/2*(1-F)/np.sqrt(n)
    assert q.min()>=0 and q.max()*np.sqrt(n)<=B+1e-12
    T=T_back(q,np.arccos(np.exp(-B/2/np.sqrt(n))*np.cos(p)))
    d=np.minimum(abs(f-c0),abs(f-(1-c0))); I=(d<.1); O=(d>.15)&(abs(p-np.pi/2)<np.pi/2-.2)
    print(n,'inside: median T %.4f, mean|T-1/2| %.4f'%(np.median(T[I]),abs(T[I]-.5).mean()),' outside: mean 1-T %.5f'%(1-T[O]).mean(),flush=True)
rng=np.random.default_rng(1); worst=9
for _ in range(200):
    n=int(rng.integers(2,60)); h=n**-.5; b=rng.uniform(.2,3); q=b*h*(rng.random(n)<.5 if _%2 else rng.random(n))
    P=np.pi*(np.arange(4000)+.5)/4000; lam=np.exp(-q.mean()); d=q-q.mean()
    L=-np.log(T_back(d,P)); worst=min(worst,(d+.5*(np.exp(-2*d)-1)).sum()-(np.sin(P)**2*L).mean())
print('smallest slack of the centred sum rule on 200 random contacts: %.2e'%worst)

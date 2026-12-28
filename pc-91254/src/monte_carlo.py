# Monte Carlo of the physical model from the definition (3D flights), T(L) and gamma(L)
import numpy as np, sys, math
L=float(sys.argv[1]); seed=int(sys.argv[2]); rng=np.random.default_rng(seed); N=400000
def cosdir(n):   # cosine law about local normal: returns (normal, tangential1, axial)
    r=np.sqrt(rng.random(n)); a=2*np.pi*rng.random(n); return np.sqrt(1-r*r), r*np.cos(a), r*np.sin(a)
def flight(x,n): # from a wall point: chord. n inward normal comp cn, tangential ct, axial ca
    cn,ct,ca=cosdir(n); d=2*cn/np.maximum(cn*cn+ct*ct,1e-300); return ca*d, d
# T: inject at left aperture
r=np.sqrt(rng.random(N)); cn,c1,c2=cosdir(N); # axial=cn, position (r,0)
q=c1*c1+c2*c2; B=r*c1; d=(-B+np.sqrt(B*B+q*(1-r*r)))/np.maximum(q,1e-300); x=cn*d
T=(x>L).sum(); x=x[x<L]
while len(x):
    s,_=flight(x,len(x)); x=x+s; T+=(x>L).sum(); x=x[(x>0)&(x<L)]
# gamma: survival with clock, start from wall uniformly, times of death
x=rng.random(N)*L; t=np.zeros(N); D=[]
while len(x):
    s,d=flight(x,len(x)); y=x+s; out=(y<=0)|(y>=L); fr=np.where(y>=L,(L-x)/np.where(s==0,1,s),np.where(y<=0,-x/np.where(s==0,1,s),1.)); t=t+d*fr
    D.append(t[out]); x=y[~out]; t=t[~out]
D=np.sort(np.concatenate(D)); 
print(L,"T",T/N,"+-",math.sqrt(T/N*(1-T/N)/N), end=" ")
t0=float(sys.argv[3]); E=D[D>t0]-t0; print("gamma",1/E.mean(),"+-",1/E.mean()/math.sqrt(len(E)),"n",len(E))

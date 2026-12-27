# Floating point tests of Lemmas 2, 3, 4 and 7 on a grid of complex and real b. Run from the folder of verify.py: python3 -I src/test_sector_bounds.py src
# K, G and tau are those of the linear equation. float_solver.py solves the original equation, fc converts its values at X.
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np,float_solver as fl
bad=False
def check(name,v,lim):
    global bad
    ok=v<=lim*(1+1e-6);bad|=not ok;print('   %-58s %.4g  (limit %.4g) %s'%(name,v,lim,'ok' if ok else 'VIOLATED'))
def solve(d,b):
    mu=2/(d-2);D,tau,G,K,_=fl.D(1/d,b,NF=110,N=45,full=True,s0=-24);fc=(1+b)/(1+b*(2+mu)**(-1/(1+mu)))**2;return D,tau,fc*G,fc*K
for d in (4,5,10,46,400):
    mu=2/(d-2);print('d =',d)
    v=np.concatenate([np.arange(-12,14,0.05)+1j*eta for eta in (0.25,0.5,0.75,1.0)]);u=np.log1p(np.exp(v));k=abs(u)<14;v=v[k];u=u[k];b=u*u;B=abs(b);D,tau,G,K=solve(d,b);big=B>=1
    check('Lemma 4(a): max |D| B/D_2, complex b',(abs(D)*B)[big].max()/5.9e8,1)
    check('Lemma 4(b): max |D|/(2A_0^2+2k^2 tau+^2), complex b',(abs(D)/(2*124.8**2+2*11.37**2*np.minimum(4/mu,14.63/B)**2))[~big].max(),1)
    check('Section 3: max |G(X)| exp(-1.55|Im u|), |b|>=1',(abs(G)/np.exp(1.55*abs(u.imag)))[big].max(),1)
    R=np.where(big,4*B,4.0);k=R<190;tB=solve(d,B[k]+0j)[1].real;tR=solve(d,R[k]+0j)[1].real
    check('Lemma 2: max of left side/right side of (7)',(abs(tau[k]-tR)*np.cos(np.angle(b[k])/2)*(R-B)[k]/(abs(R-b)[k]*(tB-tR))).max(),1)
    B=np.logspace(-6,2.2,80);D,tau,G,K=solve(d,B+0j);tau=tau.real;G=G.real;K=K.real;h=tau+np.log(B)
    check('Lemma 3: max tau+log B, B>=1',h[B>=1].max(),10.592);check('Lemma 3: max -(tau+log B), B>=1',-h[B>=1].min(),2.819);check('Lemma 3: max tau B, B<=1',(tau*B)[B<=1].max(),14.63)
    check('Lemma 2: max tau mu/4',(tau*mu/4).max(),1);k=B<=1
    check('Lemma 7: max D/D_0, b<=1',D.real[k].max()/((4/mu+2-np.log(1+mu))**2+np.pi**2),1);check('Lemma 7: max |G(X)|, b<=1',abs(G[k]).max(),1);check('Lemma 7: max K(X)/(2-log m), b<=1',K[k].max()/(2-np.log(1+mu)),1);check('Lemma 7: max -K(X), b<=1',-K[k].min(),0)
print('FAIL' if bad else 'PASS')

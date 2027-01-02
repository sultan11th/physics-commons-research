# Finite-Q sizes for k=3, theta=pi/10: largest nonzero Fourier coefficient of f_S with |S| = Q^(2/3)/log Q, and the large-Q formula Phi(alpha).
import math, numpy as np
a3=2.5747; k=3
for Q in (100003,400009,1000003,4000037,16000057):
    n=2*int(Q**(2/3)/math.log(Q)/2); j0=-(-Q//20)+1; J=np.arange(j0,(Q-1)//2+1); out=[]
    for seed in (1,2,3):
        sel=np.random.default_rng(seed).choice(J,n//2,replace=False); a=np.zeros(Q); a[sel]=1; a[Q-sel]=1
        c=np.abs(np.fft.rfft(a)[1:])/n; l=np.arange(1,len(c)+1); out.append((c*np.abs(np.sinc(l/Q))).max())
    print(f"Q={Q} |S|={n} lambda_*={min(out):.3f}..{max(out):.3f} (limit at most 0.111)  4*a_3*lambda_*^2={4*a3*min(out)**2:.2f}..{4*a3*max(out)**2:.2f}",flush=True)
po=lambda c,i: math.exp(-c)*c**i/math.factorial(i)
for al in (2.5748,2.6,2.7,2.75,2.8,2.9,3.0):
    p=1.0
    for _ in range(200000): p=1-sum(po(2*al*p,i) for i in range(k))
    c=2*al*p; Phi=sum(i/k*po(c,i) for i in range(k))+p-2*al*p/k+al*p*p/k
    print(f"alpha={al}: p={p:.4f}, large-Q value of Sigma/log Q = {Phi:.4f}")

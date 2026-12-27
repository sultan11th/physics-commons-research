"""Partial sums of the power of finite sample loops (floating point, sampled directions).
Usage: python3 -I src/total_power.py DIR_OF_VERIFY K q lmax P directions"""
import sys; sys.path.insert(0,sys.argv[1]); a=sys.argv[2:]; sys.argv=sys.argv[:1]
import numpy as np, verify as V
K,q,lmax,P,nd=map(int,a); F=V.Finite(K,q,P=P); om=V.sphere(nd); f=np.linalg.svd(om[:,None,:])[2][:,1:]; low=hi=0; per=[]
for l in range(1,lmax+1):
    j=l*V.n*F.M; x=np.einsum('oik,ok->oi',f,F.IA(j,om)); y=np.einsum('oik,ok->oi',f,V.IB(l,om))
    g=8*np.pi*j*j*4*np.pi*(abs(x[:,0]*y[:,0]-x[:,1]*y[:,1])**2+abs(x[:,0]*y[:,1]+x[:,1]*y[:,0])**2).mean(); per.append(g)
    if l*V.n<=K: low+=g
    else: hi+=g
print('K',K,'q',q,'N',F.N,'P',P,'directions',nd,'harmonics with l n<=K: %.2e'%low,'next ones up to l=%d: %.2e'%(lmax,hi),'per l',' '.join('%.1e'%v for v in per))

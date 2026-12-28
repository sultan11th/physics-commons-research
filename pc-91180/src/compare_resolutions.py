import importlib.util,sys
import numpy as np
sp=importlib.util.spec_from_file_location('V',sys.argv[1]); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
N1,N2=int(sys.argv[2]),int(sys.argv[3]); S=[V.solve(n) for n in(N1,N2)]; ch=V.quint(N1); q1,q2=S[0][4],S[1][4]; print("q",q1,q2,"d ~ %.2e"%abs(q1-q2))
ex=np.r_[S[0][2],S[1][2]]; C=np.zeros((N2+2,len(ex))); C[:N1+2,:len(S[0][2])]=-ch[:,None]*S[0][1]; C[:,len(S[0][2]):]=S[1][1]
G=V.Hn(ex); n=G.nm(C); L=np.arange(N2+2.); lam=L*(L+1)
n_z=G.nm(C+np.c_[q1*S[0][3] if N1==N2 else np.r_[q1*S[0][3],np.zeros((N2-N1,S[0][3].shape[1]))],-q2*S[1][3]]); m=L<=N1
print('|z|_{l>=2} %.2e   |grad zeta| %.3e'%(np.sqrt(np.sum(n_z[2:N1+2]**2)),np.sqrt(np.sum((lam*n*n)[L<=.9*N2]))))
E1=C@G.E; mu=np.array([0,1e-5,1e-4,3e-4,1e-3,3e-3,.01,.03,.1,-1e-4,-1e-3,-.01,-.1]); P=V.leg(N2+1,mu); D=np.zeros_like(P); D[1:]=L[1:,None]*(P[:-1]-mu*P[1:])/(1-mu*mu); tp=V.quint(N2)
g=(D*(tp*np.sqrt(2*L+1))[:,None]).T@E1; print('local sup of |zeta_mu| %.3e'%np.max(np.sqrt(np.sum(g*g,1))),np.sqrt(np.sum(g*g,1)).round(5))

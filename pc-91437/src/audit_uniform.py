# uniform-grid convergence of the discrete game at large e, no graded grid at all
import sys,numpy as np; from scipy.optimize import linprog
N=int(sys.argv[1]); e=float(sys.argv[2]); X=2*np.pi*np.arange(N)/N; n=np.arange(1,200001)
G=2*np.array([np.sum(np.sin(n*k*2*np.pi/N)/n**2) for k in range(N)])
b=np.cos(2*X)-3e-6*np.cos(X)+.5*np.sin(X); db=-2*np.sin(2*X)+3e-6*np.sin(X)+.5*np.cos(X)
i=np.arange(N); A=b[None,:]-b[:,None]+e*G[(i[:,None]-i[None,:])%N]
r=linprog(db,A_ub=-A,b_ub=np.full(N,1e-11),A_eq=np.ones((1,N)),b_eq=[1],bounds=(0,None),method='highs'); print(N,e,r.status,r.fun)

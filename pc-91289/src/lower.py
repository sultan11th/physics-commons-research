import numpy as np,sys; sys.path.insert(0,'src'); from quad import W,wt,Wc; from math import comb; from scipy.optimize import linprog; from fractions import Fraction as Fr; import json
Xs=[]
for s in (1,2,3,4):
    z=np.load('runs/fstar2_%d.npz'%s)
    for x,w in zip(z['X'],z['w']):
        if np.any(x): G=(x[:96]+1j*x[96:]).reshape(2,16,3); n=np.sqrt(np.linalg.norm(G[0]@G[1].conj().T)); u,sv,vh=np.linalg.svd(G[0]@G[1].conj().T); ss=np.sqrt(sv[:3]/np.linalg.norm(sv)); Xs.append((u[:,:3]*ss,vh[:3].conj().T*ss))
q=2**26; Xs=[tuple(np.round(a.real*q)+1j*np.round(a.imag*q) for a in x) for x in Xs]
def pj(x): X=x[0]@x[1].conj().T/q**2; v=Wc@X.ravel(); return np.array([np.sum(abs(v[wt==j])**2) for j in range(5)])/16
V=np.array([pj(x) for x in Xs]).T; print(V.shape)
for F in (.6580366562,.6580366561,.658036656,.658036655):
    t=np.array([comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)]); m=V.shape[1]
    r=linprog(np.zeros(m),A_eq=V*1e3,b_eq=t*1e3,bounds=[(0,None)]*m,method='highs-ds',options=dict(primal_feasibility_tolerance=1e-10)); print(F,r.status,None if r.status else [(i,round(w,7)) for i,w in enumerate(r.x) if w>0])
    if r.status==0:
        I=[i for i in range(m) if r.x[i]>0]; print('refit',len(I),np.linalg.lstsq(V[:,I],t,rcond=None)[0]); 
        if len(I)==5:
            json.dump(dict(F=str(Fr(str(F))),scale=q,X=[[[[int(a.real),int(a.imag)] for a in row] for row in M] for i in I for M in Xs[i]]),open('runs/lower.json','w')); print('saved'); break

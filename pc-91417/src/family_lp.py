"""Explicit screen family. R=P+Q*sqrt(4cos^2u-1), P=sum p_f cos(fu) (f<=D), Q=sum q_f cos(fu) (f<=D-1), step st.
Unknowns are scaled. Minimise sup|R| on the band for R(0)=e^{aD}, subject to class positivity on Re u=0.
usage: family_lp.py D st out.json"""
import sys,json,numpy as np
from scipy.optimize import linprog
D=float(sys.argv[1]); st=float(sys.argv[2]); a=np.arccosh(2)
fr=lambda E:np.array([k*st for k in range(int(round(E/st))+1)])
fp,fq=fr(D),fr(D-1); n1,n2=len(fp),len(fq); n=n1+n2
m=int(round(2/st))
mar=float(sys.argv[4]); nu=int(40*D); u=np.pi/3+np.pi/6*(1-np.cos(np.linspace(0,np.pi,nu)))
s=np.sqrt(np.maximum(0,1-4*np.cos(u)**2))
Pc=np.cos(np.outer(u,fp)); Qc=np.cos(np.outer(u,fq))*s[:,None]
rows=[];b=[]
for t in np.arange(64)*2*np.pi/64: rows.append(np.hstack([np.cos(t)*Pc,np.sin(t)*Qc])); b.append(np.ones(len(u)))
v=np.r_[np.linspace(0,5,601),np.linspace(5.1,14,60)]; g=np.sqrt(4*np.cosh(v)**2-1)
cls=np.zeros((m,len(v),n))
def add(col,f,shift,mult):
    for sg in ((1,-1) if f>0 else (1,)):
        x=sg*f+shift                      # leading exponent e^{x v}, class of x mod 2
        j=int(round((D-x)/st))%m          # class j: x=D-j*st mod 2
        cls[j][:,col]+=mult*np.exp((sg*f)*v-(D-j*st)*v)*(0.5 if f>0 else 1)
for i,f in enumerate(fp): add(i,f,0,1.0)
for i,f in enumerate(fq): add(n1+i,f,1,g)
for j in range(m):
    # normalise rows (positivity is scale free)
    M=cls[j]; k=np.abs(M).max(1,keepdims=True); rows.append(-M/k); b.append(-mar/k[:,0])   # margin mar in absolute size
A=np.vstack(rows); b=np.concatenate(b)
obj=-np.r_[np.ones(n1),np.sqrt(3)*np.ones(n2)]*np.exp(-a*D)
R=linprog(obj,A_ub=A,b_ub=b,bounds=[(None,None)]*n,method='highs',options=dict(time_limit=50,primal_feasibility_tolerance=1e-9))
if R.status and R.x is None: print(D,st,R.message); sys.exit()
y=R.x; mx=np.hypot(Pc@y[:n1],Qc@y[n1:]).max()
print('D',D,'step',st,'vars',n,'bound',mx/(-R.fun),'max|coef|',abs(y).max(),R.message[:40],flush=True)
json.dump(dict(D=D,step=st,p=list(y[:n1]),q=list(y[n1:]),bound=mx/(-R.fun)),open(sys.argv[3],'w'))

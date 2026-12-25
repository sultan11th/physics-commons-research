"""Build the trapping polygon for the explicit cell (floating point, the checker verifies it independently).
usage: python3 -I make_certificate.py OUTPUT.json"""
import sys, json, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
n=12; rP,rQ=1/50,1/4; P,Q=rP**n,rQ**n; a,b,c=1.0,0.97,1.0; L=np.pi/n
def G(s,ph):                       # U_s - i U_phi
    z=np.exp(n*(s+1j*ph)); r2=np.exp(2*s)
    return 1-2*r2/(1-r2)-c*n*z+a*n*z/(z-P)-b*n*z/(z-Q)
sP=np.log(rP)
s0=brentq(lambda s:G(s,0.).real,sP-1.5,sP-1e-6)   # saddle on the hole axis
rim=max(brentq(lambda s:G(s,p).real,-.75,-.3) for p in np.linspace(0,L,201))
st=s0+.3*(sP-s0)
def f(t,y,slip=.003):
    v=G(y[0],y[1]); us,up=v.real,-v.imag; h=np.hypot(us,up)+1e-12
    sn=min(.7,slip*(1+h/8)/h); cs=np.sqrt(1-sn*sn)
    return [(us*cs+up*sn)/h,(-us*sn+up*cs)/h]
sc=rim+.005
ev=lambda t,y:np.inf if y[0]<-.55 else y[1]-L/2
ev=lambda t,y:y[1]-L/2 if y[0]>-.55 else -1.
ev.terminal=True
sol=solve_ivp(f,[0,8],[st,1e-3*L],method='LSODA',rtol=1e-8,atol=1e-10,events=ev,dense_output=True)
print(len(sol.t),sol.t[-1],np.exp(sol.y[0,-1]),sol.y[1,-1]/L,flush=True)
T=sol.t[-1]; t=np.linspace(0,T,20001); Y=sol.sol(t)
V=[(st,0.0)]; i=0
# greedy polygon: keep the outward normal derivative below a third of the slip on every edge
def good(i,j):
    d=Y[:,j]-Y[:,i]; k=np.linspace(0,1,41); s=Y[0,i]+k*d[0]; p=Y[1,i]+k*d[1]
    v=G(s,p); l=np.hypot(*d); nrm=(d[1]/l,-d[0]/l)       # region lies to the left of the direction of travel
    dn=v.real*nrm[0]-v.imag*nrm[1]
    return (dn<-.0012*(1+np.abs(v)/8)).all()
V.append(tuple(Y[:,0]))
while i<20000:
    lo,h=i+1,1
    if not good(i,lo): raise SystemExit(('bad step',i,Y[:,i]))
    while h<=256 and lo+h<=20000 and good(i,lo+h): lo+=h; h*=2
    while h>=1:
        if lo+h<=20000 and good(i,lo+h): lo+=h
        h//=2
    j=lo
    V.append(tuple(Y[:,j])); i=j
V.append((sc,V[-1][1])); V.append((sc,L))
out=[["%.9f"%s,"%.9f"%(p/L)] for s,p in V]
json.dump(dict(description="U = s + log(1-e^{2s}) - c Re zeta + a log|zeta-P| - b log|zeta-Q|, zeta = -z^n = exp(n(s+i phi)), vertices (s, q) with q = n phi/pi",
  n=n,rP="1/50",rQ="1/4",a="1",b="97/100",c="1",logC="-29.575291",claimed_bound="0.037",polygon=out),open(sys.argv[1],'w'),indent=0)
print(len(out),'vertices, saddle r',np.exp(s0),'rim',np.exp(rim),'first',out[0],out[1],'last',out[-2],out[-1])

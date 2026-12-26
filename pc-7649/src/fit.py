"""Independent numerical test in double precision (needs numpy). Gauss-Newton for h = 1 + eps cos(nq) + sum a_k cos(kq), k odd multiples of n,
with Lambda_h constant. Jacobian from the envelope formula, singular values below rcond are cut. usage: fit.py P Q n eps modes rcond. Prints the spread of Lambda on a second, finer grid."""
import sys, numpy as np
P,Q,n=map(int,sys.argv[1:4]); eps=float(sys.argv[4]); M=int(sys.argv[5]); mu=np.pi*P/Q
ks=n*(2*np.arange(M)+1); a=np.zeros(M); a[0]=eps
r=np.arange(1,Q); inv=np.array([sum(np.cos(2*np.pi*r*m/Q)/(2*np.sin(mu)*np.sin(np.pi*r/Q)**2))/Q for m in range(Q)])
Ainv=np.array([[inv[(i-j)%Q] for j in range(Q)] for i in range(Q)])
def crit(a,th):
    x=np.zeros((Q,len(th)))
    for _ in range(300):
        f=th+2*mu*np.arange(Q)[:,None]+x; f=np.vstack([f,f[:1]+2*np.pi*P]); q=(f[1:]+f[:-1])/2; d=(f[1:]-f[:-1])/2
        u=q[...,None]*ks; h=1+np.cos(u)@a; h1=-np.sin(u)@(a*ks); S1=h1*np.sin(d)-h*np.cos(d); S2=h1*np.sin(d)+h*np.cos(d)
        dx=Ainv@(np.roll(S2,1,0)+S1); x=x+dx
        if abs(dx).max()<1e-15: break
    return q,d,(2*h*np.sin(d)).sum(0)
def spread(a,m=997): L=crit(a,np.arange(m)*2*np.pi/m)[2]; return L.max()-L.min()
per=Q*n*(1 if Q%2 else 1); G=8*M+40; th=(np.arange(G)+.5)*np.pi/(per*G)*1.0      # half period of the even function Lambda
out=[spread(a)]
for it in range(8):
    q,d,L=crit(a,th); J=(2*np.sin(d)[...,None]*np.cos(q[...,None]*ks)).sum(0)[:,1:]; J=J-J.mean(0); W=np.minimum(1,1.0*np.exp(-0.03*(ks[1:]-n)))   # weight prefers low modes
    da=np.linalg.lstsq(J*W,-(L-L.mean()),rcond=float(sys.argv[6]))[0]*W; a[1:]+=da; out.append(spread(a))
print("p/q=%d/%d n=%d eps=%g modes=%d rcond=%s spread:"%(P,Q,n,eps,M,sys.argv[6])," ".join("%.1e"%v for v in out)," sum|a_k| k^2 beyond n: %.2e"%(abs(a[1:])*ks[1:]**2).sum()," last 3 modes:",a[-3:])

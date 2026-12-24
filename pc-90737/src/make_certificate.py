"""Search for multipliers and cells. Writes certificate.json. The checker never runs this file."""
import sys,json,time,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from enclose import *
from scipy.optimize import minimize
t=Q(1,10); TARGET=Q(1,50); RMIN=Q(1,200); FMAX=Q(102,100)
n=28; x=(np.arange(n)+.5)*np.pi/n
i,j,k,mult=tri(n); mult=mult/n**3
def Ff(ka,la,rho,f):
    P=min(1,np.arccos(max(-1,1-3/ka))/np.pi); y=x*P
    W=np.sin(y[i])**2+np.sin(y[j])**2+np.sin(y[k])**2; g=(np.cos(y[i])+np.cos(y[j])+np.cos(y[k]))/3
    de=f*rho*rho; D=1-2*rho; G=rho*(1-rho)+de; M=6*D*D*(1-g)+12*G+12*D*np.sqrt(de)+24*G*G*abs(g)
    th=np.maximum(1-ka*(1-g),0); q=th*M/(la*W); a=q/(D+np.sqrt(D*D+3*q)+1e-300); s=a*(2*th-la*W/M*D*a)/3; tau=.1*rho*rho
    return ((mult*(s+tau*th**2/(2*la*W))).sum()*P**3+ka*(rho*rho-de+tau*.1155)+.75*la*G)/rho
Th=lambda k:1+3*max(0,1-2*k/3)+3*max(0,1-4*k/3)+max(0,1-2*k)
def mult_opt(rho,f):
    ob=lambda v:-(1-Ff(np.exp(v[0]),np.exp(v[1]),rho,f))/Th(np.exp(v[0]))
    r=min((minimize(ob,v0,method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-5)) for v0 in ([np.log(.5/rho),-1.],[np.log(.3/rho),-1.5])),key=lambda r:r.fun)
    return Q(round(float(np.exp(r.x[0]))*1000),1000),Q(round(float(np.exp(r.x[1]))*1000),1000),-r.fun
FC=[Q(1,50),Q(1,20),Q(1,10),Q(1,5),Q(7,20),Q(1,2),Q(7,10),Q(17,20),FMAX]
def strip(r0,r1):
    out=[]; f0=Q(0)
    while f0<FMAX:
        done=False
        for f1 in [f for f in FC[::-1] if f>f0]+[f0+Q(1,100),f0+Q(1,400)]:
            if f1>FMAX: continue
            ka,la,c=mult_opt(float(r1),float(f0+(f1-f0)/4))
            if c<float(TARGET): continue
            for N in (40,80,150):
                F,cc=bound((r0,r1,f0,f1,ka,la,N),t)
                if cc>=TARGET: done=True; break
                if cc<TARGET-(Q(1,25) if N==40 else Q(12,1000)): break
            if done: break
        if not done: return None
        out.append((r0,r1,f0,f1,ka,la,N)); f0=f1
    return out
if __name__=='__main__':
    r1=Q(1,2); w=Q(1,200); cells=[]; T=time.time()
    while r1>RMIN:
        r0=max(RMIN,Q(int(r1*(1-w)*10**5),10**5)); s=strip(r0,r1)
        if s is None:
            w=w*3/5; print('narrow',float(r1),float(w),flush=True)
            if w<Q(1,3000): sys.exit('stuck')
            continue
        cells+=s; print(round(time.time()-T),float(r0),float(r1),len(s),[(float(c[3]),c[6]) for c in s],flush=True); r1=r0; w=min(w*Q(3,2),Q(1,5))
    json.dump(dict(t=str(t),target=str(TARGET),rho_min=str(RMIN),f_max=str(FMAX),cells=[[str(z) for z in c] for c in cells]),open(sys.argv[1],'w'),indent=0)
    print('cells',len(cells),'seconds',time.time()-T)

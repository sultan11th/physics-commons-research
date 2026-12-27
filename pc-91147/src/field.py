import numpy as np, sys
from scipy.special import jv
from scipy.optimize import minimize_scalar
def run(R,corr,w=3.0,sg=1):
    r=minimize_scalar(lambda m:-jv(m,R)**2,bounds=(R-1.6*R**(1/3),R-0.1*R**(1/3)),method='bounded',options=dict(xatol=1e-10)); nu=r.x; J0=jv(nu,R)
    W=w*R**(1/3); ls=np.arange(int(np.ceil(nu-W-.5)),int(np.floor(nu+W-.5))+1); lmax=ls[-1]
    nt=int(1.6*lmax)+20; nt+=nt%2; npz=2*(int(1.6*lmax)+20)
    z,wt=np.polynomial.legendre.leggauss(nt); s=np.sqrt(1-z*z); th=np.arccos(z); ph=2*np.pi*np.arange(npz)/npz
    X=s[:,None]*np.cos(ph); Y=s[:,None]*np.sin(ph); Z=z[:,None]*np.ones(npz); q1=np.sqrt(Y*Y+Z*Z); S1=np.arctan2(q1,X)
    kap=2**(2/3)*1.018792971647471; h=R**(-2/3)
    F0=kap*(Z*Z+1.5-.75*Z*Z/q1**2) if corr else 0*Z
    K=Z*(1+h*F0/2)*np.exp(1j*nu*S1)/nu
    G=(s[:,None]*(1+h*F0/2)*np.exp(1j*nu*th)[:,None]+(sg*1.5*kap*h*Y/q1*np.exp(1j*nu*S1) if corr else 0))/nu
    M=lmax+1; ms=np.arange(0,M+1)
    # normalized P_lm, mean over sphere (dsigma) =1 : sum via 1/2 int dz
    P={}; pm=np.zeros((M+1,nt)); logs=np.log(s)
    # start P_mm = sqrt((2m+1)!!/(2m)!!) s^m
    lc=np.concatenate([[0],np.cumsum(.5*np.log((2*ms[1:]+1)/(2*ms[1:])))])
    Pmm=np.exp(lc[:,None]+ms[:,None]*logs)
    p0=np.zeros((M+1,nt)); p1=np.zeros((M+1,nt))
    for l in range(0,lmax+1):
        m=ms[:l]; new=np.zeros((M+1,nt))
        if l>0:
            a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt((2*l+1)*((l-1)**2-m*m)/((2*l-3)*(l*l-m*m))) if l>1 else 0*m
            new[:l]=a[:,None]*z*p1[:l]-b[:,None]*p0[:l]
        new[l]=Pmm[l]; p0,p1=p1,new
        if l>=ls[0]: P[l]=new
    def fc(F): return np.fft.fft(F,axis=1)/npz
    fK,fG=fc(K),fc(G); out={k:np.zeros((nt,npz),complex) for k in('r','Kt','Kp','Gt','Gp')}; norm=0
    for l in ls:
        ll=l*(l+1); jm=jv(l+.5,R)/J0; dj=.5*(jv(l-.5,R)-jv(l+1.5,R))/J0+jm/(2*R)
        Pl=P[l]; up=np.zeros_like(Pl); up[:-1]=Pl[1:]; dn=np.zeros_like(Pl); dn[1:]=Pl[:-1]; dn[0]=-Pl[1]
        # dP/dth = .5*( sqrt((l+m)(l-m+1)) P_{m-1} - sqrt((l-m)(l+m+1)) P_{m+1} ) for P without CS phase: dP_m/dth = .5( c- P_{m-1} - c+ P_{m+1})
        cm=np.sqrt(np.maximum((l+ms)*(l-ms+1),0)); cp=np.sqrt(np.maximum((l-ms)*(l+ms+1),0))
        dP=.5*(cm[:,None]*dn-cp[:,None]*up)
        for sgn in (1,-1):
            mm=ms if sgn==1 else ms[1:]
            idx=(sgn*mm)%npz
            for f,tag in ((fK,'K'),(fG,'G')):
                co=.5*np.einsum('t,tm,mt->m',wt,f[:,idx],Pl[mm]); norm+=ll*np.sum(abs(co)**2)
                val=(co[:,None]*Pl[mm]).T; dv=(co[:,None]*dP[mm]).T; pv=(1j*sgn*mm*co)[None,:]*Pl[mm].T/s[:,None]
                if tag=='K': out['r'][:,idx]+=ll/R*jm*val; out['Kt'][:,idx]+=dj*dv; out['Kp'][:,idx]+=dj*pv
                else: out['Gt'][:,idx]+=jm*dv; out['Gp'][:,idx]+=jm*pv
    o={k:np.fft.ifft(v,axis=1)*npz for k,v in out.items()}
    # L G = -i w x grad G : w x th = ph, w x ph = -th
    Er=o['r']; Et=o['Kt']+1j*o['Gp']; Ep=o['Kp']-1j*o['Gt']
    I=(abs(Er)**2+abs(Et)**2+abs(Ep)**2)/norm
    mean=.5*np.sum(wt*I.mean(1)); d=(1-I)*R**(2/3)
    dist=np.minimum(q1,s[:,None]*np.ones(npz)); far=dist>.3
    i=np.unravel_index(d.argmax(),d.shape)
    print(f"R={R} corr={corr} sg={sg} norm={norm:.6f} mean_def={(1-mean)*R**(2/3):.4f} maxdef={d.max():.4f} at z={z[i[0]]:.3f},x={X[i]:.3f} far:max={d[far].max():.4f} min={d[far].min():.4f}",flush=True)
if __name__=='__main__': run(float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]))

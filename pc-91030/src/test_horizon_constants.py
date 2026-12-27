# floating point test of the constants in Sections 3 and 4: direct integration beyond the horizon at complex b=u^2 with u=log(1+e^v).
# Run from the folder of verify.py: python3 -I src/test_horizon_constants.py . Prints the largest value found next to the stated bound.
import numpy as np
from scipy.integrate import solve_ivp
mx={k:0.0 for k in ('kG 0.922','k1 0.951','Khat 1.06','flux 1.225','eK 6.46','J 1.55','growth 1','chi2 1.5','dchi2 7.5','chiX 1')};pqmin=9
for d in (4,5,8,46,400):
    e=1/d;lam=1-2*e;mu=2*e/lam;m=1+mu;X=2+mu;n0=(1-e)/2
    q=lambda x:n0*x**(-lam-1)*((x+mu)/(X-x))**2;pa=lambda x:(x-1)*((x+mu)/(X-x))**2
    xx=1+(np.linspace(0,1,20001)[1:]**2)*(X-1);J=np.sqrt(n0)*np.sum(2*np.sqrt(X-1)/20000*((1+((np.arange(20000)+.5)/20000)**2*(X-1))**(e-1)));mx['J 1.55']=max(mx['J 1.55'],J)
    for eta in (0.0,0.5,1.0):
        for xi in (-6.,-2.,-.5,.3,1.,2.,4.,7.):
            u=np.log1p(np.exp(xi+1j*eta));b=u*u;B=abs(b);t0=1e-10;q1=q(1.0);tb=1/(8*max(1,B));Nn=max(1.,B)
            f=lambda x,y:[-y[1]/pa(x),b*q(x)*y[0],-y[3]/pa(x),b*q(x)*y[2]]
            y0=np.array([1-b*q1*t0,b*q1*t0,-np.log(t0),1+b*q1*t0*(1-np.log(t0))],complex);x2=1+m/2;xe=X-1e-4
            g=lambda z,y:[v*(np.exp(z)) for v in f(1+np.exp(z),y)]                     # z=log t
            ts=np.log(np.concatenate([np.geomspace(1e-6,tb,25),[x2-1,xe-1]]));r=solve_ivp(g,(np.log(t0),ts[-1]),y0,t_eval=ts,method='DOP853',rtol=1e-10,atol=1e-12)
            t=np.exp(ts[:25]);G,fG,K,fK=r.y
            mx['kG 0.922']=max(mx['kG 0.922'],(abs(G[:25]-1)/(B*t)).max());mx['k1 0.951']=max(mx['k1 0.951'],abs(K[:25]/G[:25]+np.log(t)).max())
            Kh=K+G*np.log(tb);fh=fK+fG*np.log(tb);mx['Khat 1.06']=max(mx['Khat 1.06'],abs(Kh[24]));mx['flux 1.225']=max(mx['flux 1.225'],abs(fh[24]))
            PW=lambda x:pa(x)*q(x);pqmin=min(pqmin,Nn*PW(1+tb));en=lambda i,F,P:np.sqrt(abs(F[i])**2+abs(P[i])**2/(Nn*PW(1+np.exp(ts[i]))));eK=en(24,Kh,fh);mx['eK 6.46']=max(mx['eK 6.46'],eK)
            rate=abs(u.imag) if B>=1 else np.sin(1.0);gr=np.exp(rate*J)
            for F,P,s in ((G,fG,1.0),(Kh,fh,eK)):
                mx['growth 1']=max(mx['growth 1'],en(25,F,P)/(gr*s),en(26,F,P)/(gr*s))
                if B>=1:
                    Mp=en(25,F,P);L=2*x2*m/((x2+mu)*(X-x2));c=P[25]/3;dc=b*x2*q(x2)*F[25]/3-L*c
                    mx['chi2 1.5']=max(mx['chi2 1.5'],abs(c)/np.sqrt(B)/Mp);mx['dchi2 7.5']=max(mx['dchi2 7.5'],abs(dc)/B/Mp)
                    cX=P[26]*(X-xe)/(xe+mu);mx['chiX 1']=max(mx['chiX 1'],abs(cX)/(12.34*1.5**.5*np.exp(.24)*gr*np.sqrt(B)*s))
print('smallest N|p|q at t_b %.4f (stated >= 0.0370)'%pqmin)
bad=pqmin<0.0370
for k,v in mx.items():
    n,s=k.split();bad|=v>float(s)*(1+1e-6);print('%-7s largest %.4f, stated bound %s'%(n,v,s))
print('FAIL' if bad else 'PASS')

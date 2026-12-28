import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cand import *
pi=np.pi
za=np.array([float(v) for v in za]);zb=np.array([float(v) for v in zb]);S,T,B,w,hp,kp=map(float,(S,T,B,w,hp,kp))
ta=np.arctan2(1,za); tb=np.arctan2(1,zb); ca0=za[1]-2*za[0]
def quad(h2,k2,at):
    z=za if at=='a' else zb; th=np.arctan2(1,z); s=np.sin(th); c=np.cos(th)
    q=z[1]-2*z[0]
    # S0 gradient in z, then along f_on (z'=j(1+z^2)) ; S1 gradient in theta
    c0=np.array([-2*h2,h2])  # d h'(c)/dz
    dS0=np.array([2*B*z[0]-w-4*hp*z[0],-2*(1-w)+4*hp*z[1]])+2*c0*(z[1]**2-z[0]**2)
    fon=np.array([1+z[0]**2,2*(1+z[1]**2)]); foff=np.array([1.,2.])
    e0=np.array([-2*k2,k2])
    dS1=np.array([w*np.cos(2*th[0])+B*np.sin(2*th[0])+2*kp*np.sin(2*th[0]),2*(1-w)*np.cos(2*th[1])-2*kp*np.sin(2*th[1])])+2*e0*(s[0]**2-s[1]**2)
    ton=np.array([-1.,-2.]); toff=np.array([-s[0]**2,-2*s[1]**2])
    # Delta=V0-V1: D_on Delta=S0, D_off Delta=-S1
    return dS0@fon,dS0@foff,-dS1@ton,-dS1@toff
if __name__=="__main__":
    print(quad(0,0,'a'),quad(0,0,'b'))
    for at,sg in(('a',1),('b',-1)):
        q0=np.array(quad(0,0,at));qh=np.array(quad(1,0,at))-q0;qk=np.array(quad(0,1,at))-q0
        print(at,'const',q0,'h2',qh,'k2',qk)
    ok=[]
    for h2 in np.linspace(-.3,.3,601):
        for k2 in np.linspace(-1.5,1.5,601):
            A=quad(h2,k2,'a');Bq=quad(h2,k2,'b')
            d1=A[0]*A[3]-A[1]*A[2]; d2=Bq[0]*Bq[3]-Bq[1]*Bq[2]
            if A[0]<0 and A[3]<0 and d1>0 and Bq[0]>0 and Bq[3]>0 and d2>0: ok.append((h2,k2,d1,d2))
    ok=np.array(ok); print(len(ok)); 
    if len(ok): print(ok.min(0),ok.max(0)); i=np.argmax(np.minimum(ok[:,2],ok[:,3]*ok[:,2].max()/ok[:,3].max())); print(ok[i])

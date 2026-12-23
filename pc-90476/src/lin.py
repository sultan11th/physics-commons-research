import numpy as np
a=np.pi/2; N=1000; dt=1/N
P=lambda x:(lambda x:(1-np.cos(a*x)+np.sin(a*x))/a-x)(np.clip(x,0,1))
r=lambda t:np.where((t>=0)&(t<=1),1-np.sin(a*t),0.)
tm=(np.arange(N)+.5)*dt; hf=tm<.5; h=np.sin(a*tm)+np.cos(a*tm)-1
def V(w,t): return P(t+w)-P(w)-P(t-w)
ws=np.arange(1,200)/200.
Vm=np.array([V(w,np.minimum(tm,.5)) for w in ws])   # W on midpoints
def func(s):
    ker=np.zeros(N); 
    ker+=np.where(hf,2*a*(1-s)*(np.cos(a*tm)+np.sin(a*tm))-2*h,0)
    ker-=4*np.where(tm>s,r(tm),0)
    n=int(round(s*N)); u=tm[:n]; c=np.maximum(r(u)+r(s-u)-1,0)*2
    idx=np.maximum(np.arange(n),n-1-np.arange(n)); np.add.at(ker,idx,-c)
    return Vm@ker*dt
i1=np.arange(199)
for s in np.arange(0,.9,.05):
    L=func(s); amp=Vm[:,N//2]  # normalise by V(1/2)
    best=9;arg=None
    for i in range(199):
        js=[j for j in range(i+1,199) if ws[i]+ws[j]>=1]
        for j in js:
            q=(L[i]-L[j])/(amp[i]-amp[j]) if amp[i]>amp[j] else 99
            if q<best: best=q;arg=(ws[i],ws[j])
        q=L[i]/amp[i]; 
        if q<best and True: best=q;arg=(ws[i],None)
    print("s=%.2f min ratio Lambda/V(1/2) = %.4f at"%(s,best),arg, " amp mono ok",(np.diff(amp)[99:]<0).all())
# on-part: 2 a int_0^.3 sin V' x^2 vs 2 V(1/2) N1(s)
b=.3; q=(tm<b)
R=2*a*(np.sin(a*b)*np.array([V(w,b) for w in ws])-a*(Vm[:,q]@np.cos(a*tm[q]))*dt)
best=9
for i in range(199):
    for j in range(i+1,199):
        if ws[i]+ws[j]>=1:
            z=(R[i]-R[j])/(amp[i]-amp[j]); 
            if z<best: best=z;arg=(ws[i],ws[j])
    if R[i]/amp[i]<best: best=R[i]/amp[i];arg=(ws[i],None)
print("on: min R/V(1/2)",best,arg)
for s in (.8,.82,.85,.9):
    x=1-s;tt=np.linspace(0,1,200001);H=np.where(tt<=s,np.sin(a*tt)+np.sin(a*(s-tt))-1,-r(tt))
    # negative part total: inside + 2*outside
    n1=np.maximum(-H,0); tot=n1[tt<=s].sum()*5e-6+2*n1[tt>s].sum()*5e-6
    print(s,"needed 2 N1/x^2 =",2*tot/x**2)

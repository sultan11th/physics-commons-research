# usage: table.py RUNS_DIR. Limit values by extrapolation in 1/n over all block sizes n>=12 (weighted least squares).
# The fit is quadratic in 1/n. A linear fit is rejected by the data (chi2 of 51 for 5 degrees of freedom at Jmax=1, Omega=0.3).
# Quoted error: statistical error of the quadratic fit (scaled by sqrt(chi2/dof) if that exceeds 1) plus the change under a cubic fit.
# Weights are normalized by their mean (p -> p/(G mean p)), which removes the change of the local density.
import sys,os,json,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,law
D0=sys.argv[1];S={}
for f in("sweep","strong","extra"):
    f=os.path.join(D0,f+".jsonl")
    for l in open(f):
        r=json.loads(l);r["q"]=f+f".J{r['Jmax']}_n{r['n']}_O{r['Omega']}.npy";S.setdefault((r["Jmax"],r["Omega"]),{})[r["n"]]=r
def fit(x,y,s,deg):
    A=np.vander(1/x,deg+1,increasing=True)/s[:,None];C=np.linalg.inv(A.T@A);b=C@(A.T@(y/s));return b[0],C[0,0]**.5,float(((A@b-y/s)**2).sum()),len(x)-deg-1
def ext(x,y,s):
    x,y,s=(np.array(a,float) for a in(x,y,s));v,e,c,k=fit(x,y,s,2);v3=fit(x,y,s,3)[0];c1=fit(x,y,s,1)
    return [float(v),float(e*max(1,(c/k)**.5)+abs(v3-v)),round(c,1),k,round(c1[2],1),c1[3]]
lt=law.LG[::3];out=[]
print("Jmax Omega | relvar p (err) | Delta (err) | best c (err) | T (err) | chi2 of T quadratic, linear")
for (J,O),d in sorted(S.items()):
    G=(J+1)**2;ns=[n for n in sorted(d) if n>=12];R={k:[] for k in("cv2","D","c","T")};E={k:[] for k in R}
    for n in ns:
        a,s=d[n]["stats"],d[n]["se"];q=np.load(d[n]["q"]).astype(float);g=a["pbarG"]
        D,c=law.best(law.mix(q/(q.mean()*G),q,lt),lt,np.exp(np.linspace(-.1,np.log(G)+.2,1500)))
        for k,v,e in(("cv2",a["cv2"],s["cv2"]),("D",D,max(s["Dlaw"],1e-4)),("c",c,max(s["c"],2e-3)),("T",a["pinvhalf"]*g**.5,s["pinvhalf"]*g**.5)):R[k].append(v);E[k].append(e)
    z={k:ext(ns,R[k],E[k]) for k in R};out.append(dict(Jmax=J,Omega=O,sizes=ns,raw={k:[round(float(v),5) for v in R[k]] for k in R},**z))
    print(J,O,"| "+" | ".join(f"{z[k][0]:.4f} ({z[k][1]:.4f})" for k in("cv2","D","c","T")),"|",z["T"][2:])
json.dump(out,open(os.path.join(D0,"table.json"),"w"),indent=0)

# controls of Lemma 2 for the artificial wave function. usage: run in the folder with the output files f*.txt
import sys,glob,numpy as np
def load(fn):
    X=[];Y=[]
    for l in open(fn):
        if l[0]=='X':t=l.split();X.append([float(t[1])]+[float(v) for v in t[3:6]])
        elif l[0]=='N':t=l.split();Y.append([float(t[1])]+[float(v) for v in t[5:9]])
    X=np.array(X);Y=np.array(Y);assert (X[:,0]==Y[:,0]).all();return X[:,1:],Y[:,1:]
Z=[load(f) for f in sorted(glob.glob('f*.txt'))];X=np.concatenate([a for a,_ in Z]);Y=np.concatenate([b for _,b in Z]);e,V,z=X.T;w,ey,Vy,zy=Y.T;m=np.median(e)
print(len(e),'median e %.1f sd %.1f'%(m,e.std()))
s=z*np.sign(w);t=lambda d:'z %.2f (mean %.3f, size of the sum of absolute terms %.1f)'%(d.mean()/d.std()*len(d)**.5,d.mean(),np.abs(d).mean())
for nm,F,a,b in(('sign(e-m)',lambda q:np.sign(q-m),e,ey),('tanh((e-m)/40)',lambda q:np.tanh((q-m)/40),e,ey),('soft',lambda q:(q-m)/np.sqrt(1+((q-m)/80)**2),e,ey),('V',lambda q:q,V,Vy)):print(nm,t(s*(F(a)-F(b))))
for nm,g in(('1/Z exchange, e soft',lambda q:np.tanh((q-m)/40)),):print(nm,t(g(e)-z/zy*g(ey)))

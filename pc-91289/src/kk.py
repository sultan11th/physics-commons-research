import sys,numpy as np; sys.path.insert(0,'src'); from quad import K; from core import rand_proj; from multiprocessing import Pool
def f(s): V,v,P,p=rand_proj(np.random.default_rng(s)); return K(P/2.**p)
if __name__=='__main__':
    with Pool(12) as p: r=p.map(f,range(1100),chunksize=20)
    A=np.load('runs/A.npy'); print(np.abs(A-np.array([x[1] for x in r])).max()); np.save('runs/K.npy',np.array([x[0] for x in r]))

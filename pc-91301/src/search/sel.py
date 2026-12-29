import sys,pickle,numpy as np,time
from math import sqrt
from multiprocessing import Pool
from fractions import Fraction
D=pickle.load(open(sys.argv[1]+'/quot.pkl','rb')); co=D['co']; B22=D['B22'];B31=D['B31']
def mats(k,L):
    m=len(L); C=[[[0]*m for _ in range(m)] for _ in range(20)]; q=0
    for i in range(m):
        for j in range(i,m):
            v=co[k,q]; q+=1
            for l in range(20): C[l][i][j]=C[l][j][i]=v[l]
    return C
def indep(C,m):  # rational: independent covariants modulo ideal (columns of stacked C)
    rows=[r[:] for c in C for r in c]; piv=[]; r=0
    for c in range(m):
        q=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if q is None: continue
        rows[r],rows[q]=rows[q],rows[r]; iv=1/rows[r][c]; rows[r]=[v*iv for v in rows[r]]
        for i in range(r+1,len(rows)):
            if rows[i][c]: f=rows[i][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    return piv
blocks=[]
for k,L in list(B22.items()):
    C=mats(k,L); p=indep(C,len(L))
    if p: blocks.append((k,[L[i] for i in p],[[[c[i][j] for j in p] for i in p] for c in C]))
if __name__=='__main__':
    print([(b[0],len(b[1])) for b in blocks],len(blocks)); pickle.dump(blocks,open(sys.argv[1]+'/blocks.pkl','wb'))

from math import comb
N=5
cat=lambda n: comb(2*n,n)//(n+1)
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(N+1)]
def mom(c):  # <(f-c)^m> as series in g
    df=lambda k: 1 if k<2 else (k-1)*df(k-2)
    pw=[[1]+[0]*N]
    for _ in range(2*N+1): pw.append(mul(pw[-1],[-x for x in c]))
    M=[]
    for m in range(2*N+1):
        s=[0]*(N+1)
        for k in range(0,m+1,2):
            for i in range(N+1-k//2): s[i+k//2]+=comb(m,k)*df(k)*pw[m-k][i]
        M.append(s)
    return M
c=[0]*(N+1)
for n in range(1,N+1):
    M=mom(c); c[n]=sum(cat(m-1)*M[m][n] for m in range(1,2*N+1))+c[n]
M=mom(c); G=[sum(comb(2*m,m)*M[m][n] for m in range(2*N+1)) for n in range(N+1)]
S=[0]*(N+1)
for n in range(1,N+1): S[n]=G[n]-sum(S[i]*G[n-i] for i in range(1,n))
print('tadpole-free 1PI response diagrams by loops:',S[1:])

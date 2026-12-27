"""Deterministic computation of E|det(z-H)|^gamma for the Gaussian beta ensemble, any real gamma>0.
Tridiagonal model of Dumitriu and Edelman, backward transfer operator on functions of the phase."""
import sys, math
import numpy as np
from scipy.special import hyp1f1, gammaln, roots_genlaguerre, roots_hermitenorm, zeta
from scipy.ndimage import spline_filter1d, map_coordinates

def absmom(mu, g):
    """E|mu-b|^g, b standard normal"""
    mu = np.abs(mu); out = np.empty_like(mu); s = mu < 12
    out[s] = 2**(g/2)*math.exp(gammaln((1+g)/2)-gammaln(.5))*hyp1f1(-g/2, .5, -mu[s]**2/2)
    t = mu[~s]; tot = np.ones_like(t); c = 1.0
    for i in range(1, 8):
        c *= (g-2*i+2)*(g-2*i+1)/(2*i); tot += c*t**(-2.0*i)
    out[~s] = t**g*tot
    return out

def gamma_rule(a, n):
    """nodes and weights for the Gamma(a) law"""
    if a < 150:
        x, w = roots_genlaguerre(n, a-1); return x, w/w.sum()
    # Golub-Welsch for large a
    k = np.arange(n); J = np.diag(2*k+a)+np.diag(np.sqrt(k[1:]*(k[1:]+a-1)), 1)+np.diag(np.sqrt(k[1:]*(k[1:]+a-1)), -1)
    x, v = np.linalg.eigh(J); return x, v[0]**2

def log_moment(beta, gamma, z, N, M=4096, nb=24, na=24):
    """log E prod|z-x_j|^gamma with weight exp(-beta N x^2)"""
    lam = z*math.sqrt(2*beta*N); ph = np.arange(M)*math.pi/M
    c, s = np.cos(ph), np.sin(ph); logs = 0.0
    xb, wb = roots_hermitenorm(nb); wb = wb/wb.sum()
    g = lambda k: beta*k/2
    # last step k=N-1, Gaussian integral done in closed form
    xa, wa = gamma_rule(g(N-1), na)
    f = np.zeros(M)
    cc = np.where(np.abs(c) < 1e-9, 1e-9, c)
    for x, w in zip(xa, wa):
        f += w*np.abs(cc)**gamma*absmom(lam-x/math.sqrt(g(N-1))*s/cc, gamma)
    f /= g(N)**(gamma/2); logs += gamma/2*math.log(g(N))
    for k in range(N-2, -1, -1):
        cf = spline_filter1d(f, order=5, mode='grid-wrap')
        r2 = math.sqrt(g(k+1))
        if k == 0:
            A = np.array([lam]); W = np.array([1.]); C = np.array([1.]); 
            A = A[:, None]-xb[None, :]; W = wb[None, :]; B = np.full_like(A, r2)
        else:
            xa, wa = gamma_rule(g(k), na)
            A = lam*c[:, None, None]-c[:, None, None]*xb[None, :, None]-(s[:, None, None]*xa[None, None, :])/math.sqrt(g(k))
            B = np.broadcast_to((r2*c)[:, None, None], A.shape); W = wb[None, :, None]*wa[None, None, :]
        q = np.arctan2(B, A) % math.pi
        val = map_coordinates(cf, [q.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(q.shape)
        f = (((A*A+B*B)/r2**2)**(gamma/2)*val*W).reshape(q.shape[0], -1).sum(1)
        logs += gamma/2*math.log(g(k+1)); mx = f.max(); f = f/mx; logs += math.log(mx)
    return logs+math.log(f[0])-N*gamma/2*math.log(2*beta*N)

def log_A(beta, gamma):
    """log of the circular constant, by direct product and Euler-Maclaurin style extrapolation"""
    b = beta/2
    def S(n):
        j = np.arange(n)*b
        return math.fsum(gammaln(1+j)+gammaln(1+gamma+j)-2*gammaln(1+gamma/2+j))-gamma**2/(2*beta)*math.log(n)
    v = [S(1000*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def log_ratio(beta, gamma, z, N, **kw):
    """log of E|Phi_N|^gamma/((N rho)^r m^(gamma c)) minus log K"""
    r = gamma**2/(2*beta); c = .5-1/beta; q = math.sqrt(1-z*z); rho = 2/math.pi*q; m = 2/(math.pi*q)
    L = log_moment(beta, gamma, z, N, **kw)
    L += gamma*(.25*math.log(2*N/math.pi)+N*math.log(2*math.sqrt(N))-N*z*z-.5*gammaln(N+1))
    L -= r*math.log(N*rho)+gamma*c*math.log(m)
    return L-((r-gamma/2)*math.log(math.pi)-gamma*c*math.log(4/math.pi)+log_A(beta, gamma))

if __name__ == '__main__':
    beta, gamma, z = map(float, sys.argv[1:4])
    for N in map(int, sys.argv[4].split(',')):
        print(beta, gamma, z, N, '%.7f' % log_ratio(beta, gamma, z, N), flush=True)

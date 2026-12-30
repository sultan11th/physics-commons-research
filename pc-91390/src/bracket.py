"""Rigorous finite-size bracket for p_c(Q_n, r).  All real numbers are mpmath intervals, all sizes are exact integers."""
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
iv.dps = 60; mp.dps = 60

def I(x):
    if isinstance(x, Fr): return iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return iv.mpf(x)
def lo(x): return mpf(x.a)
def hi(x): return mpf(x.b)
def pt(x): return iv.mpf([x, x])

def phi(t):
    """(1+t)log(1+t)-t for an interval t inside [-1/100, 1/100]: seven series terms plus a remainder"""
    b = max(abs(lo(t)), abs(hi(t))); assert b <= mpf(1) / 100
    s = iv.mpf(0); w = t
    for i in range(2, 9):
        w = w * t; s += (w if i % 2 == 0 else -w) / (i * (i - 1))
    rem = hi(2 * pt(b) ** 9 / 72)
    return s + iv.mpf([-rem, rem])

def tail(N, k, p, want, c=8):
    """want='lo': lower bound of P(Bin(N,p)>=k).  want='hi': upper bound.  Needs k > Np. Returns an mpf."""
    D = p.denominator; a = p.numerator; Q = D - a            # p = a/D, 1-p = Q/D
    U = k * D - N * a                                        # u = k-Np = U/D exactly
    assert 0 < U and k < N
    iD = I(D); A = I(N * a) / iD; B = I(N * Q) / iD          # Np and N(1-p)
    sig = lo(iv.sqrt(A * I(Q) / iD)); y = lo(I(U) / iD) / sig
    g = max(1, int(sig / (c * max(y, mpf(1)))))
    tau = lambda j: I(U + j * D + Q) / (I(k + j + 1) * I(Q))
    def logpmf(j):
        """enclosure of log P(Bin(N,p)=k+j)"""
        u = I(U + j * D) / iD; k1 = I(k + j); k2 = I(N - k - j)
        st = iv.mpf([lo(1 / (12 * I(N) + 1) - 1 / (12 * k1) - 1 / (12 * k2)), hi(1 / (12 * I(N)) - 1 / (12 * k1 + 1) - 1 / (12 * k2 + 1))])
        return st - A * phi(u / A) - B * phi(-u / B) - iv.log(2 * iv.pi * k1 * k2 / I(N)) / 2
    tot = iv.mpf(0); j = 0; first = None
    while True:
        lb = logpmf(j); b = iv.exp(lb)
        if first is None: first = lo(lb)
        if first - hi(lb) > 14:
            if want == 'hi': tot += b / tau(j)
            break
        if want == 'lo':
            t = pt(hi(tau(j + g - 1))); assert hi(t) < 1
            tot += b * (1 - iv.exp(-g * t)) / t
        else:
            t = pt(lo(tau(j))); assert hi(t) < mpf(1) / 2
            tot += b * (1 - iv.exp(-g * (t + t * t))) / t
        j += g
    return lo(tot) if want == 'lo' else hi(tot)

def upper_ok(n, r, p, K, J, q, eta, l, log=None):
    """True if the certificate proves P_p(percolation) > 1/2 (Proposition F1).
    The tests 2r <= n, l <= n/4 and 4 M_1 <= r are stronger than F1 needs. They imply l <= n-r and M_1 < n."""
    if not (0 < p < 1 and 2 * r <= n and K >= 2 and J >= 1 and q >= 16 and q % 4 == 0 and 0 < eta < 1): return False
    M = lambda k: (K - k) * (J + 1) + q
    if M(1) * 4 > r: return False
    def step(N, t):                                   # lower bound of P(Bin(N,p) >= t)
        if t <= 0: return mpf(1)
        u = Fr(t) - N * p
        if u > 0: return tail(N, t, p, 'lo')
        d = -u                                        # P(Bin < t) <= Var/d^2
        if d == 0: return mpf(0)
        return max(mpf(0), lo(1 - I(N * p * (1 - p) / d ** 2)))
    om = step(n - M(1), r + M(1)); k = 1; hist = [om]
    while k < K:
        N = n - M(k + 1); t = r + M(k + 1)
        if om <= 0: return False
        o = pt(om)
        x = 2 * (-iv.log(o)) / J
        if hi(x) > 1: return False
        x = pt(max(hi(x), mpf(0)))
        nu = hi((1 / (I(N - J) * o) + x + x * x) / I(eta) ** 2)
        if nu >= 1: return False
        s = int(lo((1 - I(eta)) * I(N - J) * o))         # any integer 0 <= s <= (1-eta)(N-J)om is allowed in F1
        assert 0 <= s <= N
        om = lo((1 - pt(nu)) * pt(step(N - s, t - s))); k += 1; hist.append(om)
    if log is not None: log.extend(hist)
    beta = hi(1 - pt(om))
    if not beta < 1: return False
    beta = max(beta, mpf(10) ** -50)
    if 3 * (n // q) * q < 4 * r: return False
    # log of the bound on P(vertex inactive at round K+1)
    lf = iv.log(I(n) / q) + q * iv.log(iv.mpf(2)) + I(Fr(q, 4)) * iv.log(pt(beta))
    Kp = K + 1
    if not 1 <= l <= n // 4: return False
    # witness set: product_{j<l} (n-r+1-j)/(j+1) >= n^2 (n+1)^(2K')
    size = l * iv.log(I(n - r + 1 - l)) - sum((iv.log(iv.mpf(j)) for j in range(1, l + 1)), iv.mpf(0))
    if not lo(size - 2 * iv.log(I(n)) - 2 * Kp * iv.log(I(n + 1))) > 0: return False
    # 2^n * (n^l f)^(n^2) < 1/2   <=>  n log 2 + log 2 + n^2 (l log n + lf) < 0
    tot = I(n + 1) * iv.log(iv.mpf(2)) + I(n) ** 2 * (l * iv.log(I(n)) + lf)
    return bool(hi(tot) < 0)

def lower_ok(n, r, p, g1, d, ell, s):
    """True if the certificate proves P_p(percolation) < 1/2 (Proposition F2)"""
    if not (0 < p <= Fr(1, 2) and ell >= 2 and 1 <= s < g1 and d > ell and n >= 4 * ell + 6): return False
    g0 = g1 + (ell - 1) * d
    if g0 + s >= r: return False
    k = r - g0 - s
    if not Fr(k) > (n - s) * p: return False
    pi = pt(tail(n - s, k, p, 'hi')) * I(1 - p)
    lb = pt(min(mpf(0), hi(s * iv.log(I(n) * pi / I(g1 - s)))))     # log of the bound on P(0 in B_1)
    if not hi(lb) < 0: return False
    size = (ell - 1) * iv.log(I(Fr(d - ell, ell)))
    if not lo(size - iv.log(I(n)) - 4 * iv.log(I(n + 1))) > 0: return False
    PF = I(p) + pi + (ell - 1) * iv.exp((ell - 2) * iv.log(I(n)) + lb)
    ln = I(n) * (iv.log(iv.mpf(2)) + (ell - 1) * iv.log(I(n)) + lb)  # log of the bound on P(B_ell nonempty)
    if not hi(ln) < -10: return False
    return bool(hi(PF ** 2 + iv.exp(pt(max(hi(ln), mpf(-1000))))) < mpf(1) / 2)

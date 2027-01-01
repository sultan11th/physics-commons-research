// Complete check of the certificate for the exceptional set (Section 6 of proof.md).
//
//   g++ -std=gnu++17 -O3 -march=native -ffp-contract=off -fopenmp -o check_exceptional check_exceptional.cpp -lquadmath
//   ./check_exceptional exceptional_boxes.txt > check_exceptional.txt
//
// Every line of the certificate is one box of shapes times one band of mass parameters:
//   band i j ni nj rho_x rho_z n_x n_z order kmax
// The program evaluates the invariants e_1,...,e_4 of G at Chebyshev nodes in double-double arithmetic with an error
// bound, bounds the interpolation error through the size of the invariants on a complex neighbourhood, and shows by
// bisection that at every point of the box one of them lies outside the range that stability would allow.
// The change to Chebyshev coefficients and the bisection are done in quadruple precision.
// There is no search in this program. A box is accepted only if all bounds of the text hold for the stored parameters.
#include <omp.h>
#include <quadmath.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <stdexcept>
#include <vector>
using namespace std;
typedef double D;
typedef __float128 Q;
typedef complex<D> Z;
typedef double v8 __attribute__((vector_size(64)));
typedef D M4[4][4];
typedef D M8[8][8];
const D PI = 3.14159265358979323846, SQ3 = 1.7320508075688772;
const D U53 = 0x1p-53;   // unit roundoff of double precision
const D UDD = 0x1p-92;   // unit of the rounding bound: a compensated sum of at most 64 products has error below 2^-94 sum|products|
const D V2 = 0x1p-106;  // unit of the sharp rounding count of the second attempt
const int NC = 16;       // Taylor order of the centre propagators
const int KE = 120;       // order up to which the coefficients of the error majorants are computed
const D HE = 0.25;       // largest width of a cell of the node propagation (centre cells are half as wide)
const D CENTRE = 1e-9;        // allowance for the error of the propagators on the centre path, checked by centrecheck
static inline D sq(D x) { return x * x; }
struct Fail : runtime_error { using runtime_error::runtime_error; };

// ---------------------------------------------------------------- 1. complex balls and first order dual numbers
// The radius receives an allowance of 1e-14 relative per operation, far above the rounding of complex arithmetic.
struct Ball {
  Z c; D r;
  Ball(D a = 0, D b = 0) : c(a), r(b) {}
  Ball(Z a, D b) : c(a), r(b) {}
};
// Zero test for denominators and radicands. The values at the centre are recorded once. On the distinguished boundary
// each value must stay within |s - s(centre)| < |s(centre)|. By the maximum principle this holds inside as well.
thread_local vector<Z>* CEN = nullptr;
thread_local size_t CP = 0;
thread_local bool REC = false;
static Ball mk(Z c, D r) { return Ball(c, r * (1 + 1e-13) + abs(c) * 1e-14 + 1e-300); }
static Ball operator+(Ball a, Ball b) { return mk(a.c + b.c, a.r + b.r + 1e-14 * (abs(a.c) + abs(b.c))); }
static Ball operator-(Ball a) { return Ball(-a.c, a.r); }
static Ball operator-(Ball a, Ball b) { return a + (-b); }
static Ball operator*(Ball a, Ball b) { return mk(a.c * b.c, abs(a.c) * b.r + a.r * abs(b.c) + a.r * b.r); }
static void zerotest(Ball s) {
  if (!CEN) return;
  if (REC) { CEN->push_back(s.c); return; }
  Z c = (*CEN)[CP++];
  if (!(abs(s.c - c) + s.r < abs(c) * (1 - 1e-6))) throw Fail("zero not excluded");
}
static Ball inv(Ball s) {
  zerotest(s);
  D a = abs(s.c);
  if (!(a > s.r * 1.0001)) throw Fail("pole");
  return mk(1. / s.c, s.r / (a * (a - s.r)));
}
static Ball sqrt(Ball s) {
  zerotest(s);
  if (!(s.c.real() > s.r)) throw Fail("branch");
  return mk(std::sqrt(s.c), s.r / std::sqrt(abs(s.c) - s.r));
}
static Ball operator/(Ball a, Ball b) { return a * inv(b); }
struct Dual {   // value and the two partial derivatives
  Ball v, a, b;
  Dual(D x = 0) : v(x), a(0.), b(0.) {}
  Dual(Ball x, Ball p = Ball(0.), Ball q = Ball(0.)) : v(x), a(p), b(q) {}
};
static Dual operator+(Dual x, Dual y) { return Dual(x.v + y.v, x.a + y.a, x.b + y.b); }
static Dual operator-(Dual x) { return Dual(-x.v, -x.a, -x.b); }
static Dual operator-(Dual x, Dual y) { return x + (-y); }
static Dual operator*(Dual x, Dual y) { return Dual(x.v * y.v, x.a * y.v + x.v * y.a, x.b * y.v + x.v * y.b); }
static Dual inv(Dual s) { Ball i = inv(s.v), j = -(i * i); return Dual(i, j * s.a, j * s.b); }
static Dual operator/(Dual x, Dual y) { return x * inv(y); }
static Dual sqrt(Dual s) { Ball q = sqrt(s.v), i = inv(q * Ball(2.)); return Dual(q, i * s.a, i * s.b); }
static inline Q sqrt(Q x) { return sqrtq(x); }

// ---------------------------------------------------------------- 2. the shape matrices A, B and the inverse metric
template <class T> struct Kite { T M[2][2][2], g[3]; };   // M[0]=A, M[1]=B, g = entries 00,01,11 of the inverse metric
template <class T> Kite<T> kite(T x, T t, T K3) {
  auto c = [](D v) { return T(v); };
  T one = c(1), r2 = x * x + one, r = sqrt(r2), b = K3 + t * (x + r - K3), h2 = b * b + one, h = sqrt(h2), d = b - x, l = one - t;
  T r3 = r2 * r, h3 = h2 * h, d3 = d * d * d;
  T c1 = (b + K3) * (h2 + h * c(2) + c(4)) / (h3 * (h + c(2)) * c(8));
  T m1 = b * d * d * c1 * t * r3 * c(2) / (r2 + r * d + d * d);              // m (1-t)
  T n = x * d * d * c(2) * (one / r3 - c(.125)) / (one - d3 / h3);
  T L = l * (n / h3 + c(.25)) + m1 / r3, iL = one / L;                         // lambda (1-t)
  T px = (x * x - one) / r2, pb = (b * b - one) / h2;
  Kite<T> k;
  for (int q = 0; q < 2; q++) {
    D s = q ? -1 : 1;
    T cs = c(.5 + 1.5 * s);
    auto& M = k.M[q];
    M[0][0] = one + iL * (l * (n / d3 * cs + (px * c(3 * s) + one) / r3) + m1 / r3 * (px * c(1.5 * s) + c(.5) - x * x / r2 * c(3 * s)));
    M[0][1] = iL * l * n * ((pb * c(1.5 * s) + c(.5) - b * x / h2 * c(3 * s)) / h3 - one / d3 * cs);
    M[1][0] = iL * m1 * ((px * c(1.5 * s) + c(.5) - x * b / r2 * c(3 * s)) / r3 - one / d3 * cs);
    M[1][1] = one + iL * (m1 / d3 * cs + l * (pb * c(3 * s) + one) / h3 + l * n / h3 * (pb * c(1.5 * s) + c(.5) - b * b / h2 * c(3 * s)));
  }
  k.g[0] = l / m1 + r2 * c(.5); k.g[1] = (x * b + one) * c(.5); k.g[2] = one / n + h2 * c(.5);
  return k;
}

// ---------------------------------------------------------------- 3. small linear algebra
template <int n> void jacobi(D (*A)[n], D* w, D (*V)[n]) {   // eigenvalues of a symmetric matrix
  if (V) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) V[i][j] = i == j;
  D tot = 0;
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) tot += A[i][j] * A[i][j];
  for (int s = 0; s < 30; s++) {
    D o = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) o += A[i][j] * A[i][j];
    if (o <= 1e-31 * tot) break;
    for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) {
      D a = A[p][q];
      if (a * a < 1e-36 * tot) continue;
      D th = (A[q][q] - A[p][p]) / (2 * a), t = (th >= 0 ? 1 : -1) / (fabs(th) + std::sqrt(th * th + 1)), c = 1 / std::sqrt(t * t + 1), z = t * c;
      for (int k = 0; k < n; k++) { D u = A[k][p], v = A[k][q]; A[k][p] = c * u - z * v; A[k][q] = z * u + c * v; }
      for (int k = 0; k < n; k++) { D u = A[p][k], v = A[q][k]; A[p][k] = c * u - z * v; A[q][k] = z * u + c * v; }
      if (V) for (int k = 0; k < n; k++) { D u = V[k][p], v = V[k][q]; V[k][p] = c * u - z * v; V[k][q] = z * u + c * v; }
    }
  }
  for (int i = 0; i < n; i++) w[i] = A[i][i];
}
template <int n> D opnorm(const Z (*M)[n]) {   // upper bound (tr (M*M)^8)^(1/16) of the operator norm
  Z H[n][n];
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { Z s = 0; for (int k = 0; k < n; k++) s += conj(M[k][i]) * M[k][j]; H[i][j] = s; }
  D sc = 0;
  for (int i = 0; i < n; i++) sc += H[i][i].real();
  if (sc == 0) return 0;
  for (auto& r : H) for (auto& e : r) e /= sc;
  for (int q = 0; q < 2; q++) {
    Z K[n][n];
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { Z s = 0; for (int k = 0; k < n; k++) s += H[i][k] * H[k][j]; K[i][j] = s; }
    memcpy(H, K, sizeof H);
  }
  D f = 0;
  for (auto& r : H) for (auto& e : r) f += norm(e);
  return std::sqrt(sc * pow(f, 1 / 8.)) * (1 + 1e-10);
}
static void inv2(const D a[2][2], D b[2][2]) {
  D d = a[0][0] * a[1][1] - a[0][1] * a[1][0];
  b[0][0] = a[1][1] / d; b[1][1] = a[0][0] / d; b[0][1] = -a[0][1] / d; b[1][0] = -a[1][0] / d;
}
static void topsv(const M8 X, D* s) {   // upper bounds of s1, s1 s2, s1 s2 s3, s1 s2 s3 s4 (padding for the rounding of the product X)
  M8 H;
  for (int i = 0; i < 8; i++) for (int j = 0; j <= i; j++) { D v = 0; for (int k = 0; k < 8; k++) v += X[k][i] * X[k][j]; H[i][j] = H[j][i] = v; }
  D w[8];
  jacobi<8>(H, w, (D(*)[8])0);
  sort(w, w + 8);
  D a = w[7] * (1 + 1e-10), b = max(w[6], 0.) + 1e-12 * w[7], c = max(w[5], 0.) + 1e-12 * w[7];
  s[0] = std::sqrt(a); s[1] = std::sqrt(a * b); s[2] = std::sqrt(a * b * c); s[3] = std::sqrt(a * b * c * (max(w[4], 0.) + 1e-12 * w[7]));
}

// ---------------------------------------------------------------- 4. Taylor series of the coefficients on the cells
// One cell carries the series of alpha, kappa, gamma, alpha*kappa around its left end, eta and the width h.
// kind 0: inner part, 1: first middle part, 4: junction, 2: second middle part, 3: outer part.
template <class T> struct Cell { vector<T> al, ka, ga, ak; T eta, h; int kind; D p, q; bool kc; };
static inline Q exp(Q x) { return expq(x); }
static inline Q log(Q x) { return logq(x); }
static inline Q asinh(Q x) { return asinhq(x); }
static inline void sincos_(D x, D& s, D& c) { s = sin(x); c = cos(x); }
static inline void sincos_(Q x, Q& s, Q& c) { s = sinq(x); c = cosq(x); }
template <class T> void smul(const vector<T>& a, const vector<T>& b, vector<T>& r) {
  int n = a.size(); r.assign(n, T(0));
  for (int k = 0; k < n; k++) for (int j = 0; j <= k; j++) r[k] += a[j] * b[k - j];
}
template <class T> void sinv(const vector<T>& a, vector<T>& r) {
  int n = a.size(); r.assign(n, T(0)); r[0] = 1 / a[0];
  for (int k = 1; k < n; k++) { T s = 0; for (int j = 1; j <= k; j++) s += a[j] * r[k - j]; r[k] = -s * r[0]; }
}
template <class T> vector<T> expser(T c0, D rate, int n) {   // series of c0 exp(rate x)
  vector<T> r(n + 1); r[0] = c0;
  for (int k = 1; k <= n; k++) r[k] = r[k - 1] * rate / k;
  return r;
}
template <class T> T halfpi() { return sizeof(T) > 8 ? T(M_PI_2q) : T(PI / 2); }
// b: mass parameter beta (b = 0 allowed if tail). gs, as: end points of the two middle parts. split: number of the first cell
// after the first middle part. mul: refinement. junction: also integrate from a = b/gs to a = as.
template <class T> void cells(T b, D gs, D as, int n, vector<Cell<T>>& C, int& split, int mul, bool junction, bool tail) {
  C.clear();
  const T b2 = b * b;
  vector<T> zero(n + 1, T(0)), one = zero; one[0] = 1;
  int m = mul * (int)ceil(asinh(1.) / HE - 1e-9);
  T h = asinh(T(1)) / m;
  for (int i = 0; i < m; i++) {
    T v = i * h;
    Cell<T> c;
    auto ep = expser<T>(exp(v) / 2, 1, n), em = expser<T>(exp(-v) / 2, -1, n);
    vector<T> ch(n + 1), sh(n + 1), De, iD, q;
    for (int k = 0; k <= n; k++) ch[k] = ep[k] + em[k], sh[k] = ep[k] - em[k];
    smul(sh, sh, De); for (auto& e : De) e *= b2; De[0] += 1; sinv(De, iD);
    smul(ch, iD, q); for (auto& e : q) e *= 2 * (1 + b2);
    sinv(ch, c.al); c.ga = q; c.ka = zero; c.ka[0] = 2; c.kc = true; c.eta = 0; c.h = h; c.kind = 0; c.p = cosh((D)v); c.q = cosh((D)(v + h));
    C.push_back(c);
  }
  const T lg = log(T(gs)), la = log(T(as));
  // middle cells in s = log a (or, for the first middle part of the tail, in s = -log g). a or g is zero in the tail.
  auto middle = [&](T w0, T L, int kind) {
    int m = (kind == 4 ? 1 : mul) * max(1, (int)ceil((D)L / HE - 1e-9));
    T h = L / m;
    for (int i = 0; i < m; i++) {
      T w = w0 + i * h, a, g;
      if (!tail) a = exp(w), g = b / a; else if (kind == 1) a = 0, g = exp(-w); else a = exp(w), g = 0;
      Cell<T> c;
      auto a2 = expser<T>(a * a, 2, n), g2 = expser<T>(g * g, -2, n); a2[0] += 1; g2[0] += 1;
      sinv(g2, c.al); c.ka = expser<T>(2 * g, -1, n); sinv(a2, c.ga); for (auto& e : c.ga) e *= 2 * (1 + b2);
      c.kc = false; c.eta = .5; c.h = h; c.kind = kind; c.p = (D)(a * exp(h)); c.q = (D)g;
      C.push_back(c);
    }
  };
  if (tail) middle(T(0), -lg, 1); else middle(log(b), -lg, 1);
  split = C.size();
  if (junction) { T w0 = log(b) - lg; if (la - w0 > T(1e-12)) middle(w0, la - w0, 4); }
  middle(la, -la, 2);
  m = mul * (int)ceil(PI / 2 / HE - 1e-9); h = halfpi<T>() / m;
  for (int i = 0; i < m; i++) {
    T E = halfpi<T>() + i * h, f = 1, sn, cs;
    sincos_(E, sn, cs);
    Cell<T> c;
    vector<T> rh(n + 1);
    T cc[4] = {cs, -sn, -cs, sn};
    for (int k = 0; k <= n; k++) { if (k) f /= k; rh[k] = -(1 - b2) * cc[k & 3] * f; }
    rh[0] += 1 + b2;
    sinv(rh, c.al); c.ka = zero; c.ka[0] = 2 * b; c.kc = true; c.ga = zero; c.ga[0] = 1 + b2; c.eta = 0; c.h = h; c.kind = 3; c.p = c.q = 0;
    C.push_back(c);
  }
  for (auto& c : C) smul(c.al, c.ka, c.ak);
}

// ---------------------------------------------------------------- 5. Taylor steps, in double and in double-double
// X = (Y,P) with 4 + 4 rows. Z = P - kappa J Y, Y' = alpha Z + eta Y, P' = gamma R Y - kappa J (alpha Z) - eta P.
struct State { v8 y[4], p[4]; };
static void step(const Cell<D>& c, const D* R, const D* J, State& X, int n) {
  v8 y[NC + 2][4], p[NC + 2][4], z[NC + 2][4];
  for (int i = 0; i < 4; i++) y[0][i] = X.y[i], p[0][i] = X.p[i];
  for (int k = 0; k < n; k++) {
    v8 s[4] = {}, gy[4] = {}, az[4] = {}, kz[4] = {};
    for (int i = 0; i < 4; i++) for (int j = 0; j <= k; j++) s[i] += c.ka[j] * y[k - j][i], gy[i] += c.ga[j] * y[k - j][i];
    z[k][0] = p[k][0] + J[0] * s[2] + J[1] * s[3]; z[k][1] = p[k][1] + J[2] * s[2] + J[3] * s[3];
    z[k][2] = p[k][2] - J[4] * s[0] - J[5] * s[1]; z[k][3] = p[k][3] - J[6] * s[0] - J[7] * s[1];
    for (int i = 0; i < 4; i++) for (int j = 0; j <= k; j++) az[i] += c.al[j] * z[k - j][i], kz[i] += c.ak[j] * z[k - j][i];
    for (int i = 0; i < 4; i++) y[k + 1][i] = (az[i] + c.eta * y[k][i]) / (D)(k + 1);
    p[k + 1][0] = (R[0] * gy[0] + R[1] * gy[1] + J[0] * kz[2] + J[1] * kz[3] - c.eta * p[k][0]) / (D)(k + 1);
    p[k + 1][1] = (R[2] * gy[0] + R[3] * gy[1] + J[2] * kz[2] + J[3] * kz[3] - c.eta * p[k][1]) / (D)(k + 1);
    p[k + 1][2] = (R[4] * gy[2] + R[5] * gy[3] - J[4] * kz[0] - J[5] * kz[1] - c.eta * p[k][2]) / (D)(k + 1);
    p[k + 1][3] = (R[6] * gy[2] + R[7] * gy[3] - J[6] * kz[0] - J[7] * kz[1] - c.eta * p[k][3]) / (D)(k + 1);
  }
  for (int i = 0; i < 4; i++) {
    v8 a = y[n][i], b = p[n][i];
    for (int k = n - 1; k >= 0; k--) a = a * c.h + y[k][i], b = b * c.h + p[k][i];
    X.y[i] = a; X.p[i] = b;
  }
}
struct dd { D h, l; };          // unevaluated sum h + l
struct W { v8 h, l; };          // eight of them
static dd todd(Q x) { dd r; r.h = (D)x; r.l = (D)(x - r.h); return r; }
static Q toq(dd x) { return (Q)x.h + x.l; }
static inline v8 bc(D x) { return (v8){x, x, x, x, x, x, x, x}; }
static inline v8 prodlow(v8 a, v8 b, v8 p) { v8 r; for (int i = 0; i < 8; i++) r[i] = __builtin_fma(a[i], b[i], -p[i]); return r; }
static inline void renorm(W& s) { v8 t = s.h + s.l; s.l = s.l - (t - s.h); s.h = t; }
static inline void acc(W& s, const dd& a, const W& y, D sg = 1) {   // s += sg a y with a compensated sum
  v8 ah = bc(sg * a.h), al = bc(sg * a.l), p = ah * y.h, e = prodlow(ah, y.h, p);
  e += ah * y.l + al * y.h;
  v8 t = s.h + p, b = t - s.h;
  s.l += ((s.h - (t - b)) + (p - b)) + e; s.h = t;
}
struct CellDD { vector<dd> al, ka, ga, ak; dd eta, h; bool kc; };
static vector<CellDD> convert(const vector<Cell<Q>>& C) {
  auto cv = [](const vector<Q>& v) { vector<dd> r; for (Q x : v) r.push_back(todd(x)); return r; };
  vector<CellDD> K;
  for (auto& c : C) K.push_back({cv(c.al), cv(c.ka), cv(c.ga), cv(c.ak), todd(c.eta), todd(c.h), c.kc});
  return K;
}
struct StateDD { W y[4], p[4]; };
static void identity(StateDD& X) {
  for (int i = 0; i < 4; i++) { X.y[i] = X.p[i] = {bc(0), bc(0)}; X.y[i].h[i] = 1; X.p[i].h[i + 4] = 1; }
}
static void stepdd(const CellDD& c, const dd* R, const dd* J, StateDD& X, int n) {
  static thread_local W y[48][4], p[48][4], z[48][4];
  static thread_local dd iv[64];
  static thread_local bool init = false;
  if (!init) { for (int k = 1; k < 64; k++) iv[k] = todd((Q)1 / k); init = true; }
  const W O = {bc(0), bc(0)};
  const dd me = {-c.eta.h, -c.eta.l};
  const bool et = c.eta.h != 0;
  for (int i = 0; i < 4; i++) y[0][i] = X.y[i], p[0][i] = X.p[i];
  auto pair = [&](W& t, const dd* m, const W* v, D sg) { acc(t, m[0], v[0], sg); acc(t, m[1], v[1], sg); };
  for (int k = 0; k < n; k++) {
    W s[4], gy[4], az[4], kz[4];
    for (int i = 0; i < 4; i++) {
      s[i] = gy[i] = az[i] = kz[i] = O;
      for (int j = 0; j <= (c.kc ? 0 : k); j++) acc(s[i], c.ka[j], y[k - j][i]);
      renorm(s[i]); z[k][i] = p[k][i];
    }
    pair(z[k][0], J, s + 2, 1); pair(z[k][1], J + 2, s + 2, 1); pair(z[k][2], J + 4, s, -1); pair(z[k][3], J + 6, s, -1);
    for (int i = 0; i < 4; i++) {
      renorm(z[k][i]);
      for (int j = 0; j <= k; j++) acc(gy[i], c.ga[j], y[k - j][i]), acc(az[i], c.al[j], z[k - j][i]), acc(kz[i], c.ak[j], z[k - j][i]);
      renorm(gy[i]); renorm(kz[i]);
      if (et) acc(az[i], c.eta, y[k][i]);
      renorm(az[i]);
      W t = O; acc(t, iv[k + 1], az[i]); renorm(t); y[k + 1][i] = t;
    }
    W q[4] = {O, O, O, O};
    pair(q[0], R, gy, 1); pair(q[0], J, kz + 2, 1); pair(q[1], R + 2, gy, 1); pair(q[1], J + 2, kz + 2, 1);
    pair(q[2], R + 4, gy + 2, 1); pair(q[2], J + 4, kz, -1); pair(q[3], R + 6, gy + 2, 1); pair(q[3], J + 6, kz, -1);
    for (int i = 0; i < 4; i++) {
      if (et) acc(q[i], me, p[k][i]);
      renorm(q[i]);
      W t = O; acc(t, iv[k + 1], q[i]); renorm(t); p[k + 1][i] = t;
    }
  }
  for (int i = 0; i < 4; i++) {
    W a = y[n][i], b = p[n][i];
    for (int k = n - 1; k >= 0; k--) {
      W t = y[k][i]; acc(t, c.h, a); renorm(t); a = t;
      t = p[k][i]; acc(t, c.h, b); renorm(t); b = t;
    }
    X.y[i] = a; X.p[i] = b;
  }
}
// determinant by elimination with row pivoting: the exact determinant of a matrix with |E_ij| <= 128 u max|a|, times (1+4u)
static Q det4(const Q a[4][4]) {
  Q m[4][4], d = 1;
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) m[i][j] = a[i][j];
  for (int c = 0; c < 4; c++) {
    int p = c;
    for (int i = c + 1; i < 4; i++) if (fabsq(m[i][c]) > fabsq(m[p][c])) p = i;
    if (m[p][c] == 0) return 0;
    if (p != c) { d = -d; for (int j = 0; j < 4; j++) swap(m[p][j], m[c][j]); }
    d *= m[c][c];
    for (int i = c + 1; i < 4; i++) { Q f = m[i][c] / m[c][c]; for (int j = c; j < 4; j++) m[i][j] -= f * m[c][j]; }
  }
  return d;
}
// e_1,...,e_4 of G = N_PP Winv_PQ N_QQ^T W_QP, P = (y0,y1,p2,p3), Q = (p0,p1,y2,y3), W the symplectic form of the metric
static void invariants(const StateDD& N, const Q* gi, const M4& O, Q* e) {
  Q det = gi[0] * gi[2] - gi[1] * gi[1], g2[2][2] = {{gi[2] / det, -gi[1] / det}, {-gi[1] / det, gi[0] / det}};
  Q A[4][4], B[4][4], WQ[4][4] = {}, WP[4][4] = {}, T1[4][4], T2[4][4], G[4][4];
  const W *rp[4] = {&N.y[0], &N.y[1], &N.p[2], &N.p[3]}, *rq[4] = {&N.p[0], &N.p[1], &N.y[2], &N.y[3]};
  const int cp[4] = {0, 1, 6, 7}, cq[4] = {4, 5, 2, 3};
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++)
    A[i][j] = (Q)rp[i]->h[cp[j]] + rp[i]->l[cp[j]], B[j][i] = (Q)rq[i]->h[cq[j]] + rq[i]->l[cq[j]];
  for (int q = 0; q < 2; q++) {
    Q H[2][2] = {};
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int m = 0; m < 2; m++) for (int n = 0; n < 2; n++)
      H[i][j] += (Q)O[2 * q + m][2 * q + i] * g2[m][n] * O[2 * q + n][2 * q + j];
    D no = 0, ng = 0;                                // sizes used in the rounding bound of the text
    for (int i = 0; i < 4; i++) no += sq(O[2 * q + i / 2][2 * q + i % 2]), ng += fabs((D)g2[i / 2][i % 2]);
    if (!(no * ng < 20 && (D)(gi[0] * gi[2] / det) < 2)) throw Fail("metric");
    Q d = H[0][0] * H[1][1] - H[0][1] * H[1][0], Hi[2][2] = {{H[1][1] / d, -H[0][1] / d}, {-H[1][0] / d, H[0][0] / d}};
    int sg = q ? 1 : -1;
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) WQ[2 * q + i][2 * q + j] = sg * H[i][j], WP[2 * q + i][2 * q + j] = sg * Hi[i][j];
  }
  auto mm = [](Q a[4][4], Q b[4][4], Q c[4][4]) {
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { Q s = 0; for (int k = 0; k < 4; k++) s += a[i][k] * b[k][j]; c[i][j] = s; }
  };
  auto cofactors = [](Q m[4][4], Q c[4][4]) {   // minors of size 3 (the signs cancel in the sum below)
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) {
      int r[3], s[3], u = 0, v = 0;
      for (int k = 0; k < 4; k++) { if (k != i) r[u++] = k; if (k != j) s[v++] = k; }
      Q d = 0;
      for (int k = 0; k < 3; k++) d += m[r[0]][s[k]] * (m[r[1]][s[(k + 1) % 3]] * m[r[2]][s[(k + 2) % 3]] - m[r[1]][s[(k + 2) % 3]] * m[r[2]][s[(k + 1) % 3]]);
      c[i][j] = d;
    }
  };
  mm(B, WQ, T1); mm(WP, T1, T2); mm(A, T2, G);
  Q a = 0, b = 0, c = 0, CA[4][4], CK[4][4];
  for (int i = 0; i < 4; i++) { a += G[i][i]; for (int j = 0; j < i; j++) b += G[i][i] * G[j][j] - G[i][j] * G[j][i]; }
  cofactors(A, CA); cofactors(T2, CK);
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) c += CA[i][j] * CK[j][i];
  Q d1 = det4(A), d2 = det4(T2);
  e[0] = a; e[1] = b; e[2] = c; e[3] = d1 * d2;
}

// ---------------------------------------------------------------- 6. a box of shapes: frames and deviations
struct Box {
  D xc, tc, wx, wt, R0[8], gi[3], J[8], RO[8], s[4], d[4], nR, nA, nI, nJ, Lam[4], Ak[4];
  M4 O, iO;      // O^T (metric) O = 1 and O^-1 R O = diag(d) at the centre
  Box(D a, D b, D c, D e) : xc(a), tc(b), wx(c), wt(e) {
    auto k = kite<D>(xc, tc, SQ3);
    for (int q = 0; q < 8; q++) R0[q] = k.M[q >> 2][(q >> 1) & 1][q & 1];
    for (int i = 0; i < 3; i++) gi[i] = k.g[i];
    D L[2][2] = {{std::sqrt(gi[0]), 0}, {gi[1] / std::sqrt(gi[0]), 0}}, iL[2][2];
    L[1][1] = std::sqrt(gi[2] - L[1][0] * L[1][0]);
    inv2(L, iL); memset(O, 0, sizeof O); memset(iO, 0, sizeof iO);
    for (int q = 0; q < 2; q++) {
      D S[2][2] = {}, V[2][2], T[2][2] = {}, iT[2][2];
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int m = 0; m < 2; m++) for (int n = 0; n < 2; n++) S[i][j] += iL[i][m] * R0[4 * q + 2 * m + n] * L[n][j];
      S[0][1] = S[1][0] = (S[0][1] + S[1][0]) / 2;
      jacobi<2>(S, d + 2 * q, V);
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int m = 0; m < 2; m++) T[i][j] += L[i][m] * V[m][j];
      inv2(T, iT);
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) O[2 * q + i][2 * q + j] = T[i][j], iO[2 * q + i][2 * q + j] = iT[i][j];
    }
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
      D a = 0, b = 0;
      for (int m = 0; m < 2; m++) a += iO[i][m] * O[2 + m][2 + j], b += iO[2 + i][2 + m] * O[m][j];
      J[2 * i + j] = a; J[4 + 2 * i + j] = b;
    }
    for (int q = 0; q < 2; q++) for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
      D v = 0;
      for (int m = 0; m < 2; m++) for (int n = 0; n < 2; n++) v += iO[2 * q + i][2 * q + m] * R0[4 * q + 2 * m + n] * O[2 * q + n][2 * q + j];
      RO[4 * q + 2 * i + j] = v;
    }
    for (int i = 0; i < 4; i++) s[i] = pow(max(2 * fabs(d[i]), 1.), .25);
    if (!(max(max(s[0], s[1]), max(s[2], s[3])) < 1.68)) throw Fail("weights");   // s^4 < 8, used in the rounding bound
    // norms in the frame D = diag(O/s, O s)
    Z M[4][4], P[4][4];
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) M[i][j] = (i < 2) == (j < 2) ? RO[(i < 2 ? 0 : 4) + 2 * (i & 1) + (j & 1)] / (s[i] * s[j]) : 0.;
    nR = opnorm<4>(M); nA = nI = nJ = 0;
    for (int i = 0; i < 4; i++) nA = max(nA, s[i] * s[i]), nI = max(nI, 1 / (s[i] * s[i]));
    for (int q = 0; q < 2; q++) {
      for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) {
        D v = 0;
        for (int m = 0; m < 4; m++) v += iO[i][m] * (m < 2 ? -1 : 1) * O[m < 2 ? m + 2 : m - 2][j];
        P[i][j] = q ? v * s[i] / s[j] : v / s[i] * s[j];
      }
      nJ = max(nJ, opnorm<4>(P));
    }
    // L0 = ((1/2, 1), (2R, -1/2)): largest eigenvalues of the symmetric part, norm of the antisymmetric part
    M8 L0 = {}, H, K;
    for (int i = 0; i < 4; i++) { L0[i][i] = .5; L0[4 + i][4 + i] = -.5; L0[i][4 + i] = s[i] * s[i]; for (int j = 0; j < 4; j++) L0[4 + i][j] = 2 * M[i][j].real(); }
    for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) H[i][j] = (L0[i][j] + L0[j][i]) / 2, K[i][j] = (L0[i][j] - L0[j][i]) / 2;
    D w[8], a3[3];
    jacobi<8>(H, w, (D(*)[8])0); sort(w, w + 8); topsv(K, a3);
    for (int k = 0; k < 4; k++) Lam[k] = (k ? Lam[k - 1] : 0) + w[7 - k] + 1e-12, Ak[k] = (k + 1) * a3[0];
  }
  // For z in the polyellipse with the parameters rho = (rx, rx) (rho = 1 is the real box), checked on m x m/2 patches of the
  // distinguished boundary: dR >= |R(z)-R0| in the frame D. With X = O^-1 (inverse metric at z) O^-T - 1 (block diagonal):
  // epsu >= |X|, eps >= |s^-1 X s| and |s X s^-1|, kW = (1+eps)/(1-eps), the constant of Lemma 12.
  void deviation(D rx, int m, D& dR, D& kW, D* epsu = nullptr) const {
    vector<Z> cen;
    CEN = &cen; REC = true;
    const Dual K3(Ball(SQ3, 2e-16));
    kite<Dual>(Dual(Ball(xc, 0.), Ball(1.), Ball(0.)), Dual(Ball(tc, 0.), Ball(0.), Ball(1.)), K3);
    REC = false; dR = 0;
    D eps = 0, eu = 0, def = 0;
    for (int q = 0; q < 2; q++) for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {   // defect of the computed O at the centre
      D v = -(a == b);
      for (int c = 0; c < 2; c++) for (int e = 0; e < 2; e++) v += iO[2 * q + a][2 * q + c] * gi[c + e] * iO[2 * q + b][2 * q + e];
      def += fabs(v);
    }
    const D rad = PI / m * (rx + 1 / rx) / 2 * 1.0001, ex = rad * wx + 1e-15, et = rad * wt + 1e-15;
    auto pt = [&](int q) { D th = 2 * PI * (q + .5) / m; return (polar(rx, th) + polar(1 / rx, -th)) * .5; };
    try {
      for (int i = 0; i < m; i++) for (int j = 0; j < (m + 1) / 2; j++) {
        Z zx = xc + wx * pt(i), zt = tc + wt * pt(j);
        CEN = &cen; CP = 0;
        auto k = kite<Dual>(Dual(Ball(zx, ex), Ball(1.), Ball(0.)), Dual(Ball(zt, et), Ball(0.), Ball(1.)), K3);
        CEN = nullptr;
        auto k0 = kite<Ball>(Ball(zx, 0.), Ball(zt, 0.), Ball(SQ3, 2e-16));
        auto mean = [&](const Dual& u, const Ball& v) { return Ball(v.c, v.r + (abs(u.a.c) + u.a.r) * ex + (abs(u.b.c) + u.b.r) * et); };
        Z M[4][4] = {}, E[2][2] = {};
        D r2 = 0, e2 = 0;
        for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) if ((a < 2) == (b < 2)) {
          int q = a < 2 ? 0 : 1;
          D r = 0;
          for (int c = 0; c < 2; c++) for (int e = 0; e < 2; e++) {
            Ball B = mean(k.M[q][c][e], k0.M[q][c][e]);
            D w = iO[a][2 * q + c] * O[2 * q + e][b] / (s[a] * s[b]);
            M[a][b] += w * (B.c - R0[4 * q + 2 * c + e]); r += fabs(w) * B.r;
          }
          r2 += r * r;
        }
        dR = max(dR, opnorm<4>(M) + std::sqrt(r2));
        for (int q = 0; q < 2; q++) for (int w = -1; w <= 1; w++) {   // block q, weights s^w X s^-w
          for (auto& row : E) for (Z& v : row) v = 0.;
          e2 = 0;
          for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
            const D sw = w ? (w > 0 ? s[2 * q + a] / s[2 * q + b] : s[2 * q + b] / s[2 * q + a]) : 1.;
            D r = 0;
            for (int c = 0; c < 2; c++) for (int e = 0; e < 2; e++) {
              Ball B = mean(k.g[c + e], k0.g[c + e]);
              D f = iO[2 * q + a][2 * q + c] * iO[2 * q + b][2 * q + e] * sw;
              E[a][b] += f * (B.c - gi[c + e]); r += fabs(f) * B.r;
            }
            e2 += r * r;
          }
          D v = opnorm<2>(E) + std::sqrt(e2);
          if (w) eps = max(eps, v); else eu = max(eu, v);
        }
      }
    } catch (...) { CEN = nullptr; throw; }
    dR = dR * (1 + 1e-9) + 1e-13;
    D sm = 0;
    for (int i = 0; i < 4; i++) sm = max(sm, s[i] * s[i]);
    eps = eps * (1 + 1e-9) + sm * def + 1e-13; eu = eu * (1 + 1e-9) + def + 1e-13;
    if (!(eps < .99)) throw Fail("metric");
    if (epsu) *epsu = eu;
    kW = (1 + eps) / (1 - eps) * (1 + 1e-9);
  }
};
// matrices R and J in the frame O and the inverse metric at the Chebyshev nodes of the box, in quadruple precision
static Q node(int i, int n) { return cosq(M_PIq * (2 * i + 1) / (2 * n)); }
static void nodedata(const Box& B, int nx, vector<dd>& R, vector<Q>& g, dd* J) {
  R.resize(8 * nx * nx); g.resize(3 * nx * nx);
  const M4& O = B.O;
  Q iO[2][2][2];
  for (int q = 0; q < 2; q++) {
    Q a = O[2 * q][2 * q], b = O[2 * q][2 * q + 1], c = O[2 * q + 1][2 * q], d = O[2 * q + 1][2 * q + 1], e = a * d - b * c;
    iO[q][0][0] = d / e; iO[q][1][1] = a / e; iO[q][0][1] = -b / e; iO[q][1][0] = -c / e;
  }
  for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
    Q a = 0, b = 0;
    for (int m = 0; m < 2; m++) a += iO[0][i][m] * O[2 + m][2 + j], b += iO[1][i][m] * O[m][j];
    J[2 * i + j] = todd(a); J[4 + 2 * i + j] = todd(b);
  }
  for (int i = 0; i < nx; i++) for (int j = 0; j < nx; j++) {
    auto k = kite<Q>((Q)B.xc + (Q)B.wx * node(i, nx), (Q)B.tc + (Q)B.wt * node(j, nx), sqrtq((Q)3));
    int a = i * nx + j;
    for (int q = 0; q < 2; q++) for (int u = 0; u < 2; u++) for (int w = 0; w < 2; w++) {
      Q v = 0;
      for (int m = 0; m < 2; m++) for (int n = 0; n < 2; n++) v += iO[q][u][m] * k.M[q][m][n] * O[2 * q + n][2 * q + w];
      R[8 * a + 4 * q + 2 * u + w] = todd(v);
    }
    for (int q = 0; q < 3; q++) g[3 * a + q] = k.g[q];
  }
}

// ---------------------------------------------------------------- 7. chain bounds for the two halves of the path
struct Path {
  const Box& B;
  D b, gs, as;                          // centre value of beta (0 in the tail), end points of the middle parts
  vector<Cell<D>> C;
  int split, M;
  bool tail;
  vector<D> nb[4], ns;                  // nb[k][i,j] >= norm of the (k+1)-st exterior power of the centre propagator from cell j to cell i
  D dLj = 0;                            // bound for |L - L0| on the junction, set by bound()
  D& at(int k, int i, int j) { return nb[k][i * (M + 1) + j]; }
  Path(const Box& B, D b, D gs, D as, bool tail) : B(B), b(b), gs(gs), as(as), tail(tail) {
    if (!(gs < 1 && as < 1)) throw Fail("gs");
    cells<D>(b, gs, as, NC, C, split, 2, false, tail);
    M = C.size(); ns.resize(M);
    for (auto& v : nb) v.assign((M + 1) * (M + 1), 0.);
    vector<array<array<D, 8>, 8>> S(M);
    for (int i = 0; i < M; i++) {
      State X;
      for (int a = 0; a < 4; a++) { X.y[a] = X.p[a] = bc(0); X.y[a][a] = 1; X.p[a][a + 4] = 1; }
      step(C[i], B.RO, B.J, X, NC);
      auto sc = [&](int a) { return a < 4 ? B.s[a] : 1 / B.s[a - 4]; };
      M8 T;
      for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) T[a][c] = S[i][a][c] = (a < 4 ? X.y[a][c] : X.p[a - 4][c]) * sc(a) / sc(c);
      D u[4]; topsv(T, u); ns[i] = u[0];
    }
    for (int part = 0; part < 2; part++) {
      int lo = part ? split : 0, hi = part ? M : split;
      for (int j = lo; j <= hi; j++) {
        M8 X = {};
        for (int i = 0; i < 8; i++) X[i][i] = 1;
        for (int k = 0; k < 4; k++) at(k, j, j) = 1 + 1e-12;
        for (int i = j; i < hi; i++) {
          M8 Y;
          for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) { D v = 0; for (int e = 0; e < 8; e++) v += S[i][a][e] * X[e][c]; Y[a][c] = v; }
          memcpy(X, Y, sizeof X);
          D u[4]; topsv(X, u);
          for (int k = 0; k < 4; k++) at(k, i + 1, j) = u[k];
        }
      }
    }
  }
  // bound for the k-th exterior power of the two halves if cell i is perturbed by at most dl[i]
  void chain(int k, const vector<D>& dl, D* r) {
    for (int part = 0; part < 2; part++) {
      int lo = part ? split : 0, hi = part ? M : split;
      vector<D> n(M + 1, 0.), dk(M);
      for (int i = lo; i < hi; i++) { D d = dl[i], u = ns[i]; dk[i] = 0; for (int e = 0; e < k; e++) dk[i] = dk[i] * (u + d) + pow(u, e) * d; }   // (u+d)^k - u^k
      n[lo] = 1;
      for (int i = lo + 1; i <= hi; i++) { D s = at(k - 1, i, lo); for (int j = lo; j < i; j++) s += at(k - 1, i, j + 1) * dk[j] * n[j]; n[i] = s; }
      r[part] = n[hi] * (1 + 1e-12);
    }
  }
  // out[k-1] >= log of |f_k| exp(2 Lam_k Re eta)/binom(4,k) for |Re eta| <= re, |Im eta| <= im, beta = b exp(eta), and shapes with the
  // deviations dR, kW. gap is the length of the junction at eta = 0. dlo: cell perturbations, lr: bounds of the halves.
  void bound(D re, D im, D gap, D dR, D kW, D* out, vector<D>* dlo = nullptr, D (*lr)[2] = nullptr) {
    D bb = b * b, t = hypot(re, im), E1 = expm1(t), E2 = expm1(2 * t), dX = bb * E2, X = bb * (1 + E2), er = std::exp(re);
    bool wide = im > PI / 4 * (1 - 1e-9);
    vector<D> dl(M);
    for (int i = 0; i < M; i++) {
      Cell<D>& c = C[i];
      D A, AK, AKK, Gm, dA = 0, dAK = 0, dAKK = 0, dG, p = c.p, q = c.q, den = 1;
      if (c.kind == 0) { if (wide) den = 1 - X; A = 1 / p; AK = 2 / p; AKK = 4 / p; Gm = 2 * q * (1 + bb); dG = 2 * q * dX / den; }
      else if (c.kind == 1) { if (wide) den = 1 - p * p * er * er; A = 1; AK = 2 * q; AKK = min(4., 4 * q * q); Gm = 2 * (1 + bb); dG = (2 * dX + 2 * (1 + bb) * p * p * E2) / den; }
      else if (c.kind == 2) { if (wide) den = 1 - q * q * er * er; A = 1; AK = 2 * q; AKK = min(4., 4 * q * q); Gm = 2 * (1 + bb); dA = q * q * E2 / den; dAK = 2 * q * E1 / den + 2 * q * dA; dAKK = 4 * dA; dG = 2 * dX; }
      else { if (wide) den = 1 - X; A = 1; AK = 2 * b; AKK = 4 * bb; Gm = 1 + bb; dA = dX / den; dAK = 2 * b * E1 / den + 2 * b * dA; dAKK = 4 * dA; dG = dX; }
      if (!(den > .3)) throw Fail("den");
      D De = dAK * B.nJ + max(dA * B.nA, (Gm + dG) * dR + dG * B.nR + dAKK * B.nI), L = c.eta + AK * B.nJ + max(A * B.nA, Gm * B.nR + AKK * B.nI);
      dl[i] = c.h * De * std::exp(c.h * (L + De)) + CENTRE;
    }
    D a2 = b * std::exp(gap), g1 = std::sqrt(a2);
    if (wide && !(a2 < .3)) throw Fail("a2");
    D dn = wide ? 1 - a2 : 1;
    dLj = max((2 * (1 + X) * dR + 2 * dX * B.nR + 2 * bb * B.nR + 2 * (1 + X) * a2 * (B.nR + dR) + 4 * a2 * B.nI) / dn, a2 * B.nA / dn) + 2 * g1 * B.nJ / dn;
    for (int k = 1; k <= 4; k++) {
      D r[2];
      chain(k, dl, r);
      if (lr) lr[k - 1][0] = r[0], lr[k - 1][1] = r[1];
      out[k - 1] = 2 * (std::log(r[0] * r[1]) + gap * B.Lam[k - 1] + im * B.Ak[k - 1] + hypot(gap + re, im) * k * dLj) + k * std::log(kW) + 1e-9;
    }
    if (dlo) *dlo = dl;
  }
  // the same perturbation bounds for the tail (beta = 0, only the shape is perturbed)
  vector<D> taildeltas(D dr) {
    vector<D> dl(M);
    for (int i = 0; i < M; i++) {
      Cell<D>& c = C[i];
      D A = 1, AK, AKK, Gm;
      if (c.kind == 0) A = 1 / c.p, AK = 2 / c.p, AKK = 4 / c.p, Gm = 2 * c.q;
      else if (c.kind == 3) AK = 0, AKK = 0, Gm = 1;
      else AK = 2 * c.q, AKK = min(4., 4 * c.q * c.q), Gm = 2;
      D De = Gm * dr, L = c.eta + AK * B.nJ + max(A * B.nA, Gm * B.nR + AKK * B.nI);
      dl[i] = c.h * De * std::exp(c.h * (L + De)) + CENTRE;
    }
    return dl;
  }
  // error of one computed node step of the given order: truncation and rounding, by a scalar majorant recurrence.
  // norm: Euclidean norm of (Y, P/sg) in the frame O with factor cT for the change to the frame D. c carries the series to order KE at beta = bn.
  D steperror(const Cell<D>& c, int order, D bn, D cT, D sg, D nRT, D nJT, D unit = UDD, D* rounding = nullptr, bool sharp = false) {
    const int K = KE;
    D b2 = bn * bn, g0 = 0;
    vector<D> Aal, Aga, Aak, Aakk, akk, l(K + 1), lA(K + 1), k0(K + 1, 0.);
    auto absinv = [](const vector<D>& a, D a0) { int n = a.size(); vector<D> r(n, 0.); r[0] = 1 / a0; for (int k = 1; k < n; k++) { D s = 0; for (int j = 1; j <= k; j++) s += a[j] * r[k - j]; r[k] = s / a0; } return r; };
    if (c.kind == 0) {
      auto ch = expser<D>(c.p, 1, K); Aal = absinv(ch, c.p);
      auto De = expser<D>(b2 * c.p * c.p, 2, K); Aga = absinv(De, 1.);
      vector<D> t; smul(ch, Aga, t); for (auto& e : t) e *= 2 * (1 + b2);
      Aga = t; k0[0] = 2;
    } else if (c.kind == 3) { Aal = absinv(expser<D>(1., 1, K), 1.); Aga = vector<D>(K + 1, 0.); Aga[0] = 1 + b2; k0[0] = 2 * bn; }
    else { D a = c.p * std::exp(-c.h); g0 = c.q; Aal = absinv(expser<D>(g0 * g0, 2, K), 1.); Aga = absinv(expser<D>(a * a, 2, K), 1.); for (auto& e : Aga) e *= 2 * (1 + b2); k0 = expser<D>(2 * g0, 1, K); }
    smul(Aal, k0, Aak); smul(Aak, k0, Aakk); smul(c.ak, c.ka, akk);
    // sup of the coefficients on a disc of radius r0
    D A_, G_, K_, r0 = 1;
    if (c.kind == 0) { D x = acosh(max(1., c.p)) + 1; A_ = 1 / cos(1.); K_ = 2; G_ = 2 * cosh(x) * (1 + b2) / max(1e-3, 1 - b2 * (1 + .4162 * cosh(2 * x)) / 2); }
    else if (c.kind == 3) { r0 = .8; K_ = 2 * bn; G_ = 1 + b2; A_ = 1 / (.282 - 2.34 * b2); }
    else { A_ = 1 / sin(2.); G_ = 2 * (1 + b2) * A_; K_ = 2 * g0 * std::exp(1.); }
    D Ls = c.eta + A_ * K_ * nJT + max(A_ * sg, (G_ * nRT + A_ * K_ * K_ * nJT * nJT) / sg);
    for (int j = 0; j <= K; j++) {
      D w = (4 * j + 20) * U53;
      lA[j] = Aak[j] * nJT + max(Aal[j] * sg, (Aga[j] * nRT + Aakk[j] * nJT * nJT) / sg);
      D t = (fabs(c.ak[j]) + w * Aak[j]) * nJT + max((fabs(c.al[j]) + w * Aal[j]) * sg, ((fabs(c.ga[j]) + w * Aga[j]) * nRT + (fabs(akk[j]) + w * Aakk[j]) * nJT * nJT) / sg);
      l[j] = min(t, Ls * pow(r0, -j));
    }
    l[0] += c.eta; lA[0] += c.eta;
    vector<D> cc(K + 2, 0.), rr(K + 2, 0.);
    cc[0] = 1;
    for (int k = 0; k <= K; k++) {
      D s = 0, r = 0;
      for (int j = 0; j <= k; j++) s += l[j] * cc[k - j], r += l[j] * rr[k - j] + (j <= order ? (4 * j + 20) * lA[j] * cc[k - j] : 0);
      cc[k + 1] = s / (k + 1); rr[k + 1] = r / (k + 1) + (6 * k + 440) * cc[k + 1];
    }
    D tr = 0, ro = 0, su = 0, hh = c.h, p = 1, be = 1e300;
    for (int k = 0; k <= K + 1; k++) { if (k > order) tr += cc[k] * p; else ro += rr[k] * p, su += cc[k] * p; p *= hh; }
    for (D s = .3; s < r0 - .05; s += .05) be = min(be, std::exp(-r0 * Ls * std::log(1 - s / r0) + (K + 2) * std::log(hh / s)) / (1 - hh / s));
    if (rounding && sharp) {   // sharp count: a compensated sum of n products has error below a(n) V2 sum|products|, a(n) = n^2/2 + 7n + 16
      const D inp = 4000 * max(1., 1 / nRT);   // rounding of the coefficients, of R and of the node, in units V2
      ro = su = 0; p = 1; rr[0] = 0;
      for (int k = 0; k < order; k++) {
        D s = 0, r = 0, n = k + 2, chi = 2 * (2 * (n * n / 2 + 7 * n + 16) + 134) + inp;
        for (int j = 0; j <= k; j++) s += lA[j] * cc[k - j], r += l[j] * rr[k - j];
        rr[k + 1] = (r + chi * s) / (k + 1);
      }
      for (int k = 0; k <= order; k++) { ro += rr[k] * p; su += 70 * (k + 1) * cc[k] * p; p *= hh; }
      *rounding = cT * V2 * (ro + su); return cT * (tr + be);
    }
    if (rounding) { *rounding = cT * unit * (ro + 60 * su); return cT * (tr + be); }
    return cT * (unit * (ro + 60 * su) + tr + be);
  }
  // the same bound for the cells of the centre path, which are computed in double precision with order NC
  D centrebound() {
    Z Ma[4][4] = {}, Ja[4][4] = {};
    const D sg = 1.6;
    for (int p = 0; p < 2; p++) for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) Ma[2 * p + i][2 * p + j] = fabs(B.RO[4 * p + 2 * i + j]), Ja[2 * p + i][2 - 2 * p + j] = fabs(B.J[4 * p + 2 * i + j]);
    D a = 1e300, c = 0, mx = 0;
    for (int i = 0; i < 4; i++) { D u = B.s[i]; a = min(a, min(u, sg / u)); c = max(c, max(u, sg / u)); }
    D cT = c / a, nRT = opnorm<4>(Ma) , nJT = opnorm<4>(Ja);
    vector<Cell<D>> N; int m;
    cells<D>(b, gs, as, KE, N, m, 2, false, tail);
    for (auto& c : N) mx = max(mx, steperror(c, NC, b, cT, sg, nRT, nJT, 16 * U53));
    return mx;
  }
  void centrecheck() { if (!(3 * centrebound() < CENTRE)) throw Fail("centre"); }
  // q[part] = (bound of the chain for dl + e) - (bound for dl), divided by nn[part], by a recursion for the difference (no cancellation)
  void chaindiff(int k, const vector<D>& dl, D e, const D* nn, D* q) {
    for (int part = 0; part < 2; part++) {
      int lo = part ? split : 0, hi = part ? M : split;
      vector<D> u(M + 1, 0.), v(M + 1, 0.), dk(M), ek(M);
      for (int i = lo; i < hi; i++) {
        D d = dl[i], w = ns[i];
        dk[i] = ek[i] = 0;
        for (int m = 0; m < k; m++) dk[i] = dk[i] * (w + d) + pow(w, m) * d, ek[i] = ek[i] * (w + d + e) + pow(w + d, m) * e;   // (w+d)^k - w^k, (w+d+e)^k - (w+d)^k
      }
      u[lo] = 1;
      for (int i = lo + 1; i <= hi; i++) {
        u[i] = at(k - 1, i, lo);
        for (int j = lo; j < i; j++) u[i] += at(k - 1, i, j + 1) * dk[j] * u[j], v[i] += at(k - 1, i, j + 1) * ((dk[j] + ek[j]) * v[j] + ek[j] * u[j]);
      }
      q[part] = v[hi] / nn[part] * (1 + 1e-9);
    }
  }
  // Errors of the computed N (Section 6.7). et, er: truncation and rounding error of one step.
  // rt[k-1]: relative error of the k-th exterior power from the truncation, a perturbation S+E of each step.
  // rho: relative error of N itself from the rounding, which acts on each column separately.
  // Both are relative to the chain bounds n. A node cell is one or two centre cells, F bounds the inverse of a centre cell.
  void nodeerror(int order, const vector<D>& dl, const D (*n)[2], D lb, D h, int nz, D gap, D dRr, D kWr, D* rt, D& rho, bool sharp = false) {
    Z Ma[4][4] = {}, Ja[4][4] = {};
    const D sg = 1.6;
    for (int p = 0; p < 2; p++) for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) Ma[2 * p + i][2 * p + j] = fabs(B.RO[4 * p + 2 * i + j]), Ja[2 * p + i][2 - 2 * p + j] = fabs(B.J[4 * p + 2 * i + j]);
    D a = 1e300, c = 0, et = 0, er = 0, F = 1;
    for (int i = 0; i < 4; i++) { D u = B.s[i]; a = min(a, min(u, sg / u)); c = max(c, max(u, sg / u)); }
    if (sharp && !(kWr < 1.2)) throw Fail("sharp");   // used in the count for the entries of R
    D cT = c / a, nRT = opnorm<4>(Ma) + 1.5 * dRr * B.nA, nJT = opnorm<4>(Ja);
    for (int l = 0; l < (tail ? 1 : nz); l++) {
      D bn = tail ? 0 : std::exp(lb + h * cos(PI * (l + .5) / nz));
      vector<Cell<D>> N; int m;
      cells<D>(bn, gs, as, KE, N, m, 1, !tail, tail);
      for (auto& c : N) { D r; et = max(et, steperror(c, order, bn, cT, sg, nRT, nJT, UDD, &r, sharp)); er = max(er, r); }
    }
    er *= std::sqrt(8.) * (1 + 1e-9);                 // from columns to the operator norm
    for (int i = 0; i < M; i++) F = max(F, ns[i] + dl[i]);
    F *= kWr;
    int nj = tail ? 0 : (int)ceil(2 * gap / HE) + 1;
    D q[2];
    for (int k = 1; k <= 4; k++) {
      chaindiff(k, dl, F * et, n[k - 1], q);
      rt[k - 1] = (q[0] * (1 + q[1]) + q[1] + k * nj * et * std::exp((k - 1) * HE * (B.Lam[0] + dLj))) * 1.01;
    }
    vector<D> d2 = dl;
    for (auto& d : d2) d += F * et;
    chaindiff(1, d2, F * er, n[0], q);
    rho = (q[0] * (1 + q[1]) + q[1] + nj * er) * 1.01 + 1e4 * (sharp ? V2 : UDD) * cT * cT;
  }
};

// ---------------------------------------------------------------- 8. Chebyshev coefficients and the bisection
// everything in this part is done in quadruple precision. the error bound is in Section 6.7 (Coefficients)
struct Poly { int n[3]; vector<Q> q[4]; };
static vector<Q> chebmatrix(int n) {   // coefficient i from the value at node j. the angle is reduced exactly
  vector<Q> V(n * n);
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) V[i * n + j] = (Q)(i ? 2 : 1) / n * cosq(M_PIq * ((i * (2 * j + 1)) % (4 * n)) / (2 * n));
  return V;
}
static vector<Q> halfmatrix(int n, int s) {   // coefficients of p((x-1)/2) (s=0) or p((x+1)/2) (s=1)
  auto V = chebmatrix(n);
  vector<Q> H(n * n, 0), T(n * n);
  for (int k = 0; k < n; k++) { Q a = acosq((node(k, n) + (s ? 1 : -1)) / 2); for (int j = 0; j < n; j++) T[k * n + j] = cosq(j * a); }
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) H[i * n + j] += V[i * n + k] * T[k * n + j];
  return H;
}
static void apply(vector<Q>& q, const int* n, int ax, const vector<Q>& H) {
  int a = ax == 0 ? 1 : ax == 1 ? n[0] : n[0] * n[1], m = n[ax], c = ax == 0 ? n[1] * n[2] : ax == 1 ? n[2] : 1;
  vector<Q> r(q.size(), 0);
#pragma omp parallel for collapse(2) schedule(static) if (q.size() > 2000)   // used only if one line is tested alone
  for (int i = 0; i < a; i++) for (int j = 0; j < m; j++) for (int k = 0; k < m; k++) { Q h = H[j * m + k]; if (h != 0) for (int l = 0; l < c; l++) r[(i * m + j) * c + l] += h * q[(i * m + k) * c + l]; }
  q.swap(r);
}
static void tochebyshev(Poly& P) { for (int ax = 0; ax < 3; ax++) { auto V = chebmatrix(P.n[ax]); for (int k = 0; k < 4; k++) apply(P.q[k], P.n, ax, V); } }
static D abssum(const vector<Q>& q) { Q s = 0; for (Q v : q) s += fabsq(v); return (D)s; }
// true if on every leaf |p_k| > lim[k] for some k < kmax. worst: smallest quotient (lower bound of |p_k|)/lim[k] of the accepted leaves
static bool leaves(const Poly& P, const D* lim, int kmax, int& cnt, D& worst) {
  vector<Q> H[3][2];
  for (int a = 0; a < 3; a++) for (int s = 0; s < 2; s++) H[a][s] = halfmatrix(P.n[a], s);
  struct It { vector<Q> q[4]; int d; };
  vector<It> st;
  st.push_back({{P.q[0], P.q[1], P.q[2], P.q[3]}, 0});
  cnt = 0; worst = 1e300;
  D S0[4];
  for (int k = 0; k < 4; k++) S0[k] = abssum(P.q[k]);
  while (!st.empty()) {
    It I = move(st.back()); st.pop_back();
    D best = -1e300, br = -1e300;
    int bk = 0;
    for (int k = 0; k < kmax; k++) {
      Q sq = 0;
      for (Q v : I.q[k]) sq += fabsq(v);
      const D s = (D)sq, low = (D)(2 * fabsq(I.q[k][0]) - sq);
      best = max(best, (low - 4e-13 * (I.d + 1) * S0[k]) / lim[k]);
      if (low / s > br) br = low / s, bk = k;
    }
    if (best > 1) { cnt++; worst = min(worst, best); continue; }
    if (I.d >= 90 || cnt + (int)st.size() > 200000) return false;
    D v[3] = {0, 0, 0};
    int a = 0;
    for (int i = 0; i < P.n[0]; i++) for (int j = 0; j < P.n[1]; j++) for (int k = 0; k < P.n[2]; k++, a++) { D u = fabs((D)I.q[bk][a]); if (i) v[0] += u; if (j) v[1] += u; if (k) v[2] += u; }
    int ax = max_element(v, v + 3) - v;
    for (int s = 0; s < 2; s++) {
      It J; J.d = I.d + 1;
      for (int k = 0; k < 4; k++) { J.q[k] = I.q[k]; if (k < kmax) apply(J.q[k], P.n, ax, H[ax][s]); }
      st.push_back(move(J));
    }
  }
  return true;
}

// ---------------------------------------------------------------- 9. the test of one box, bands 0 to 30
struct Result { bool ok = false, second = false; int leaves = 0; D worst = 0, err[4] = {0, 0, 0, 0}, size[4] = {0, 0, 0, 0}; };   // size: sum of the absolute coefficients, err: total error relative to it
struct Item { int band, i, j, ni, nj; D rx, rz; int nx, nz, order, kmax; };
const D BINOM[4] = {4, 6, 4, 1};
static const D EDGE[] = {1.35, 1.45, 1.57, 1.73, 1.93, 2.2, 2.55, 3.0, 3.6, 4.4, 5.4, 6.8, 8.4, 10.2, 12.2, 14.2, 16.2, 18.2, 20.2, 22.2, 24.2, 26.2, 28.2, 30.2, 32.2, 34.2, 36.2, 38.2, 40.2, 42.2, 44.2, 46.2};
const int TAILBAND = 31;                    // bands 0..30 are EDGE[r] <= -log(beta) <= EDGE[r+1], band 31 is -log(beta) >= EDGE[31]
static Box makebox(const Item& I) {         // cells of the grid x = 1/4 + i/1024, t = 0.86 + 0.00025 j, slightly enlarged
  return Box(.25 + (I.i + I.ni / 2.) / 1024, .86 + (I.j + I.nj / 2.) * .00025, I.ni / 2048. + 1e-12, I.nj * .000125 + 1e-12);
}
static Result attempt(const Item& I, bool sharp) {
  Result o;
  const D lb = -(EDGE[I.band] + EDGE[I.band + 1]) / 2, h = (EDGE[I.band + 1] - EDGE[I.band]) / 2 + 1e-12;
  const D re = h * (I.rz + 1 / I.rz) / 2, im = h * (I.rz - 1 / I.rz) / 2, b = std::exp(lb);
  Box B = makebox(I);
  D dR, kW, dRr, kWr, bd[4], br[4], n[4][2], rel[4], lim[4];
  B.deviation(I.rx, 48, dR, kW); B.deviation(1, 48, dRr, kWr);
  Path G(B, b, std::sqrt(b) * std::exp(re / 2), std::sqrt(b) * std::exp(re / 2), false);
  vector<D> dl;
  G.centrecheck();
  G.bound(re, im, re, dR, kW, bd);               // complex neighbourhood
  G.bound(h, 0, re, dRr, kWr, br, &dl, n);       // real box
  D rho;
  G.nodeerror(I.order, dl, n, lb, h, I.nz, re, dRr, kWr, rel, rho, sharp);
  for (int k = 4; k >= 1; k--) {                    // |wedge^k (N+E) - wedge^k N| <= sum_j binom(k,j) |E|^j |wedge^(k-j) N|, |E| <= rho |N|
    D v = 0, rj = 1, bin = 1;
    for (int j = 1; j <= k; j++) {
      rj *= rho; bin = bin * (k - j + 1) / j;
      D low = k > j ? br[k - j - 1] : 0, Ll = k > j ? B.Lam[k - j - 1] : 0;
      v += bin * rj * (1 + (k > j ? rel[k - j - 1] : 0)) * std::exp((j * br[0] + low - br[k - 1]) / 2 + fabs(j * B.Lam[0] + Ll - B.Lam[k - 1]) * h);
    }
    rel[k - 1] += v * (1 + 1e-9);
  }
  // values at the nodes
  Poly P;
  P.n[0] = P.n[1] = I.nx; P.n[2] = I.nz;
  const int N = I.nx * I.nx;
  for (auto& q : P.q) q.assign(N * I.nz, 0.);
  vector<dd> R; vector<Q> g; dd J[8];
  nodedata(B, I.nx, R, g, J);
  for (int l = 0; l < I.nz; l++) {
    Q z = node(l, I.nz);
    vector<Cell<Q>> C; int sp;
    cells<Q>(expq(lb + h * z), G.gs, G.as, I.order, C, sp, 1, true, false);
    auto K = convert(C);
    Q w[4];
    for (int k = 0; k < 4; k++) w[k] = expq(2 * (Q)B.Lam[k] * h * z);
#pragma omp parallel for schedule(dynamic, 16)   // used only if one line is tested alone. the nodes are independent
    for (int a = 0; a < N; a++) {
      StateDD X; identity(X);
      for (auto& c : K) stepdd(c, &R[8 * a], J, X, I.order);
      Q e[4]; invariants(X, &g[3 * a], B.O, e);
      for (int k = 0; k < 4; k++) P.q[k][a * I.nz + l] = e[k] * w[k];
    }
  }
  tochebyshev(P);
  // error bounds
  auto S = [](D r) { return 1 / (1 - 1 / r); };
  const D Sx = S(I.rx), Sz = S(I.rz), tx = pow(I.rx, -I.nx) * Sx, tz = pow(I.rz, -I.nz) * Sz, leb = std::sqrt(8. * N * I.nz);
  for (int k = 0; k < 4; k++) {
    const D s = abssum(P.q[k]);
    D ip = 16 * BINOM[k] * std::exp(bd[k]) * (2 * tx * Sx * Sz + Sx * Sx * tz) * (1 + 1e-9);
    // rounding in the evaluation of e_k from N (Section 6.7): the error of K is 3e-28 |K|, the arithmetic is bounded by sums of
    // absolute values for k<4 and through the backward error of the elimination for k=4
    const D *L = B.Lam;
    D ev = k == 0 ? 1e-26 * std::exp(br[0])
         : k == 1 ? 1e-28 * std::exp(2 * br[0] + 2 * fabs(L[1] - 2 * L[0]) * h) + 1e-26 * std::exp(br[0] + br[1] / 2 + fabs(L[1] - 2 * L[0]) * h)
         : k == 2 ? 1e-28 * std::exp(3 * br[0] + 2 * fabs(L[2] - 3 * L[0]) * h) + 1e-26 * std::exp((br[0] + br[1] + br[2]) / 2 + fabs(L[2] - L[0] - L[1]) * h)
         : 0;
    if (k == 3) {   // |e_4 error| <= kappa^4 (2 W e + e^2), W = |wedge^4 N|, e <= 1.3e-27 |N| |wedge^3 N| + 6e-55 |N|^4
      const D a1 = std::exp((br[0] + br[2]) / 2 + fabs(L[3] - L[0] - L[2]) * h), a2 = std::exp(2 * br[0] + fabs(L[3] - 4 * L[0]) * h), w4 = std::exp(br[3] / 2);
      ev = 1e-26 * a1 * w4 + 1e-53 * a2 * w4 + 1e-53 * a1 * a1 + 1e-107 * a2 * a2;
    }
    D rn = leb * BINOM[k] * (std::exp(br[k]) * rel[k] * (2 + rel[k]) + ev);
    lim[k] = (BINOM[k] * std::exp(2 * B.Lam[k] * h) + ip + rn + 1e-12 * s) * (1 + 1e-9);
    o.err[k] = (ip + rn) / s; o.size[k] = s;
  }
  o.ok = leaves(P, lim, I.kmax, o.leaves, o.worst);
  return o;
}

// If the test fails with the coarse rounding bound, or passes with a margin below 1.09, it is repeated with a Taylor order larger by 8 (at most 47) and the sharp count.
static Result testbox(const Item& I) {
#ifndef SECOND
  Result r = attempt(I, false);
  if (r.ok && r.worst >= 1.09) return r;
#endif
  Item K = I; K.order = min(I.order + 8, 47);
  Result q = attempt(K, true);
  q.second = true;
  return q;
}

// ---------------------------------------------------------------- 10. the test of one box, beta <= exp(-EDGE[31])
struct Eig { D tA0 = 1e9, tA1 = -1e9, tB0 = 1e9, tB1 = -1e9, u1 = -1e9; };
static Eig eigenranges(const Item& I, const Box& B, int m) {   // real box, m x m subboxes, Bauer-Fike in the frame of each subbox
  Eig e;
  for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) {
    Box C(B.xc + B.wx * (2 * i + 1 - m) / m, B.tc + B.wt * (2 * j + 1 - m) / m, B.wx / m * (1 + 1e-9), B.wt / m * (1 + 1e-9));
    D dr, kw, sm = 0;
    C.deviation(1, 16, dr, kw);
    for (int q = 0; q < 4; q++) sm = max(sm, C.s[q] * C.s[q]);
    dr = sm * dr * (1 + 1e-9);
    D a = max(C.d[0], C.d[1]), b = max(C.d[2], C.d[3]), u = max(min(C.d[0], C.d[1]), min(C.d[2], C.d[3]));
    if (!(min(a, b) - dr > u + dr)) throw Fail("separation");
    e.tA0 = min(e.tA0, a - dr); e.tA1 = max(e.tA1, a + dr); e.tB0 = min(e.tB0, b - dr); e.tB1 = max(e.tB1, b + dr); e.u1 = max(e.u1, u + dr);
  }
  return e;
}
static Result testtail(const Item& I) {
  Result o;
  const D gs = 1e-10, as = 1e-5, beta0 = std::exp(-EDGE[TAILBAND]) * (1 + 1e-12), T0 = std::log(as * gs / beta0) * (1 - 1e-12);
  Box B = makebox(I);
  D dR, kW, dRr, kWr, er, n[4][2], m[4][2], rel[4];
  B.deviation(I.rx, 48, dR, kW); B.deviation(1, 48, dRr, kWr, &er);
  Path G(B, 0, gs, as, true);
  G.centrecheck();
  auto dl = G.taildeltas(dR), dq = G.taildeltas(dRr);
  for (int k = 1; k <= 4; k++) G.chain(k, dl, n[k - 1]), G.chain(k, dq, m[k - 1]);
  // spectral projectors on the polyellipse: circle of radius 1 around the largest eigenvalue of L0 in each block
  const int tA = B.d[0] > B.d[1] ? 0 : 1, tB = B.d[2] > B.d[3] ? 2 : 3, uA = 1 - tA, uB = 5 - tB;
  auto projector = [&](int t, int u) {
    if (!(B.d[t] > 1)) throw Fail("eigenvalue");
    D l = std::sqrt(.25 + 2 * B.d[t]), s2 = B.s[u] * B.s[u], nl = .5 + max(s2, 2 * fabs(B.d[u]) / s2), z = l - 1, mu2 = fabs(.25 + 2 * B.d[u]);
    if (!(z * z > mu2)) throw Fail("projector");
    D mm = max(max(1., 1 / (2 * l - 1)), (z + nl) / (z * z - mu2)) * (1 + 1e-12);
    if (!(1 / mm > 2 * dR)) throw Fail("projector");
    return 1 / (1 / mm - 2 * dR);
  };
  const D pA = projector(tA, uA), pB = projector(tB, uB);
  // the real box: eigenvalues, change of frame between the centre and a point
  Eig E = eigenranges(I, B, 8);
  D sm = 0;
  for (int i = 0; i < 4; i++) sm = max(sm, B.s[i] * B.s[i]);
  D de = sm * dRr * (1 + 1e-9), tp = min(B.d[tA], B.d[tB]), gp = min(B.d[tA] - B.d[uA], B.d[tB] - B.d[uB]);
  if (!(gp > 2 * de + .4 && max(fabs(B.d[uA]), fabs(B.d[uB])) + de < .5 && tp - de > .5)) throw Fail("frame");
  D qq = pow(tp / (tp - de), .25), nu = 1 / std::sqrt(1 - er), tau = nu * de / (gp - de) * (1 + er) / (1 - er), kD = pow(qq * nu + tau * qq * std::sqrt(sm), 2) * (1 + 1e-9);
  D lA0 = std::sqrt(.25 + 2 * E.tA0), lA1 = std::sqrt(.25 + 2 * E.tA1), lB0 = std::sqrt(.25 + 2 * E.tB0), lB1 = std::sqrt(.25 + 2 * E.tB1), lm = min(lA0, lB0);
  if (!(E.u1 < .5)) throw Fail("rest");
  D mu = std::sqrt(.25 + pow((1 + 2 * max(E.u1, -.5)) / 2, 2)) * (1 + 1e-12);
  if (!(lm > mu)) throw Fail("rest");
  // range of the weight u of the block A
  D ulo = lA0 > lB1 ? 1 / (1 + std::exp(-(lA0 - lB1) * T0)) - 1e-14 : 0, uhi = lB0 > lA1 ? 1 / (1 + std::exp((lB0 - lA1) * T0)) + 1e-14 : 1;
  // distance to the model for 0 < beta <= beta0
  D aM = beta0 / gs, gM = beta0 / as, b2 = beta0 * beta0, nRr = B.nR + dRr;
  D ex = max(6 * b2 * nRr, max((2 * b2 + 2 * aM * aM) * nRr, max(2 * gM * B.nJ + gM * gM * (B.nA + 4 * B.nI) + 2 * b2 * nRr, b2 * B.nA + 2 * beta0 * B.nJ + 4 * b2 * B.nI + b2 * nRr)));
  D Lm = 2. * B.nJ + max(B.nA, 3 * nRr + 4 * B.nI) + .5, ec = .125 * ex * std::exp(.125 * (Lm + 2 * ex + 1));
  D dm = kD * (2 * gs * B.nJ + gs * gs * (B.nA + 4 * B.nI) + (as * as * (1 + b2) + 2 * beta0) * nRr), eps[2];
  for (int k = 0; k < 2; k++) {
    D x[2], K = pow(kD, k + 1);
    G.chaindiff(k + 1, dq, ec, m[k], x);
    D n1 = K * m[k][0], n2 = K * m[k][1], d1 = n1 * x[0], d2 = n2 * x[1], ed = std::exp((k + 1) * dm);
    D De = d2 * ed * (n1 + d1) + n2 * ed * d1 + n1 * n2 * (expm1((k + 1) * dm) + std::exp(-(lm - mu) * T0));
    eps[k] = BINOM[k] * (2 * n1 * n2 * De + De * De) * (1 + 1e-9);
  }
  // values at the nodes: third variable = weight u
  D rho;
  G.nodeerror(I.order, dq, m, 0, 0, 1, 0, dRr, kWr, rel, rho);
  rel[1] += (8 * rho * (1 + rel[0]) + 4 * rho * rho) * pow(m[0][0] * m[0][1], 2) / (m[1][0] * m[1][1]) * (1 + 1e-9); rel[0] += rho;
  Poly P;
  const int nx = I.nx;
  P.n[0] = P.n[1] = nx; P.n[2] = 3;
  for (auto& q : P.q) q.assign(3 * nx * nx, 0.);
  vector<Cell<Q>> C; int sp;
  cells<Q>((Q)0, gs, as, I.order, C, sp, 1, false, true);
  auto K = convert(C);
  vector<dd> R; vector<Q> g; dd J[8];
  nodedata(B, nx, R, g, J);
  for (int a = 0; a < nx * nx; a++) {
    Q N[2][8][8], F[2][8][8] = {};
    for (int p = 0; p < 2; p++) {
      StateDD X; identity(X);
      for (int i = p ? sp : 0; i < (p ? (int)K.size() : sp); i++) stepdd(K[i], &R[8 * a], J, X, I.order);
      for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) { W& w = i < 4 ? X.y[i] : X.p[i - 4]; N[p][i][j] = (Q)w.h[j] + w.l[j]; }
    }
    for (int q = 0; q < 2; q++) {   // F[q] = N2 Pi_q N1 with the spectral projector Pi_q of L0
      Q r[2][2], Pi[8][8] = {}, T[8][8] = {};
      for (int i = 0; i < 4; i++) r[i >> 1][i & 1] = toq(R[8 * a + 4 * q + i]);
      Q tr = r[0][0] + r[1][1], det = r[0][0] * r[1][1] - r[0][1] * r[1][0], sq = sqrtq(tr * tr / 4 - det), r1 = tr / 2 + sq, l = sqrtq((Q).25 + 2 * r1);
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
        Q p = (r[i][j] - (i == j ? tr / 2 - sq : (Q)0)) / (2 * sq) / (2 * l);
        int u = 2 * q + i, v = 2 * q + j;
        Pi[u][v] = (l + (Q).5) * p; Pi[u][4 + v] = p; Pi[4 + u][v] = 2 * r1 * p; Pi[4 + u][4 + v] = (l - (Q).5) * p;
      }
      for (int i = 0; i < 8; i++) for (int k = 0; k < 8; k++) if (Pi[i][k] != 0) for (int j = 0; j < 8; j++) T[i][j] += Pi[i][k] * N[0][k][j];
      for (int i = 0; i < 8; i++) for (int k = 0; k < 8; k++) for (int j = 0; j < 8; j++) F[q][i][j] += N[1][i][k] * T[k][j];
    }
    auto value = [&](Q cA, Q cB, Q* e) {
      StateDD Y;
      for (int i = 0; i < 8; i++) { W& w = i < 4 ? Y.y[i] : Y.p[i - 4]; for (int j = 0; j < 8; j++) { dd v = todd(cB * F[1][i][j] + cA * F[0][i][j]); w.h[j] = v.h; w.l[j] = v.l; } }
      invariants(Y, &g[3 * a], B.O, e);
    };
    Q e[4], f[4];
    value(1, 1, f);
    for (int l = 0; l < 3; l++) {
      Q u = ((Q)ulo + uhi) / 2 + ((Q)uhi - ulo) / 2 * node(l, 3);
      value(u, 1 - u, e);
      P.q[0][3 * a + l] = e[0]; P.q[1][3 * a + l] = f[1];
    }
  }
  tochebyshev(P);
  const D S = 1 / (1 - 1 / I.rx), t = pow(I.rx, -nx) * S, leb = std::sqrt(24. * nx * nx);
  const D bd[2] = {4 * kW * pow(n[0][0] * n[0][1] * max(pA, pB), 2), 6 * kW * kW * pow(n[1][0] * n[1][1] * pA * pB, 2)};
  const D br[2] = {4 * kWr * pow(m[0][0] * m[0][1] * kD, 2), 6 * kWr * kWr * pow(m[1][0] * m[1][1] * kD * kD, 2)};
  D lim[4] = {0, 0, 1e300, 1e300};
  for (int k = 0; k < 2; k++) {
    const D s = abssum(P.q[k]);
    D ip = 32 * bd[k] * S * t * (1 + 1e-9), rn = leb * (br[k] * rel[k] * (2 + rel[k]) + 1e-26 * pow(br[0] * 4, k + 1));
    lim[k] = ((k ? 6 * std::exp(-2 * (lA0 + lB0) * T0) : 4 * std::exp(-2 * lm * T0)) + ip + rn + eps[k] + 1e-12 * s) * (1 + 1e-9);
    o.err[k] = (ip + rn + eps[k]) / s; o.size[k] = s;
  }
  o.ok = leaves(P, lim, 2, o.leaves, o.worst);
  return o;
}

// ---------------------------------------------------------------- 11. main program
int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: check_exceptional CERTIFICATE [first line] [last line]\n"); return 2; }
  FILE* f = fopen(argv[1], "r");
  if (!f) return 2;
  vector<Item> it;
  char s[400];
  while (fgets(s, sizeof s, f)) {
    if (s[0] == '#') continue;
    Item I;
    if (sscanf(s, "%d %d %d %d %d %lf %lf %d %d %d %d", &I.band, &I.i, &I.j, &I.ni, &I.nj, &I.rx, &I.rz, &I.nx, &I.nz, &I.order, &I.kmax) != 11) { fprintf(stderr, "bad line: %s", s); return 2; }
    if (I.band < 0 || I.band > TAILBAND || I.order > 46 || I.order < 1 || I.kmax < 1 || I.kmax > 4 || I.nx < 2 || !(I.rx > 1)) { fprintf(stderr, "bad line: %s", s); return 2; }
    if (I.band < TAILBAND && (I.nz < 2 || !(I.rz > 1))) { fprintf(stderr, "bad line: %s", s); return 2; }
    it.push_back(I);
  }
  fclose(f);
  size_t lo = argc > 2 ? atol(argv[2]) : 0, hi = argc > 3 ? min((size_t)atol(argv[3]), it.size()) : it.size();
  int bad = 0;
  D cpu = 0;
  auto now = [] { return chrono::duration<D>(chrono::steady_clock::now().time_since_epoch()).count(); };
  D t0 = now();
  printf("# line band i j ni nj result leaves worst err1 err2 err3 err4 size1 size2 size3 size4 seconds\n");
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : bad, cpu) num_threads((int)min<size_t>(omp_get_max_threads(), hi - lo))
  for (size_t c = lo; c < hi; c++) {
    const size_t a = hi - 1 - (c - lo);          // the slow bands first
    D t = now();
    Result r;
    const char* why = "";
    char msg[100] = "";
    try { r = it[a].band == TAILBAND ? testtail(it[a]) : testbox(it[a]); } catch (Fail& e) { snprintf(msg, sizeof msg, " %s", e.what()); why = msg; }
    t = now() - t; cpu += t; bad += !r.ok;
#pragma omp critical
    { printf("%zu %d %d %d %d %d %s %d %.6g %.1e %.1e %.1e %.1e %.9e %.9e %.9e %.9e %.1f%s\n", a, it[a].band, it[a].i, it[a].j, it[a].ni, it[a].nj, r.ok ? "ok" : "FAIL", r.leaves, r.worst, r.err[0], r.err[1], r.err[2], r.err[3], r.size[0], r.size[1], r.size[2], r.size[3], t, r.second ? " second" : why); fflush(stdout); }
  }
  printf("SUMMARY lines %zu to %zu of %zu: %zu boxes tested, %d failed, cpu %.0f s, wall %.0f s, %d threads\n", lo, hi, it.size(), hi - lo, bad, cpu, now() - t0, omp_get_max_threads());
  return bad ? 1 : 0;
}

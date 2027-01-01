// Tests of the error bounds inside check_exceptional.cpp against quadruple precision. This is not part of the proof.
//   g++ -std=gnu++17 -O3 -march=native -ffp-contract=off -fopenmp -o test_checker test_checker.cpp -lquadmath
//   ./test_checker exceptional_boxes.txt
#define main checker_main
#include "check_exceptional.cpp"
#undef main
#include <random>
typedef complex<D> C;
int main(int argc, char** argv) {
  mt19937_64 rng(5);
  auto U = [&](D a, D b) { return uniform_real_distribution<D>(a, b)(rng); };
  FILE* f = fopen(argv[1], "r");
  char s[400];
  vector<Item> it;
  while (fgets(s, sizeof s, f)) { Item I; if (s[0] != '#' && sscanf(s, "%d %d %d %d %d %lf %lf %d %d %d %d", &I.band, &I.i, &I.j, &I.ni, &I.nj, &I.rx, &I.rz, &I.nx, &I.nz, &I.order, &I.kmax) == 11) it.push_back(I); }
  fclose(f);
  const int NB = 60;
  D wStep = 0, wCentre = 0, wMet = 0, wN = 0, wE = 0, wS = 0, wNS = 0, wDev = 0, wPert = 0, wKap = 0;
  int nN = 0;
  int bad = 0;
  long nsteps = 0;
#pragma omp parallel for schedule(dynamic) reduction(max : wStep, wCentre, wMet, wN, wE, wS, wNS, wDev, wPert, wKap) reduction(+ : bad, nsteps, nN)
  for (int q = 0; q < NB; q++) {
    Item I; vector<D> ran;
#pragma omp critical
    { I = it[rng() % it.size()]; for (int i = 0; i < 400; i++) ran.push_back(U(0, 1)); }
    size_t rp = 0;
    auto V = [&](D a, D b) { return a + (b - a) * ran[rp++ % ran.size()]; };
    bool tail = I.band == TAILBAND;
    Box B = makebox(I);
    D lb = tail ? 0 : -(EDGE[I.band] + EDGE[I.band + 1]) / 2, h = tail ? 0 : (EDGE[I.band + 1] - EDGE[I.band]) / 2, re = tail ? 0 : h * (I.rz + 1 / I.rz) / 2;
    D gs = tail ? 1e-10 : std::sqrt(std::exp(lb)) * std::exp(re / 2), as = tail ? 1e-5 : gs, b = tail ? 0 : std::exp(lb);
    // (a) deviation of R and of the metric at random complex points of the polyellipse
    D dR, kW, dRr, kWr;
    B.deviation(I.rx, 48, dR, kW); B.deviation(1, 48, dRr, kWr);
    for (int a = 0; a < 40; a++) {
      auto z = [&]() { D th = V(0, 2 * PI), r = a % 2 ? I.rx : pow(I.rx, V(0, 1)); return (polar(r, th) + polar(1 / r, -th)) * .5; };
      auto k = kite<Ball>(Ball(B.xc + B.wx * z(), 0.), Ball(B.tc + B.wt * z(), 0.), Ball(SQ3, 2e-16));
      Z M[4][4] = {};
      for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) if ((i < 2) == (j < 2)) { int p = i < 2 ? 0 : 1; for (int c = 0; c < 2; c++) for (int e = 0; e < 2; e++) M[i][j] += B.iO[i][2 * p + c] * (k.M[p][c][e].c - B.R0[4 * p + 2 * c + e]) * B.O[2 * p + e][j] / (B.s[i] * B.s[j]); }
      D v = opnorm<4>(M) / dR; wDev = max(wDev, v); bad += v > 1;
      // the metric: |s^-1 X s| against eps, X = O^-1 (inverse metric at z) O^-T - 1
      Z X[4][4] = {};
      for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) if ((i < 2) == (j < 2)) { int p = i < 2 ? 0 : 1; for (int c = 0; c < 2; c++) for (int e = 0; e < 2; e++) X[i][j] += B.iO[i][2 * p + c] * k.g[c + e].c * B.iO[j][2 * p + e] * (B.s[j] / B.s[i]); if (i == j) X[i][j] -= 1.; }
      v = opnorm<4>(X) / ((kW - 1) / (kW + 1)); wMet = max(wMet, v); bad += v > 1;
    }
    // (b) one double-double step against a quadruple step of order 70, at a random real point of the box
    Q x = (Q)B.xc + (Q)B.wx * V(-1, 1), t = (Q)B.tc + (Q)B.wt * V(-1, 1);
    auto k = kite<Q>(x, t, sqrtq((Q)3));
    vector<dd> R0; vector<Q> g; dd J[8], R[8];
    nodedata(B, 2, R0, g, J);
    Q iO[2][2][2], RQ[8], JQ[8];
    for (int p = 0; p < 2; p++) { Q a = B.O[2 * p][2 * p], b = B.O[2 * p][2 * p + 1], c = B.O[2 * p + 1][2 * p], d = B.O[2 * p + 1][2 * p + 1], e = a * d - b * c; iO[p][0][0] = d / e; iO[p][1][1] = a / e; iO[p][0][1] = -b / e; iO[p][1][0] = -c / e; }
    for (int p = 0; p < 2; p++) for (int u = 0; u < 2; u++) for (int w = 0; w < 2; w++) { Q v = 0; for (int m = 0; m < 2; m++) for (int n = 0; n < 2; n++) v += iO[p][u][m] * k.M[p][m][n] * B.O[2 * p + n][2 * p + w]; RQ[4 * p + 2 * u + w] = v; R[4 * p + 2 * u + w] = todd(v); }
    for (int i = 0; i < 8; i++) JQ[i] = toq(J[i]);
    D sg = 1.6, a0 = 1e300, c0 = 0;
    for (int i = 0; i < 4; i++) { D u = B.s[i]; a0 = min(a0, min(u, sg / u)); c0 = max(c0, max(u, sg / u)); }
    Z Ma[4][4] = {}, Ja[4][4] = {};
    for (int p = 0; p < 2; p++) for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) Ma[2 * p + i][2 * p + j] = fabs(B.RO[4 * p + 2 * i + j]), Ja[2 * p + i][2 - 2 * p + j] = fabs(B.J[4 * p + 2 * i + j]);
    D cT = c0 / a0, nRT = opnorm<4>(Ma) + cT * dRr * B.nA, nJT = opnorm<4>(Ja);
    Path G(B, b, gs, as, tail);
    D bn = tail ? 0 : std::exp(lb + h * cos(PI * ((int)V(0, I.nz) + .5) / I.nz));
    vector<Cell<Q>> CQ; vector<Cell<D>> CD; int sp;
    // the same beta in both precisions
    cells<Q>((Q)bn, gs, as, 70, CQ, sp, 1, !tail, tail); cells<D>(bn, gs, as, KE, CD, sp, 1, !tail, tail);
    auto K = convert(CQ);
    auto refstep = [&](const Cell<Q>& c, const Q* R, const Q* J, Q (*X)[8], int n) {   // plain series in quadruple precision
      vector<array<array<Q, 8>, 8>> S(n + 1), W(n + 1);
      auto JM = [&](Q (*m)[8], Q (*o)[8]) { for (int j = 0; j < 8; j++) { o[0][j] = -(J[0] * m[2][j] + J[1] * m[3][j]); o[1][j] = -(J[2] * m[2][j] + J[3] * m[3][j]); o[2][j] = J[4] * m[0][j] + J[5] * m[1][j]; o[3][j] = J[6] * m[0][j] + J[7] * m[1][j]; } };
      for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) S[0][i][j] = i == j;
      for (int k = 0; k < n; k++) {
        Q ky[4][8] = {}, jy[4][8], az[4][8] = {}, kz[4][8] = {}, jz[4][8], gy[4][8] = {};
        for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) for (int m = 0; m <= k; m++) ky[i][j] += c.ka[m] * S[k - m][i][j], gy[i][j] += c.ga[m] * S[k - m][i][j];
        JM(ky, jy);
        for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) W[k][i][j] = S[k][4 + i][j] - jy[i][j];
        for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) for (int m = 0; m <= k; m++) az[i][j] += c.al[m] * W[k - m][i][j], kz[i][j] += c.ak[m] * W[k - m][i][j];
        JM(kz, jz);
        for (int j = 0; j < 8; j++) for (int i = 0; i < 4; i++) {
          int p = i / 2;
          S[k + 1][i][j] = (az[i][j] + c.eta * S[k][i][j]) / (k + 1);
          S[k + 1][4 + i][j] = (R[4 * p + 2 * (i % 2)] * gy[2 * p][j] + R[4 * p + 2 * (i % 2) + 1] * gy[2 * p + 1][j] - jz[i][j] - c.eta * S[k][4 + i][j]) / (k + 1);
        }
      }
      for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) { Q v = S[n][i][j]; for (int k = n - 1; k >= 0; k--) v = v * c.h + S[k][i][j]; X[i][j] = v; }
    };
    auto normD = [&](Q (*E)[8]) { D v = 0; for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) { D si = i < 4 ? B.s[i] : 1 / B.s[i - 4], sj = j < 4 ? B.s[j] : 1 / B.s[j - 4], e = (D)E[i][j] * si / sj; v += e * e; } return std::sqrt(v); };
    StateDD XN, XS; identity(XN); identity(XS); const int o2 = min(I.order + 8, 47);
    Q NQ[8][8] = {}; for (int i = 0; i < 8; i++) NQ[i][i] = 1;
    for (size_t i = 0; i < K.size(); i++) {
      StateDD X; identity(X);
      int order = i % 3 == 0 ? 12 : i % 3 == 1 ? 22 : I.order;           // low orders make the truncation visible
      stepdd(K[i], R, J, X, order);
      Q Y[8][8];
      refstep(CQ[i], RQ, JQ, Y, 70);
      Q YR[8][8]; memcpy(YR, Y, sizeof Y);
      stepdd(K[i], R, J, XN, I.order); stepdd(K[i], R, J, XS, o2);
      { Q T[8][8] = {}; for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) for (int m = 0; m < 8; m++) T[a][c] += Y[a][m] * NQ[m][c]; memcpy(NQ, T, sizeof T); }
      for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) { W& w = a < 4 ? X.y[a] : X.p[a - 4]; Y[a][c] = (Q)w.h[c] + w.l[c] - Y[a][c]; }
      D fro = normD(Y), bnd = G.steperror(CD[i], order, bn, cT, sg, nRT, nJT);
      if (order == I.order) {   // the sharp count of the second attempt, order o2
        StateDD V; identity(V); stepdd(K[i], R, J, V, o2);
        Q E2[8][8];
        for (int a = 0; a < 8; a++) for (int d = 0; d < 8; d++) { W& w = a < 4 ? V.y[a] : V.p[a - 4]; E2[a][d] = (Q)w.h[d] + w.l[d] - YR[a][d]; }
        D er, et = G.steperror(CD[i], o2, bn, cT, sg, nRT, nJT, UDD, &er, true), f2 = normD(E2);
        wS = max(wS, f2 / (et + er)); bad += f2 > 2.83 * (et + er);
      }
      wStep = max(wStep, fro / bnd); bad += fro > 2.83 * bnd; nsteps++;   // Frobenius norm at most sqrt(8) times the operator norm
    }
    // (c) centre propagators (double, order 16) and the perturbation bound of one cell
    vector<Cell<Q>> CC; cells<Q>((Q)b, gs, as, 60, CC, sp, 2, false, tail);
    vector<D> dl;
    D out[4];
    if (tail) dl = G.taildeltas(dRr); else G.bound(h, 0, re, dRr, kWr, out, &dl);
    // (d) the whole propagator N and e_1,...,e_4 at this node against the bounds of Section 6.7
    if (!tail) {
      D nn[4][2], br[4], rt[4], rho; Q e1[4], e2[4];
      G.bound(h, 0, re, dRr, kWr, br, nullptr, nn);
      G.nodeerror(I.order, dl, nn, lb, h, I.nz, re, dRr, kWr, rt, rho);
      const D eta = std::log(bn / b);
      Q E[8][8]; StateDD XQ;
      for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) {
        W& w = a < 4 ? XN.y[a] : XN.p[a - 4]; W& v = a < 4 ? XQ.y[a] : XQ.p[a - 4];
        E[a][c] = (Q)w.h[c] + w.l[c] - NQ[a][c]; dd t = todd(NQ[a][c]); v.h[c] = t.h; v.l[c] = t.l;
      }
      D sz = (rho + rt[0]) * std::exp(br[0] / 2 - B.Lam[0] * eta), q = normD(E) / sz;
      wN = max(wN, q); bad += q > 2.83;
      {   // the same with the second attempt
        D r2[4], rho2; Q E2[8][8];
        G.nodeerror(o2, dl, nn, lb, h, I.nz, re, dRr, kWr, r2, rho2, true);
        for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) { W& w = a < 4 ? XS.y[a] : XS.p[a - 4]; E2[a][c] = (Q)w.h[c] + w.l[c] - NQ[a][c]; }
        D q2 = normD(E2) / ((rho2 + r2[0]) * std::exp(br[0] / 2 - B.Lam[0] * eta));
        wNS = max(wNS, q2); bad += q2 > 2.83;
      }
      Q gi[3] = {k.g[0], k.g[1], k.g[2]};
      invariants(XN, gi, B.O, e1); invariants(XQ, gi, B.O, e2);
      for (int m = 0; m < min(I.kmax, 4); m++) {
        D rel = rt[m], rj = 1, bin = 1;
        for (int j = 1; j <= m + 1; j++) { rj *= rho; bin = bin * (m + 2 - j) / j; rel += 1.01 * bin * rj * std::exp((j * br[0] + (m + 1 > j ? br[m - j] : 0) - br[m]) / 2 + fabs(j * B.Lam[0] + (m + 1 > j ? B.Lam[m - j] : 0) - B.Lam[m]) * h); }
        D lim = BINOM[m] * std::exp(br[m] - 2 * B.Lam[m] * eta) * (2 * rel + 1e-26 + 1e-28 * std::exp((m + 1) * br[0] - br[m] + 2 * fabs(B.Lam[m] - (m + 1) * B.Lam[0]) * h));
        D de = (D)fabsq(e1[m] - e2[m]); wE = max(wE, de / lim); bad += de > lim; nN++;
      }
    }
    vector<Cell<Q>> CP_; cells<Q>((Q)bn, gs, as, 60, CP_, sp, 2, false, tail);
    Q RC[8]; for (int i = 0; i < 8; i++) RC[i] = B.RO[i];
    for (size_t i = 0; i < CC.size(); i++) {
      Q Y[8][8], P[8][8];
      refstep(CC[i], RC, JQ, Y, 60); refstep(CP_[i], RQ, JQ, P, 60);
      State X; for (int a = 0; a < 4; a++) { X.y[a] = X.p[a] = bc(0); X.y[a][a] = 1; X.p[a][a + 4] = 1; }
      step(G.C[i], B.RO, B.J, X, NC);
      for (int a = 0; a < 8; a++) for (int c = 0; c < 8; c++) { P[a][c] -= Y[a][c]; Y[a][c] = (a < 4 ? X.y[a][c] : X.p[a - 4][c]) - Y[a][c]; }
      wCentre = max(wCentre, normD(Y)); wPert = max(wPert, normD(P) / dl[i]); bad += normD(Y) > CENTRE; bad += normD(P) > 2.83 * dl[i];
    }
  }
  // (e) the change to Chebyshev coefficients and the bisection, against the three term recurrence
  D wV = 0, wH = 0, wT = 0, wB = 0, cH = 0;
  auto cheb = [](Q x, int n) { vector<Q> T(n); T[0] = 1; if (n > 1) T[1] = x; for (int i = 2; i < n; i++) T[i] = 2 * x * T[i - 1] - T[i - 2]; return T; };
#pragma omp parallel for schedule(dynamic) reduction(max : wV, wH, cH)
  for (int n = 82; n >= 2; n--) {   // all matrices in use
    auto A = chebmatrix(n);
    vector<vector<Q>> T;
    for (int j = 0; j < n; j++) T.push_back(cheb(node(j, n), n));
    for (int i = 0; i < n; i++) for (int k = 0; k < n; k++) { Q v = i == k ? -1 : 0; for (int j = 0; j < n; j++) v += A[i * n + j] * T[j][k]; wV = max(wV, (D)fabsq(v)); }
    for (int s = 0; s < 2; s++) {
      auto H = halfmatrix(n, s);
      for (int m = 0; m < 5; m++) {
        Q y = m < 2 ? (Q)(2 * m - 1) : (Q)(m - 3) * .7Q;
        auto a = cheb(y, n), c = cheb((y + (s ? 1 : -1)) / 2, n);
        for (int j = 0; j < n; j++) { Q v = -c[j]; D w = 0; for (int i = 0; i < n; i++) v += H[i * n + j] * a[i], w += fabs((D)H[i * n + j]); wH = max(wH, (D)fabsq(v)); cH = max(cH, w / std::sqrt(2. * n)); }
      }
    }
  }
  for (int q = 0; q < 6; q++) {     // whole polynomials: values at the nodes, coefficients, 40 bisections
    Poly P; P.n[0] = P.n[1] = 12 + 7 * q; P.n[2] = 20 + 5 * q;
    const int nx = P.n[0], nz = P.n[2]; const size_t M = (size_t)nx * nx * nz;
    vector<Q> c(M), v(M, 0);
    D S = 0;
    for (size_t m = 0; m < M; m++) { int i = m / nz / nx, j = m / nz % nx, l = m % nz; c[m] = (Q)U(-1, 1) * std::exp(-.3 * (i + j + l)); S += fabs((D)c[m]); }
    vector<vector<Q>> Tx, Tz;
    for (int i = 0; i < nx; i++) Tx.push_back(cheb(node(i, nx), nx));
    for (int i = 0; i < nz; i++) Tz.push_back(cheb(node(i, nz), nz));
    vector<Q> E1(nx * nx), E2(nz * nz);
    for (int i = 0; i < nx; i++) for (int j = 0; j < nx; j++) E1[i * nx + j] = Tx[i][j];
    for (int i = 0; i < nz; i++) for (int j = 0; j < nz; j++) E2[i * nz + j] = Tz[i][j];
    v = c; apply(v, P.n, 0, E1); apply(v, P.n, 1, E1); apply(v, P.n, 2, E2);
    for (int k = 0; k < 4; k++) P.q[k] = v;
    tochebyshev(P);
    Q d = 0; for (size_t m = 0; m < M; m++) d += fabsq(P.q[3][m] - c[m]);
    wT = max(wT, (D)d / S);
    Q lo[3] = {0, 0, 0}, sc[3] = {1, 1, 1};     // the leaf is lo + sc [-1,1]
    vector<Q> w = P.q[0];
    for (int b = 0; b < 40; b++) {
      int ax = rng() % 3, s = rng() % 2;
      apply(w, P.n, ax, halfmatrix(P.n[ax], s)); sc[ax] /= 2; lo[ax] += s ? sc[ax] : -sc[ax];
      Q y[3]; vector<Q> a[3], e[3];
      for (int m = 0; m < 3; m++) { y[m] = U(-1, 1); a[m] = cheb(y[m], P.n[m]); e[m] = cheb(lo[m] + sc[m] * y[m], P.n[m]); }
      Q f = 0; for (size_t m = 0; m < M; m++) { int i = m / nz / nx, j = m / nz % nx, l = m % nz; f += w[m] * a[0][i] * a[1][j] * a[2][l] - c[m] * e[0][i] * e[1][j] * e[2][l]; }
      wB = max(wB, (D)fabsq(f) / S);
    }
  }
  bad += (wV > 1e-28) + (wH > 1e-26) + (wT > 1e-24) + (wB > 1e-20) + (cH > 1);
  printf("boxes %d, node steps %ld\n", NB, nsteps);
  printf("deviation of R in the polyellipse: largest value/bound %.4f\n", wDev);
  printf("deviation of the metric with the weights s (Lemma 12): largest value/bound %.4f\n", wMet);
  printf("double-double step error (Frobenius norm)/bound: largest %.3g\n", wStep);
  printf("centre propagators: largest error %.2e (allowance 1e-9)\n", wCentre);
  printf("perturbation of one cell (Frobenius norm)/bound: largest %.4f\n", wPert);
  printf("whole propagator N at a node (Frobenius norm)/bound: largest %.3g, e_k (%d values)/bound: largest %.3g\n", wN, nN, wE);
  printf("second attempt, sharp count: one step (Frobenius norm)/bound: largest %.3g, whole propagator N/bound: largest %.3g\n", wS, wNS);
  printf("Chebyshev matrices, sizes 2 to 82: largest error of a product %.1e, of a bisected T_j %.1e, column sum/sqrt(2n) %.3f\n", wV, wH, cH);
  printf("whole polynomials: error of the coefficients/sum %.1e (allowance 1e-12), of a value after up to 40 bisections/sum %.1e (allowance 4e-13 per bisection)\n", wT, wB);
  printf("violations: %d\n", bad);
  return bad ? 1 : 0;
}

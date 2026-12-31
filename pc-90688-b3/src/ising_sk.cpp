// 3D Ising model at beta < beta_c: S(k) = E[ |sum_{x in C} e^{ik.x}|^2/|C| ] over Wolff clusters C, with unwrapped coordinates,
// so that k can be any real vector. Momenta: radii r(1-h), r, r(1+h), h = 0.08, r = 0.5 and 0.3, six directions.
// Usage: ising_sk L beta seconds seed. Output: one line with L, beta, seed, number of clusters, wrapped clusters, 36 values S(k).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <ctime>
typedef std::complex<double> cd;
int main(int c, char** v) {
  int L = atoi(v[1]); double beta = atof(v[2]), sec = atof(v[3]); std::mt19937_64 g(atoi(v[4]));
  int N = L*L*L; std::vector<signed char> s(N, 1); std::vector<int> st(N); std::vector<short> X(3*N); std::vector<char> in(N, 0);
  double D[6][3] = {{1,0,0},{1,1,0},{1,1,1},{2,1,0},{2,2,1},{3,1,0}}, R[6]; int nk = 36, i = 0;
  for (double r : {.5, .3}) for (double h : {-.08, 0., .08}) R[i++] = r*(1+h);
  const int M = 4*L; std::vector<cd> T(nk*3*(2*M+1));
  for (int a = 0; a < nk; a++) { double* d = D[a%6]; double n = sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);
    for (int j = 0; j < 3; j++) for (int x = -M; x <= M; x++) T[(j*(2*M+1)+x+M)*nk+a] = std::polar(1., R[a/6]*d[j]/n*x); }
  std::vector<double> S(nk, 0); std::vector<cd> A(nk); double p = 1-exp(-2*beta); unsigned long long pc = (unsigned long long)(p*18446744073709551615.0);
  long nc = 0, wr = 0; double flipped = 0; bool warm = true; time_t t0 = time(0);
  while (true) {
    if (warm && flipped > 400.*N) { warm = false; t0 = time(0); }
    if (!warm && nc%1024 == 0 && time(0)-t0 >= sec) break;
    int n = 1, h = 0, x0 = g()%N; st[0] = x0; in[x0] = 1; X[0] = X[1] = X[2] = 0; int s0 = s[x0]; bool w = false;
    while (h < n) { int q = st[h], z[3] = {q%L, q/L%L, q/(L*L)}; short* u = &X[3*h]; h++;
      for (int j = 0; j < 3; j++) for (int e = -1; e <= 1; e += 2) { int y[3] = {z[0], z[1], z[2]}; y[j] = (y[j]+e+L)%L; int t = y[0]+L*(y[1]+L*y[2]);
        if (s[t] == s0 && !in[t] && g() < pc) { in[t] = 1; st[n] = t; for (int l = 0; l < 3; l++) X[3*n+l] = u[l]+(l == j ? e : 0); n++; } } }
    if (!warm) { std::fill(A.begin(), A.end(), cd(0));
      for (int m = 0; m < n; m++) { short* u = &X[3*m]; for (int j = 0; j < 3; j++) if (abs(u[j]) > L/2-1) w = true;
        if (abs(u[0]) > M || abs(u[1]) > M || abs(u[2]) > M) continue;
        cd *a = &T[(u[0]+M)*nk], *b = &T[(2*M+1+u[1]+M)*nk], *d = &T[(2*(2*M+1)+u[2]+M)*nk]; for (int l = 0; l < nk; l++) A[l] += a[l]*b[l]*d[l]; }
      for (int l = 0; l < nk; l++) S[l] += std::norm(A[l])/n; nc++; wr += w; }
    else flipped += n;
    for (int m = 0; m < n; m++) { s[st[m]] = -s0; in[st[m]] = 0; } }
  printf("%d %.6f %s %ld %ld", L, beta, v[4], nc, wr); for (double q : S) printf(" %.12g", q/nc); printf("\n"); }

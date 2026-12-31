// Independent test data. Direct enumeration of vertical bridges with at most N steps, by span, horizontal and vertical steps.
// usage: bridge_enum N PART PARTS. Prints span h v count for one part of the walks (split at step 8). Sum the parts.
#include <cstdio>
#include <cstdlib>
int N, P, Q; static bool o[80][80]; static unsigned long long c[32][32][32]; long tick = 0;
void go(int x, int y, int h, int v, int top) {
  if (h + v == 8 && (tick++ % Q) != P) return;
  if (y == top && (h + v >= 8 || P == 0)) c[y][h][v]++;        // walks shorter than 8 steps are counted in part 0
  if (h + v == N) return;
  o[x][y] = true;
  if (!o[x+1][y]) go(x+1, y, h+1, v, top);
  if (!o[x-1][y]) go(x-1, y, h+1, v, top);
  if (!o[x][y+1]) go(x, y+1, h, v+1, y+1 > top ? y+1 : top);
  if (y > 1 && !o[x][y-1]) go(x, y-1, h, v+1, top);
  o[x][y] = false; }
int main(int, char** a) { N = atoi(a[1]); P = atoi(a[2]); Q = atoi(a[3]); o[40][0] = true; go(40, 1, 0, 1, 1);
  for (int s = 1; s <= N; s++) for (int h = 0; h <= N; h++) for (int v = 0; v <= N; v++) if (c[s][h][v]) printf("%d %d %d %llu\n", s, h, v, c[s][h][v]); }

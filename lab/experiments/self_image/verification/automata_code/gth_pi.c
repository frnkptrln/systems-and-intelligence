/* gth_pi.c -- eigene GTH-Loesung (Grassmann-Taksar-Heyman) der stationaeren Verteilung der verrauschten ECA-Kette
 * X_{t+1} = F(X_t) xor eta auf dem Ring (Pruefer, unabhaengig vom Berichtscode geschrieben).
 * Kette der Bilder A_t = F(X_t): Q(a,b) = sum_{x: F(x)=b} N(a,x); mu Q = mu (GTH); pi = mu N.
 * usage: gth_pi rule n eps out.bin   (pi als 2^n double, Bit i = Zelle i)
 * stdout: rule n eps image residual_L1 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int n, N;
static void noise(double *v, double eps) {
    for (int i = 0; i < n; i++) { int b = 1 << i;
        for (int y = 0; y < N; y++) if (!(y & b)) { double p = v[y], q = v[y|b];
            v[y] = (1-eps)*p + eps*q; v[y|b] = eps*p + (1-eps)*q; } }
}
int main(int argc, char **argv) {
    int rule = atoi(argv[1]); n = atoi(argv[2]); double eps = atof(argv[3]); N = 1 << n;
    int *F = malloc(sizeof(int)*N), *idx = malloc(sizeof(int)*N), *img = malloc(sizeof(int)*N);
    for (int x = 0; x < N; x++) { int y = 0;
        for (int i = 0; i < n; i++) { int l = (x >> ((i+n-1)%n)) & 1, c = (x >> i) & 1, r = (x >> ((i+1)%n)) & 1;
            y |= ((rule >> (4*l+2*c+r)) & 1) << i; }
        F[x] = y; }
    for (int x = 0; x < N; x++) idx[x] = -1;
    for (int x = 0; x < N; x++) idx[F[x]] = 0;
    int M = 0; for (int y = 0; y < N; y++) if (idx[y] == 0) { idx[y] = M; img[M++] = y; }
    double pw[64]; for (int d = 0; d <= n; d++) pw[d] = pow(eps, d) * pow(1-eps, n-d);
    double *Q = calloc((size_t)M*M, sizeof(double));
    for (int a = 0; a < M; a++) for (int x = 0; x < N; x++) Q[(size_t)a*M + idx[F[x]]] += pw[__builtin_popcount(img[a] ^ x)];
    for (int k = M-1; k > 0; k--) {
        double *qk = Q + (size_t)k*M, s = 0;
        for (int j = 0; j < k; j++) s += qk[j];
        for (int i = 0; i < k; i++) { double *qi = Q + (size_t)i*M; double a = qi[k] / s; qi[k] = a;
            if (a != 0.0) for (int j = 0; j < k; j++) qi[j] += a * qk[j]; }
    }
    double *mu = calloc(M, sizeof(double)); mu[0] = 1;
    for (int k = 1; k < M; k++) { double s = 0; for (int i = 0; i < k; i++) s += mu[i] * Q[(size_t)i*M + k]; mu[k] = s; }
    double tot = 0; for (int k = 0; k < M; k++) tot += mu[k];
    double *pi = calloc(N, sizeof(double)); for (int k = 0; k < M; k++) pi[img[k]] = mu[k] / tot;
    noise(pi, eps);
    double *t = calloc(N, sizeof(double)); for (int x = 0; x < N; x++) t[F[x]] += pi[x]; noise(t, eps);
    double res = 0; for (int y = 0; y < N; y++) res += fabs(t[y] - pi[y]);
    FILE *f = fopen(argv[4], "wb"); fwrite(pi, sizeof(double), N, f); fclose(f);
    printf("%d %d %g %d %.3e\n", rule, n, eps, M, res);
    return 0;
}

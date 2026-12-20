/* markov.c (unveraendert uebernommen aus lab/experiments/boundary_criterion/automata/code/markov.c) -- stationaere Verteilung der verrauschten ECA-Kette auf dem Ring (exakt, GTH).
 *
 * Kette: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) unabhaengig (Kippen nach jedem Schritt).
 * Uebergangsmatrix P = D N mit D deterministisch (x -> F(x)) und N = Kronecker-Produkt von n Kopien
 * [[1-eps, eps],[eps, 1-eps]]. N wird nie dicht ausmultipliziert: Wir reduzieren auf die Kette des
 * Bildes A_t = F(X_t):  A_{t+1} = F(A_t XOR eta),  Q(a,b) = sum_{x: F(x)=b} N(a,x)  (a,b im Bild von F).
 * mu = stationaer fuer Q (GTH-Algorithmus, Grassmann-Taksar-Heyman, numerisch stabil ohne Subtraktionen),
 * pi = mu N per schneller Kronecker-Anwendung O(n 2^n).
 * Ist F bijektiv, ist P doppelt stochastisch und pi gleichverteilt.
 *
 * usage: markov rule n eps outfile        (schreibt pi als 2^n double, Bit i des Index = Zelle i)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static int Fmap(int rule, int n, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i - 1 + n) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}
static void noise_apply(double *v, int n, double eps) {
    int N = 1 << n;
    for (int i = 0; i < n; i++) {
        int b = 1 << i;
        for (int y = 0; y < N; y++) if (!(y & b)) {
            double v0 = v[y], v1 = v[y | b];
            v[y] = (1 - eps) * v0 + eps * v1;
            v[y | b] = eps * v0 + (1 - eps) * v1;
        }
    }
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: markov rule n eps outfile\n"); return 1; }
    int rule = atoi(argv[1]), n = atoi(argv[2]);
    double eps = atof(argv[3]);
    int N = 1 << n;
    int *F = malloc(sizeof(int) * N), *idx = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = Fmap(rule, n, x);
    for (int x = 0; x < N; x++) idx[x] = -1;
    int M = 0;
    int *img = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) if (idx[F[x]] < 0) { idx[F[x]] = 0; }
    for (int y = 0; y < N; y++) if (idx[y] == 0) { idx[y] = M; img[M++] = y; } else idx[y] = -1;
    double *pi = calloc(N, sizeof(double));
    double pw[64];
    for (int d = 0; d <= n; d++) pw[d] = pow(eps, d) * pow(1 - eps, n - d);
    if (M == N) {
        for (int y = 0; y < N; y++) pi[y] = 1.0 / N;
    } else {
        double *Q = calloc((size_t)M * M, sizeof(double));
        for (int ai = 0; ai < M; ai++) {
            int a = img[ai];
            double *row = Q + (size_t)ai * M;
            for (int x = 0; x < N; x++) row[idx[F[x]]] += pw[__builtin_popcount(a ^ x)];
        }
        /* GTH */
        for (int k = M - 1; k > 0; k--) {
            double *qk = Q + (size_t)k * M;
            double s = 0; for (int j = 0; j < k; j++) s += qk[j];
            for (int i = 0; i < k; i++) {
                double *qi = Q + (size_t)i * M;
                double a = qi[k] / s;
                qi[k] = a;
                if (a != 0.0) for (int j = 0; j < k; j++) qi[j] += a * qk[j];
            }
        }
        double *mu = calloc(M, sizeof(double));
        mu[0] = 1.0;
        for (int k = 1; k < M; k++) { double s = 0; for (int i = 0; i < k; i++) s += mu[i] * Q[(size_t)i * M + k]; mu[k] = s; }
        double tot = 0; for (int k = 0; k < M; k++) tot += mu[k];
        for (int k = 0; k < M; k++) pi[img[k]] = mu[k] / tot;
        noise_apply(pi, n, eps);
        free(Q); free(mu);
    }
    /* Residuum: pi P - pi */
    double *p2 = calloc(N, sizeof(double));
    for (int x = 0; x < N; x++) p2[F[x]] += pi[x];
    noise_apply(p2, n, eps);
    double res = 0, tot = 0; for (int y = 0; y < N; y++) { res += fabs(p2[y] - pi[y]); tot += pi[y]; }
    FILE *f = fopen(argv[4], "wb"); fwrite(pi, sizeof(double), N, f); fclose(f);
    printf("rule=%d n=%d eps=%g image=%d residual_L1=%.3e total=%.15f\n", rule, n, eps, M, res, tot);
    return 0;
}

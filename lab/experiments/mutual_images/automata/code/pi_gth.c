/* pi_gth.c -- stationary distribution pi of the noisy ECA chain on the ring.
 *
 * Chain: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) independently (each cell flips after the step).
 * State x in [0, 2^n), bit i = cell i; rule after Wolfram, index 4*l + 2*c + r, l = cell i-1 (left neighbour).
 *
 * Method (the same reduction as in the two earlier studies, written anew for this study):
 *   P = D N with D deterministic (x -> F(x)) and N the n-fold Kronecker product of [[1-eps, eps],[eps, 1-eps]].
 *   N is never formed. The chain of the images A_t = F(X_t) lives on Im(F):
 *        Q(a, b) = sum_{x : F(x) = b} N(a, x),   N(a, x) = eps^|a^x| (1-eps)^(n-|a^x|).
 *   mu = stationary distribution of Q by the Grassmann-Taksar-Heyman elimination (no subtractions),
 *   pi = mu N by the fast Kronecker application, O(n 2^n).
 *   If F is bijective the chain is doubly stochastic and pi is uniform (no elimination).
 *
 * usage: pi_gth rule n eps outfile
 *   writes pi as 2^n doubles (index = state) and prints
 *   "rule n eps image residual_L1 total H_pi min_pi"
 * gcc -O3 -march=native -o pi_gth pi_gth.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int n, N;

static int step_det(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i + n - 1) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

/* v <- v N (N symmetric): one two-point mixing per cell */
static void apply_noise(double *v, double eps) {
    const double a = 1.0 - eps, b = eps;
    for (int i = 0; i < n; i++) {
        int bit = 1 << i;
        for (int y = 0; y < N; y++) {
            if (y & bit) continue;
            double p = v[y], q = v[y | bit];
            v[y] = a * p + b * q;
            v[y | bit] = b * p + a * q;
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: pi_gth rule n eps outfile\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]);
    double eps = atof(argv[3]);
    N = 1 << n;
    int *F = malloc(sizeof(int) * N), *pos = malloc(sizeof(int) * N), *img = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) { F[x] = step_det(rule, x); pos[x] = -1; }
    for (int x = 0; x < N; x++) pos[F[x]] = 0;
    int M = 0;
    for (int y = 0; y < N; y++) if (pos[y] == 0) { pos[y] = M; img[M++] = y; }
    double *pi = calloc(N, sizeof(double));
    if (M == N) {
        for (int y = 0; y < N; y++) pi[y] = 1.0 / N;
    } else {
        double pw[40];
        for (int d = 0; d <= n; d++) pw[d] = pow(eps, d) * pow(1.0 - eps, n - d);
        double *Q = calloc((size_t)M * M, sizeof(double));
        if (!Q) { fprintf(stderr, "no memory\n"); return 2; }
        for (int ai = 0; ai < M; ai++) {
            int a = img[ai];
            double *row = Q + (size_t)ai * M;
            for (int x = 0; x < N; x++) row[pos[F[x]]] += pw[__builtin_popcount(a ^ x)];
        }
        /* GTH: eliminate states M-1, ..., 1 */
        for (int k = M - 1; k >= 1; k--) {
            double *qk = Q + (size_t)k * M;
            double s = 0.0;
            for (int j = 0; j < k; j++) s += qk[j];
            for (int i = 0; i < k; i++) {
                double *qi = Q + (size_t)i * M;
                double a = qi[k] / s;
                qi[k] = a;
                for (int j = 0; j < k; j++) qi[j] += a * qk[j];
            }
        }
        double *mu = calloc(M, sizeof(double));
        mu[0] = 1.0;
        for (int k = 1; k < M; k++) {
            double s = 0.0;
            for (int i = 0; i < k; i++) s += mu[i] * Q[(size_t)i * M + k];
            mu[k] = s;
        }
        double tot = 0.0;
        for (int k = 0; k < M; k++) tot += mu[k];
        for (int k = 0; k < M; k++) pi[img[k]] = mu[k] / tot;
        apply_noise(pi, eps);
        free(Q); free(mu);
    }
    /* residual ||pi P - pi||_1, total, entropy, minimum */
    double *t = calloc(N, sizeof(double));
    for (int x = 0; x < N; x++) t[F[x]] += pi[x];
    apply_noise(t, eps);
    double res = 0.0, tot = 0.0, H = 0.0, mn = 1.0;
    for (int y = 0; y < N; y++) {
        res += fabs(t[y] - pi[y]);
        tot += pi[y];
        if (pi[y] > 0) H -= pi[y] * log2(pi[y]);
        if (pi[y] < mn) mn = pi[y];
    }
    FILE *f = fopen(argv[4], "wb");
    if (!f) { fprintf(stderr, "cannot write %s\n", argv[4]); return 3; }
    fwrite(pi, sizeof(double), N, f);
    fclose(f);
    printf("%d %d %.10g %d %.6e %.15f %.15g %.6e\n", rule, n, eps, M, res, tot, H, mn);
    return 0;
}

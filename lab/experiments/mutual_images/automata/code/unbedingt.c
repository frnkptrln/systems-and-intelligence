/* unbedingt.c -- the unconditional image: what the later state of a block holds of the earlier state of the other
 * block when its own earlier state is NOT read together with it.
 *
 * Same chain, same blocks and same recursion as wechsel.c (O = cells 0..m-1, S(g) = cells m+g..2m+g-1,
 * g_k(x, c) = P(O_{t+k} = c | X_t = x), g_k(x, .) = (N g_{k-1})(F(x), .)).  For the weights w of a reference:
 *      U_k  = I(O_{t+k}; S_t)            unconditional image.  Definition 1 of the theory ("image with offset") measures
 *                                        the loss H(S_t | O_{t+k}) = H(S_t) - U_k; lossless means loss 0.
 *      F_k  = I(O_{t+k}; S_t | O_t)      the conditional image of wechsel.c, recomputed here for comparison
 *      HS   = H(S_t)                     entropy of the source block under the reference
 * References: u (uniform), pi (stationary process: the loss of Definition 1 "under pi"), pm3 (pi_O x pi_S x pi_R).
 * Under a product reference U_k <= F_k, because S_t and O_t are independent.
 *
 * usage: unbedingt rule n eps pifile K mlist      (pifile "-": uniform reference only)
 * stdout: lines "U,rule,n,eps,m,g,ref,k,U,F,HS"
 * gcc -O3 -march=native -o unbedingt unbedingt.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXM 16
static int n, N, m, M;
static double eps;
static const double LN2 = 0.69314718055994530942;

static int step_det(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i + n - 1) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

static void noise_rows(double *g, int cols) {
    const double a = 1.0 - eps, b = eps;
    for (int i = 0; i < n; i++) {
        int bit = 1 << i;
        for (int y = 0; y < N; y++) {
            if (y & bit) continue;
            double *p = g + (size_t)y * cols, *q = g + (size_t)(y | bit) * cols;
            for (int c = 0; c < cols; c++) {
                double u = p[c], v = q[c];
                p[c] = a * u + b * v;
                q[c] = b * u + a * v;
            }
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: unbedingt rule n eps pifile K mlist\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]);
    eps = atof(argv[3]);
    const char *pifile = argv[4];
    int K = atoi(argv[5]);
    N = 1 << n;
    int *Fm = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) Fm[x] = step_det(rule, x);
    double *pi = malloc(sizeof(double) * N), *wu = malloc(sizeof(double) * N), *w3 = malloc(sizeof(double) * N);
    int uonly = strcmp(pifile, "-") == 0;
    if (uonly) {
        for (int x = 0; x < N; x++) pi[x] = 1.0 / N;
    } else {
        FILE *f = fopen(pifile, "rb");
        if (!f) { fprintf(stderr, "cannot open %s\n", pifile); return 2; }
        size_t got = fread(pi, sizeof(double), N, f);
        fclose(f);
        if ((int)got != N) { fprintf(stderr, "short pi file %s\n", pifile); return 3; }
    }
    for (int x = 0; x < N; x++) wu[x] = 1.0 / N;
    const char *refname[3] = {"u", "pi", "pm3"};
    char buf[64];
    strncpy(buf, argv[6], 63); buf[63] = 0;
    for (char *tok = strtok(buf, ","); tok; tok = strtok(NULL, ",")) {
        m = atoi(tok);
        M = 1 << m;
        if (2 * m > n || m > 4) continue;
        int ng = n - 2 * m + 1, NR = 1 << (n - 2 * m);
        double *gk = calloc((size_t)N * M, sizeof(double)), *h = malloc(sizeof(double) * (size_t)N * M);
        double *pR = malloc(sizeof(double) * NR);
        for (int x = 0; x < N; x++) gk[(size_t)x * M + (x & (M - 1))] = 1.0;
        for (int k = 0; k <= K; k++) {
            if (k > 0) {
                memcpy(h, gk, sizeof(double) * (size_t)N * M);
                noise_rows(h, M);
                for (int x = 0; x < N; x++) memcpy(gk + (size_t)x * M, h + (size_t)Fm[x] * M, sizeof(double) * M);
            }
            for (int g = 0; g < ng; g++) {
                /* product of the three marginals for this gap */
                double pO[MAXM] = {0}, pS[MAXM] = {0};
                memset(pR, 0, sizeof(double) * NR);
                for (int x = 0; x < N; x++) {
                    int r = ((x >> m) & ((1 << g) - 1)) | ((x >> (2 * m + g)) << g);
                    pO[x & (M - 1)] += pi[x]; pS[(x >> (m + g)) & (M - 1)] += pi[x]; pR[r] += pi[x];
                }
                for (int x = 0; x < N; x++) {
                    int r = ((x >> m) & ((1 << g) - 1)) | ((x >> (2 * m + g)) << g);
                    w3[x] = pO[x & (M - 1)] * pS[(x >> (m + g)) & (M - 1)] * pR[r];
                }
                const double *wref[3] = {wu, pi, w3};
                for (int rf = 0; rf < (uonly ? 1 : 3); rf++) {
                    const double *w = wref[rf];
                    double T[MAXM][MAXM][MAXM];                 /* [b1][b2][c] */
                    memset(T, 0, sizeof T);
                    for (int x = 0; x < N; x++) {
                        double wx = w[x];
                        if (wx == 0.0) continue;
                        const double *gx = gk + (size_t)x * M;
                        double *t = T[x & (M - 1)][(x >> (m + g)) & (M - 1)];
                        for (int c = 0; c < M; c++) t[c] += wx * gx[c];
                    }
                    double p2c[MAXM][MAXM], p1c[MAXM][MAXM], p12[MAXM][MAXM], p1[MAXM] = {0}, p2[MAXM] = {0}, pc[MAXM] = {0};
                    memset(p2c, 0, sizeof p2c); memset(p1c, 0, sizeof p1c); memset(p12, 0, sizeof p12);
                    for (int b1 = 0; b1 < M; b1++)
                        for (int b2 = 0; b2 < M; b2++)
                            for (int c = 0; c < M; c++) {
                                double v = T[b1][b2][c];
                                p2c[b2][c] += v; p1c[b1][c] += v; p12[b1][b2] += v; p1[b1] += v; p2[b2] += v; pc[c] += v;
                            }
                    double U = 0.0, Fv = 0.0, HS = 0.0;
                    for (int b2 = 0; b2 < M; b2++) {
                        if (p2[b2] > 0.0) HS -= p2[b2] * log(p2[b2]);
                        for (int c = 0; c < M; c++)
                            if (p2c[b2][c] > 0.0) U += p2c[b2][c] * log(p2c[b2][c] / (p2[b2] * pc[c]));
                    }
                    for (int b1 = 0; b1 < M; b1++)
                        for (int b2 = 0; b2 < M; b2++)
                            for (int c = 0; c < M; c++) {
                                double v = T[b1][b2][c];
                                if (v > 0.0) Fv += v * log(v * p1[b1] / (p12[b1][b2] * p1c[b1][c]));
                            }
                    printf("U,%d,%d,%.6g,%d,%d,%s,%d,%.15g,%.15g,%.15g\n", rule, n, eps, m, g, refname[rf], k, U / LN2,
                           Fv / LN2, HS / LN2);
                }
            }
        }
        free(gk); free(h); free(pR);
    }
    return 0;
}

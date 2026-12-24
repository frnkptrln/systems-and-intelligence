/* wechsel.c -- Mutual images: two blocks on the ring of a noisy elementary cellular automaton.
 *
 * Chain: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) independently (each cell flips after the step).
 * State x in [0, 2^n), bit i = cell i; rule after Wolfram, index 4*l + 2*c + r, l = cell i-1 (left neighbour).
 *
 * Observer block O = cells 0..m-1.  Source block S(g) = cells m+g .. 2m+g-1: the block to the right of O behind a gap
 * of g cells, g = 0..n-2m.  Rest R(g) = the other n-2m cells (g of them in the right gap, n-2m-g in the left gap).
 * An arrangement "B1 left, B2 right, gap d" has the two directions
 *      image of B2 in B1 = (O, S(d)),       image of B1 in B2 = (O, S(n-2m-d))      (rotate the ring).
 *
 * Backward recursion (noise as a Kronecker product, never dense):
 *      g_k(x, c) = P(O_{t+k} = c | X_t = x),  g_0(x, c) = [x_O = c],  g_k(x, .) = (N g_{k-1})(F(x), .)
 * Because X_t is the full state of a Markov chain, conditioning on X_t = x is the same as setting it (start in x);
 * the reference only fixes how the starts are weighted.  References (weights w on X_t):
 *      u    uniform on all 2^n states (a stipulation)
 *      pi   stationary distribution (weights of the stationary process)
 *      pm3  pi_O x pi_S x pi_R : product of the marginals of the three parts under pi
 *      pm2  pi_O x pi_E        : block and its complement E = S u R (weighting of the self-image study)
 *      pc   product of the single-cell marginals under pi
 * Quantities per (g, ref, k), all in bit:
 *      Rec  = I(O_{t+k}; X_t)
 *      Self = I(O_{t+k}; O_t)
 *      F    = I(O_{t+k}; S_t | O_t)            image of S in O, rest averaged out
 *      G    = I(O_{t+k}; S_t | O_t, R_t)       image of S in O, rest held fixed
 *      FR   = I(O_{t+k}; R_t | O_t)            (chain rule: Rec = Self + FR + G; world image of the earlier study = FR + G)
 *      DF   = max_{b1} max_{b2,b2'} TV( P(O_{t+k}|b1,b2), P(O_{t+k}|b1,b2') )   rest averaged with the reference
 *      DG   = max_{b1,r} max_{b2,b2'} TV( g_k((b1,b2,r),.), g_k((b1,b2',r),.) )  (no weighting)
 * Stationary quantities per g under pi ("S" rows): H(O), H(R), H(pi), I(O;S), I(O;S|R), I(O;E), I(O;R).
 *
 * usage: wechsel rule n eps pifile K mlist
 *        pifile "-": no stationary distribution; only the reference u is computed and no "S" rows are written
 *        (used for the rings of 14 and 16 cells).
 * stdout: lines "K,rule,n,eps,m,g,ref,k,Rec,Self,F,G,FR,DF,DG" and "S,rule,n,eps,m,g,H_O,H_R,H_pi,I_OS,I_OS_R,I_OE,I_OR"
 * stderr: "RES rule n eps residual_L1 H(pi) min(pi)"
 * gcc -O3 -march=native -o wechsel wechsel.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXM 16          /* block states, m <= 4 */
static int n, N, m, M;
static double eps;
static int *F;
static const double LN2 = 0.69314718055994530942;

static int step_det(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i + n - 1) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

/* apply the noise N along the state index, for each of cols columns */
static void noise_rows(double *g, int cols) {
    if (eps == 0.0) return;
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

static double xlogx(double v) { return v > 0.0 ? v * log(v) : 0.0; }

static double *T3, *Qt, *wQ, *LQ;     /* work tables */

/* gk: N x M, hx[x] = sum_c g log g (nat), w: weights, iS, iR: index maps, NR = number of rest states */
static void stats(const double *gk, const double *lg, const double *hx, const double *w, const int *iS, const int *iR,
                  int NR, double *out) {
    memset(T3, 0, sizeof(double) * (size_t)M * M * M);
    memset(Qt, 0, sizeof(double) * (size_t)M * NR * M);
    memset(wQ, 0, sizeof(double) * (size_t)M * NR);
    double hsum = 0.0;
    for (int x = 0; x < N; x++) {
        double wx = w[x];
        if (wx == 0.0) continue;
        int b1 = x & (M - 1), b2 = iS[x], r = iR[x];
        const double *gx = gk + (size_t)x * M;
        double *t = T3 + ((size_t)b1 * M + b2) * M, *q = Qt + ((size_t)b1 * NR + r) * M;
        for (int c = 0; c < M; c++) { double v = wx * gx[c]; t[c] += v; q[c] += v; }
        wQ[(size_t)b1 * NR + r] += wx;
        hsum += wx * hx[x];
    }
    double pc[MAXM] = {0}, pB1[MAXM] = {0}, J[MAXM][MAXM], p12[MAXM][MAXM];
    memset(J, 0, sizeof J); memset(p12, 0, sizeof p12);
    for (int b1 = 0; b1 < M; b1++)
        for (int b2 = 0; b2 < M; b2++) {
            const double *t = T3 + ((size_t)b1 * M + b2) * M;
            for (int c = 0; c < M; c++) { J[b1][c] += t[c]; p12[b1][b2] += t[c]; pc[c] += t[c]; pB1[b1] += t[c]; }
        }
    double rec = hsum, self = 0.0, f = 0.0, fr = 0.0, gg = 0.0;
    for (int c = 0; c < M; c++) rec -= xlogx(pc[c]);
    for (int b1 = 0; b1 < M; b1++)
        for (int c = 0; c < M; c++)
            if (J[b1][c] > 0.0) self += J[b1][c] * log(J[b1][c] / (pB1[b1] * pc[c]));
    double DF = 0.0;
    for (int b1 = 0; b1 < M; b1++) {
        for (int b2 = 0; b2 < M; b2++) {
            const double *t = T3 + ((size_t)b1 * M + b2) * M;
            for (int c = 0; c < M; c++)
                if (t[c] > 0.0) f += t[c] * log(t[c] * pB1[b1] / (p12[b1][b2] * J[b1][c]));
            if (p12[b1][b2] <= 0.0) continue;
            for (int b3 = b2 + 1; b3 < M; b3++) {
                if (p12[b1][b3] <= 0.0) continue;
                const double *s = T3 + ((size_t)b1 * M + b3) * M;
                double tv = 0.0;
                for (int c = 0; c < M; c++) tv += fabs(t[c] / p12[b1][b2] - s[c] / p12[b1][b3]);
                tv *= 0.5;
                if (tv > DF) DF = tv;
            }
        }
    }
    for (int b1 = 0; b1 < M; b1++)
        for (int r = 0; r < NR; r++) {
            double ww = wQ[(size_t)b1 * NR + r];
            if (ww <= 0.0) continue;
            const double *q = Qt + ((size_t)b1 * NR + r) * M;
            double *lq = LQ + ((size_t)b1 * NR + r) * M;
            for (int c = 0; c < M; c++) {
                if (q[c] <= 0.0) { lq[c] = 0.0; continue; }
                lq[c] = log(q[c] / ww);
                fr += q[c] * (lq[c] - log(J[b1][c] / pB1[b1]));    /* FR = sum Q log( (Q/wQ) / (J/pB1) ) */
            }
        }
    /* G = sum_x w(x) sum_c g(x,c) [log g(x,c) - log q(c | b1, r)], term by term (Kullback-Leibler form) */
    for (int x = 0; x < N; x++) {
        double wx = w[x];
        if (wx == 0.0) continue;
        const double *gx = gk + (size_t)x * M, *lx = lg + (size_t)x * M;
        const double *lq = LQ + ((size_t)(x & (M - 1)) * NR + iR[x]) * M;
        double s = 0.0;
        for (int c = 0; c < M; c++) s += gx[c] * (lx[c] - lq[c]);
        gg += wx * s;
    }
    out[0] = rec / LN2; out[1] = self / LN2; out[2] = f / LN2; out[3] = gg / LN2; out[4] = fr / LN2; out[5] = DF;
}

/* worst case with the rest held fixed: max over (b1, r) and pairs b2, b2' of the total variation */
static double worst_G(const double *gk, int g) {
    int sh = m + g, NR = 1 << (n - 2 * m);
    double D = 0.0;
    for (int b1 = 0; b1 < M; b1++)
        for (int r = 0; r < NR; r++) {
            int base = b1 | ((r & ((1 << g) - 1)) << m) | ((r >> g) << (2 * m + g));
            for (int b2 = 0; b2 < M; b2++) {
                const double *p = gk + (size_t)(base | (b2 << sh)) * M;
                for (int b3 = b2 + 1; b3 < M; b3++) {
                    const double *q = gk + (size_t)(base | (b3 << sh)) * M;
                    double tv = 0.0;
                    for (int c = 0; c < M; c++) tv += fabs(p[c] - q[c]);
                    tv *= 0.5;
                    if (tv > D) D = tv;
                }
            }
        }
    return D;
}

static double entropy_of(const double *p, int len) {
    double h = 0.0;
    for (int i = 0; i < len; i++) if (p[i] > 0.0) h -= p[i] * log(p[i]);
    return h / LN2;
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: wechsel rule n eps pifile K mlist\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]);
    eps = atof(argv[3]);
    const char *pifile = argv[4];
    int K = atoi(argv[5]);
    N = 1 << n;
    F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = step_det(rule, x);
    double *pi = malloc(sizeof(double) * N);
    int uonly = strcmp(pifile, "-") == 0;      /* "-": no stationary distribution, uniform reference only */
    if (uonly) {
        for (int x = 0; x < N; x++) pi[x] = 1.0 / N;
    } else {
        FILE *f = fopen(pifile, "rb");
        if (!f) { fprintf(stderr, "cannot open %s\n", pifile); return 2; }
        size_t got = fread(pi, sizeof(double), N, f);
        fclose(f);
        if ((int)got != N) { fprintf(stderr, "short pi file %s\n", pifile); return 3; }
    }
    double Hpi = 0.0;
    if (!uonly) {   /* residual ||pi P - pi||_1, entropy, minimum */
        double *t = calloc(N, sizeof(double));
        for (int x = 0; x < N; x++) t[F[x]] += pi[x];
        noise_rows(t, 1);
        double res = 0, mn = 1.0;
        for (int y = 0; y < N; y++) { res += fabs(t[y] - pi[y]); if (pi[y] < mn) mn = pi[y]; }
        Hpi = entropy_of(pi, N);
        fprintf(stderr, "RES %d %d %.10g %.6e %.15g %.6e\n", rule, n, eps, res, Hpi, mn);
        free(t);
    }
    /* single-cell marginals and their product */
    double *wu = malloc(sizeof(double) * N), *wpc = malloc(sizeof(double) * N);
    {
        double p1[32] = {0};
        for (int x = 0; x < N; x++) for (int i = 0; i < n; i++) if ((x >> i) & 1) p1[i] += pi[x];
        for (int x = 0; x < N; x++) {
            double v = 1.0;
            for (int i = 0; i < n; i++) v *= ((x >> i) & 1) ? p1[i] : 1.0 - p1[i];
            wpc[x] = v; wu[x] = 1.0 / N;
        }
    }
    const char *refname[5] = {"u", "pi", "pm3", "pm2", "pc"};
    char buf[64];
    strncpy(buf, argv[6], 63); buf[63] = 0;
    for (char *tok = strtok(buf, ","); tok; tok = strtok(NULL, ",")) {
        m = atoi(tok);
        M = 1 << m;
        if (2 * m > n || m > 4) continue;
        int ng = n - 2 * m + 1, NR = 1 << (n - 2 * m), NE = 1 << (n - m);
        T3 = malloc(sizeof(double) * (size_t)M * M * M);
        Qt = malloc(sizeof(double) * (size_t)M * NR * M);
        wQ = malloc(sizeof(double) * (size_t)M * NR);
        LQ = malloc(sizeof(double) * (size_t)M * NR * M);
        /* index maps and weights per g */
        int **iS = malloc(sizeof(int *) * ng), **iR = malloc(sizeof(int *) * ng);
        double **wpm3 = malloc(sizeof(double *) * ng);
        double *wpm2 = malloc(sizeof(double) * N);
        double pO[MAXM] = {0};
        double *pE = calloc(NE, sizeof(double));
        for (int x = 0; x < N; x++) { pO[x & (M - 1)] += pi[x]; pE[x >> m] += pi[x]; }
        for (int x = 0; x < N; x++) wpm2[x] = pO[x & (M - 1)] * pE[x >> m];
        double HO = entropy_of(pO, M), HE = entropy_of(pE, NE);
        for (int g = 0; g < ng; g++) {
            iS[g] = malloc(sizeof(int) * N); iR[g] = malloc(sizeof(int) * N); wpm3[g] = malloc(sizeof(double) * N);
            double pS[MAXM] = {0};
            double *pR = calloc(NR, sizeof(double));
            double *pOS = calloc((size_t)M * M, sizeof(double)), *pOR = calloc((size_t)M * NR, sizeof(double)),
                   *pSR = calloc((size_t)M * NR, sizeof(double));
            for (int x = 0; x < N; x++) {
                int b1 = x & (M - 1);
                int b2 = (x >> (m + g)) & (M - 1);
                int r = ((x >> m) & ((1 << g) - 1)) | ((x >> (2 * m + g)) << g);
                iS[g][x] = b2; iR[g][x] = r;
                pS[b2] += pi[x]; pR[r] += pi[x];
                pOS[(size_t)b1 * M + b2] += pi[x]; pOR[(size_t)b1 * NR + r] += pi[x]; pSR[(size_t)b2 * NR + r] += pi[x];
            }
            for (int x = 0; x < N; x++) wpm3[g][x] = pO[x & (M - 1)] * pS[iS[g][x]] * pR[iR[g][x]];
            double HS = entropy_of(pS, M), HR = entropy_of(pR, NR), HOS = entropy_of(pOS, M * M),
                   HOR = entropy_of(pOR, M * NR), HSR = entropy_of(pSR, M * NR);
            if (!uonly)
                printf("S,%d,%d,%.6g,%d,%d,%.15g,%.15g,%.15g,%.15g,%.15g,%.15g,%.15g\n", rule, n, eps, m, g, HO, HR,
                       Hpi, HO + HS - HOS, HOR + HSR - HR - Hpi, HO + HE - Hpi, HO + HR - HOR);
            free(pR); free(pOS); free(pOR); free(pSR);
        }
        free(pE);
        double *gk = calloc((size_t)N * M, sizeof(double)), *h = malloc(sizeof(double) * (size_t)N * M);
        double *hx = malloc(sizeof(double) * N), *lg = malloc(sizeof(double) * (size_t)N * M);
        for (int x = 0; x < N; x++) gk[(size_t)x * M + (x & (M - 1))] = 1.0;
        for (int k = 0; k <= K; k++) {
            if (k > 0) {
                memcpy(h, gk, sizeof(double) * (size_t)N * M);
                noise_rows(h, M);
                for (int x = 0; x < N; x++) memcpy(gk + (size_t)x * M, h + (size_t)F[x] * M, sizeof(double) * M);
            }
            for (int x = 0; x < N; x++) {
                const double *gx = gk + (size_t)x * M;
                double *lx = lg + (size_t)x * M;
                double s = 0.0;
                for (int c = 0; c < M; c++) { lx[c] = gx[c] > 0.0 ? log(gx[c]) : 0.0; s += gx[c] * lx[c]; }
                hx[x] = s;
            }
            for (int g = 0; g < ng; g++) {
                double DG = worst_G(gk, g);
                const double *wref[5] = {wu, pi, wpm3[g], wpm2, wpc};
                for (int r = 0; r < (uonly ? 1 : 5); r++) {
                    double o[6];
                    stats(gk, lg, hx, wref[r], iS[g], iR[g], NR, o);
                    printf("K,%d,%d,%.6g,%d,%d,%s,%d,%.15g,%.15g,%.15g,%.15g,%.15g,%.12g,%.12g\n", rule, n, eps, m, g,
                           refname[r], k, o[0], o[1], o[2], o[3], o[4], o[5], DG);
                }
            }
        }
        for (int g = 0; g < ng; g++) { free(iS[g]); free(iR[g]); free(wpm3[g]); }
        free(iS); free(iR); free(wpm3); free(wpm2); free(gk); free(h); free(hx); free(lg); free(T3); free(Qt); free(wQ); free(LQ);
    }
    return 0;
}

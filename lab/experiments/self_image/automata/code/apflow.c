/* apflow.c -- Nachtrag nach Pruefung (Nr. 2 und 3): Eigenanteil und Weltbild unter Eingriff mit der Gewichtung
 * pi_B x pi_E (Randverteilungen von Block und Rest unter pi, unabhaengig zusammengesetzt). Das ist die Gewichtung,
 * die die Definition von Ay und Polani im stationaeren Prozess ergibt: die festgehaltene Groesse B_t nach ihrer
 * beobachteten Verteilung, die Quelle E_t nach ihrer Verteilung unter Eingriff in B_t (E_t ist kein Nachfahre von B_t).
 *
 * Kette, Block und Rueckwaertsrekursion wie in selfimage.c:
 *   g_k(x, b') = P(B_{t+k} = b' | X_t = x),  g_0(x, b') = [x_B = b'],  g_k(x, .) = (N g_{k-1})(F(x), .)
 * Gewicht w(x) = pi_B(x_B) * pi_E(x_E). Ausgabe je k = 0..K:
 *   Rec = I_w(B_{t+k}; X_t), Self = I_w(B_{t+k}; B_t), World = I_w(B_{t+k}; E_t | B_t)
 *
 * usage: apflow rule n eps pifile K mlist > out.csv
 * gcc -O3 -march=native -o apflow apflow.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int n, N, m, M;
static double eps;
static int *F;
static const double LN2 = 0.69314718055994530942;

static int Fmap(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i - 1 + n) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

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

static void backward_stats(const double *g, const double *w, double *Rec, double *Self, double *World) {
    double pBp[16] = {0}, pB[16] = {0}, J[16][16];
    memset(J, 0, sizeof J);
    for (int x = 0; x < N; x++) {
        double wx = w[x];
        if (wx == 0.0) continue;
        int b = x & (M - 1);
        const double *gx = g + (size_t)x * M;
        for (int c = 0; c < M; c++) { double v = wx * gx[c]; pBp[c] += v; J[b][c] += v; }
    }
    for (int b = 0; b < M; b++) { double s = 0; for (int c = 0; c < M; c++) s += J[b][c]; pB[b] = s; }
    double rec = 0, world = 0, self = 0;
    for (int x = 0; x < N; x++) {
        double wx = w[x];
        if (wx == 0.0) continue;
        int b = x & (M - 1);
        const double *gx = g + (size_t)x * M;
        for (int c = 0; c < M; c++) {
            double v = gx[c];
            if (v <= 0.0) continue;
            rec += wx * v * log(v / pBp[c]);
            world += wx * v * log(v * pB[b] / J[b][c]);
        }
    }
    for (int b = 0; b < M; b++)
        for (int c = 0; c < M; c++)
            if (J[b][c] > 0.0) self += J[b][c] * log(J[b][c] / (pB[b] * pBp[c]));
    *Rec = rec / LN2; *Self = self / LN2; *World = world / LN2;
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: apflow rule n eps pifile K mlist\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]);
    eps = atof(argv[3]);
    const char *pifile = argv[4];
    int K = atoi(argv[5]);
    const char *mlist = argv[6];
    N = 1 << n;
    F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = Fmap(rule, x);
    double *pi = malloc(sizeof(double) * N);
    FILE *f = fopen(pifile, "rb");
    if (!f) { fprintf(stderr, "cannot open %s\n", pifile); return 2; }
    if ((int)fread(pi, sizeof(double), N, f) != N) { fprintf(stderr, "short pi\n"); return 3; }
    fclose(f);
    double *w = malloc(sizeof(double) * N), *pE = malloc(sizeof(double) * N);
    printf("rule,n,eps,m,ref,k,Rec,Self,World\n");
    char buf[64];
    strncpy(buf, mlist, 63); buf[63] = 0;
    for (char *tok = strtok(buf, ","); tok; tok = strtok(NULL, ",")) {
        m = atoi(tok);
        M = 1 << m;
        int NE = 1 << (n - m);
        double pB[16] = {0};
        memset(pE, 0, sizeof(double) * NE);
        for (int x = 0; x < N; x++) { pB[x & (M - 1)] += pi[x]; pE[x >> m] += pi[x]; }
        for (int x = 0; x < N; x++) w[x] = pB[x & (M - 1)] * pE[x >> m];
        double *g = calloc((size_t)N * M, sizeof(double)), *h = malloc(sizeof(double) * (size_t)N * M);
        for (int x = 0; x < N; x++) g[(size_t)x * M + (x & (M - 1))] = 1.0;
        for (int k = 0; k <= K; k++) {
            if (k > 0) {
                memcpy(h, g, sizeof(double) * (size_t)N * M);
                noise_rows(h, M);
                for (int x = 0; x < N; x++) memcpy(g + (size_t)x * M, h + (size_t)F[x] * M, sizeof(double) * M);
            }
            double Rec, Self, World;
            backward_stats(g, w, &Rec, &Self, &World);
            printf("%d,%d,%.6g,%d,ap,%d,%.12g,%.12g,%.12g\n", rule, n, eps, m, k, Rec, Self, World);
        }
        free(g); free(h);
    }
    return 0;
}

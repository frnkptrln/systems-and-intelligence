/* abteil.c -- Klausel 4, Teil 5: Traegt ein abgeschottetes Abteil unter Eingriff ein Bild der Umgebung?
 *
 * Ring mit n Zellen, Bit i = Zelle i, Regel nach Wolfram (Index 4*l + 2*c + r, l = Zelle i-1).
 * Block B = Zellen 0..m-1. Linke Wandspalte = Zelle n-1, gesichert durch das Wandwort Lword, dessen
 * Wandspalte Lcol ist; rechte Wandspalte = Zelle m, gesichert durch Rword mit Wandspalte Rcol.
 * A = alle Zustaende, die beide Woerter an ihren Stellen tragen. R = B u Wortzellen, O = Rest des Rings.
 * In A ist B ein Abteil: seine Bahn haengt (ohne Rauschen) nur von x_B und den Woertern ab.
 *
 * (1) Deterministische Pruefung (eps = 0, unabhaengig vom eps-Argument): fuer alle x in A und k = 1..Kdet
 *     muss F^k(x)_B fuer alle x mit gleichem x_B gleich sein (viol_det = Zahl der Abweichungen), und die
 *     beiden Wandspalten muessen fuer alle x in A dieselbe Folge tragen (viol_wall).
 * (2) Mit Rauschen eps > 0 und stationaerem pi (Datei):
 *     P_A = pi(A); I_pi(B;O|A) unter pi bedingt auf A; I_pi(B;E) ohne Bedingung (E = alles ausser B);
 *     H_pi(B|A). Je k = 1..K, mit g_k(x,.) = P(B_{t+k} = . | X_t = x):
 *       D_A(k)  = max_b max_{x,x' in A, x_B = x'_B = b} TV(g_k(x,.), g_k(x',.))   (schlimmster Fall)
 *       F_A(k)  = I(B_{t+k}; O_t | B_t), X_t gleichverteilt auf A                  (Eingriff, Mittel)
 *       L_A(k)  = I(B_{t+k}; O_t | B_t), X_t ~ pi bedingt auf A                    (Eingriff, pi-gewichtet)
 *
 * usage: abteil rule n m Lword Lcol Rword Rcol eps pifile K Kdet
 * Ausgabe: Zeilen "S,..." (Zusammenfassung) und "K,..." (je Horizont k).
 * gcc -O3 -march=native -o abteil abteil.c -lm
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

static int fixmask = 0, fixval = 0, conflict = 0;

static void place(const char *w, int col, int wallcell) {
    int L = (int)strlen(w);
    int start = wallcell - col;
    for (int j = 0; j < L; j++) {
        int cell = ((start + j) % n + n) % n;
        int bit = w[j] - '0';
        if ((fixmask >> cell) & 1) {
            if (((fixval >> cell) & 1) != bit) conflict = 1;
        }
        fixmask |= 1 << cell;
        fixval |= bit << cell;
    }
}

int main(int argc, char **argv) {
    if (argc < 12) { fprintf(stderr, "usage: abteil rule n m Lword Lcol Rword Rcol eps pifile K Kdet\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]); m = atoi(argv[3]);
    const char *Lw = argv[4]; int Lc = atoi(argv[5]);
    const char *Rw = argv[6]; int Rc = atoi(argv[7]);
    eps = atof(argv[8]);
    const char *pifile = argv[9];
    int K = atoi(argv[10]), Kdet = atoi(argv[11]);
    N = 1 << n; M = 1 << m;
    F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = Fmap(rule, x);
    place(Lw, Lc, n - 1);
    place(Rw, Rc, m);
    int Bmask = M - 1;
    int Omask = (N - 1) & ~(fixmask | Bmask);
    int nO = __builtin_popcount(Omask);
    int nBfree = m - __builtin_popcount(fixmask & Bmask);
    /* Zustaende in A */
    int nA = 0;
    int *A = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) if ((x & fixmask) == fixval) A[nA++] = x;
    if (conflict || nO == 0 || nA == 0) {
        printf("S,%d,%d,%d,%.6g,%d,%d,%d,%s,,,,,,,,,\n", rule, n, m, eps, nA, nO, nBfree, conflict ? "conflict" : "noO");
        return 0;
    }
    /* (1) deterministische Pruefung */
    signed char *refB = malloc((size_t)M * (Kdet + 1));
    memset(refB, -1, (size_t)M * (Kdet + 1));
    signed char *refW = malloc((size_t)2 * (Kdet + 1));
    memset(refW, -1, (size_t)2 * (Kdet + 1));
    long viol_det = 0, viol_wall = 0;
    for (int a = 0; a < nA; a++) {
        int x = A[a], b = x & Bmask, y = x;
        for (int k = 1; k <= Kdet; k++) {
            y = F[y];
            int bk = y & Bmask;
            signed char *rb = refB + (size_t)b * (Kdet + 1) + k;
            if (*rb < 0) *rb = (signed char)bk; else if (*rb != bk) viol_det++;
            int wl = (y >> (n - 1)) & 1, wr = (y >> m) & 1;
            signed char *r0 = refW + 2 * k, *r1 = refW + 2 * k + 1;
            if (*r0 < 0) { *r0 = (signed char)wl; *r1 = (signed char)wr; }
            else if (*r0 != wl || *r1 != wr) viol_wall++;
        }
    }
    if (eps == 0.0 || strcmp(pifile, "-") == 0) {
        printf("S,%d,%d,%d,%.6g,%d,%d,%d,ok,%ld,%ld,,,,,,,\n", rule, n, m, eps, nA, nO, nBfree, viol_det, viol_wall);
        return 0;
    }
    /* (2) mit Rauschen */
    double *pi = malloc(sizeof(double) * N);
    FILE *f = fopen(pifile, "rb");
    if (!f) { fprintf(stderr, "cannot open %s\n", pifile); return 2; }
    if ((int)fread(pi, sizeof(double), N, f) != N) { fprintf(stderr, "short pi\n"); return 3; }
    fclose(f);
    double PA = 0;
    for (int a = 0; a < nA; a++) PA += pi[A[a]];
    /* I_pi(B;O|A): gemeinsame Verteilung von (x_B, x_O) auf A */
    double pB[16] = {0};
    double *pO = calloc(N, sizeof(double));
    for (int a = 0; a < nA; a++) { int x = A[a]; double p = pi[x] / PA; pB[x & Bmask] += p; pO[x & Omask] += p; }
    double IBO = 0, HB = 0;
    for (int a = 0; a < nA; a++) { int x = A[a]; double p = pi[x] / PA; if (p > 0) IBO += p * log(p / (pB[x & Bmask] * pO[x & Omask])); }
    for (int b = 0; b < M; b++) if (pB[b] > 0) HB -= pB[b] * log(pB[b]);
    /* I_pi(B;E) ohne Bedingung */
    double qB[16] = {0};
    double *qE = calloc(N, sizeof(double));
    for (int x = 0; x < N; x++) { qB[x & Bmask] += pi[x]; qE[x >> m] += pi[x]; }
    double IBE = 0;
    for (int x = 0; x < N; x++) if (pi[x] > 0) IBE += pi[x] * log(pi[x] / (qB[x & Bmask] * qE[x >> m]));
    /* Gruppen von A nach x_B */
    int *cnt = calloc(M, sizeof(int)), *off = calloc(M + 1, sizeof(int)), *grp = malloc(sizeof(int) * nA), *fill = calloc(M, sizeof(int));
    for (int a = 0; a < nA; a++) cnt[A[a] & Bmask]++;
    for (int b = 0; b < M; b++) off[b + 1] = off[b] + cnt[b];
    for (int a = 0; a < nA; a++) { int b = A[a] & Bmask; grp[off[b] + fill[b]++] = A[a]; }
    /* Rueckwaerts-Rekursion */
    double *g = calloc((size_t)N * M, sizeof(double)), *h = malloc(sizeof(double) * (size_t)N * M);
    for (int x = 0; x < N; x++) g[(size_t)x * M + (x & Bmask)] = 1.0;
    double maxD = 0, maxF = 0, maxL = 0;
    for (int k = 1; k <= K; k++) {
        memcpy(h, g, sizeof(double) * (size_t)N * M);
        noise_rows(h, M);
        for (int x = 0; x < N; x++) memcpy(g + (size_t)x * M, h + (size_t)F[x] * M, sizeof(double) * M);
        double D = 0, Fu = 0, Lp = 0;
        for (int b = 0; b < M; b++) {
            int c0 = off[b], c1 = off[b + 1], nb = c1 - c0;
            if (nb == 0) continue;
            /* schlimmster Fall */
            for (int i = c0; i < c1; i++) {
                const double *gi = g + (size_t)grp[i] * M;
                for (int j = i + 1; j < c1; j++) {
                    const double *gj = g + (size_t)grp[j] * M;
                    double tv = 0;
                    for (int c = 0; c < M; c++) tv += fabs(gi[c] - gj[c]);
                    tv *= 0.5;
                    if (tv > D) D = tv;
                }
            }
            /* Mittel gleichverteilt auf A_b, und pi-gewichtet */
            double mu[16] = {0}, mp[16] = {0}, wb = 0;
            for (int i = c0; i < c1; i++) {
                const double *gi = g + (size_t)grp[i] * M;
                double w = pi[grp[i]];
                wb += w;
                for (int c = 0; c < M; c++) { mu[c] += gi[c] / nb; mp[c] += w * gi[c]; }
            }
            for (int c = 0; c < M; c++) mp[c] /= wb;
            double fu = 0, lp = 0;
            for (int i = c0; i < c1; i++) {
                const double *gi = g + (size_t)grp[i] * M;
                double w = pi[grp[i]] / wb;
                for (int c = 0; c < M; c++) {
                    if (gi[c] <= 0) continue;
                    fu += gi[c] * log(gi[c] / mu[c]) / nb;
                    lp += w * gi[c] * log(gi[c] / mp[c]);
                }
            }
            Fu += fu * nb / nA;
            Lp += lp * wb / PA;
        }
        Fu /= LN2; Lp /= LN2;
        if (D > maxD) maxD = D;
        if (Fu > maxF) maxF = Fu;
        if (Lp > maxL) maxL = Lp;
        printf("K,%d,%d,%d,%.6g,%d,%.10g,%.10g,%.10g\n", rule, n, m, eps, k, D, Fu, Lp);
    }
    printf("S,%d,%d,%d,%.6g,%d,%d,%d,ok,%ld,%ld,%.12g,%.12g,%.12g,%.12g,%.6g,%.6g,%.6g\n", rule, n, m, eps, nA, nO, nBfree,
           viol_det, viol_wall, PA, IBO / LN2, IBE / LN2, HB / LN2, maxD, maxF, maxL);
    return 0;
}

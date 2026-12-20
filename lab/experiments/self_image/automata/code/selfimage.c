/* selfimage.c -- Klausel 4: Eigenanteil, Weltbild und Selbstbild fuer Bloecke in verrauschten ECA auf Ringen.
 *
 * Kette: X_{t+1} = F(X_t) XOR eta, eta_i ~ Bernoulli(eps) unabhaengig (Kippen nach dem Schritt).
 * Zustand x in [0, 2^n), Bit i = Zelle i; Regel nach Wolfram, Index 4*l + 2*c + r, l = Zelle i-1.
 * Block B = Zellen 0..m-1 (b = x & (2^m - 1)), Rest E = Zellen m..n-1 (e = x >> m).
 * Ring und pi sind verschiebungsinvariant, die Lage des Blocks spielt keine Rolle.
 *
 * Zwei Referenzen fuer den Zustand X_t:
 *   ref = pi : stationaere Verteilung (aus Datei, GTH, siehe markov.c),
 *   ref = u  : Gleichverteilung auf allen 2^n Zustaenden (Eingriff: jeder Weltzustand wird gesetzt,
 *              alle gleich gewichtet; B_t und E_t unabhaengig).
 * Weil X_t der volle Zustand einer Markov-Kette ist, ist Bedingen auf X_t = x dasselbe wie Setzen
 * (Start in x); die Referenz legt nur fest, wie die Starts gewichtet werden.
 *
 * Rueckwaerts (Bild der Gegenwart in der Zukunft des Blocks):
 *   g_k(x, b') = P(B_{t+k} = b' | X_t = x),  g_0(x, b') = [x_B = b'],  g_k(x, .) = (N g_{k-1})(F(x), .)
 *   Rec(k)   = I(B_{t+k}; X_t)
 *   Self(k)  = I(B_{t+k}; B_t)
 *   World(k) = I(B_{t+k}; E_t | B_t)    (direkt berechnet, nicht als Differenz)
 * Vorwaerts (Bild der Zukunft des Ganzen im Block):
 *   V_k(y, b) = P(B_t = b, X_{t+k} = y),  V_0(y, b) = w(y) [y_B = b],  V_k = N push_F V_{k-1}
 *   Pred(k)      = I(B_t; X_{t+k}),   HX(k) = H(X_{t+k})
 *   PredSelf(k)  = I(B_t; B_{t+k})    (gleiche gemeinsame Verteilung wie Self(k): Kontrolle)
 *   PredWorld(k) = I(B_t; E_{t+k} | B_{t+k})   (direkt berechnet)
 *   PredE(k)     = I(B_t; E_{t+k});  bei k = 0 ist das I(B_t; E_t)
 *
 * usage: selfimage rule n eps pifile K mlist > out.csv
 *        pifile "-" setzt pi gleichverteilt (nur fuer bijektives F richtig; das Residuum zeigt es).
 * stderr: "RES rule n eps residual_L1 H(pi) min(pi)"
 * gcc -O3 -march=native -o selfimage selfimage.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int n, N, m, M, NE;
static double eps;
static int *F;

static int Fmap(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i - 1 + n) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

/* Rauschen N (Kronecker-Produkt) entlang des Zustandsindex, fuer jede der cols Spalten. */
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

static const double LN2 = 0.69314718055994530942;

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

static double *pX, *JE, *pE;

static void forward_stats(const double *V, double *Pred, double *HX, double *PSelf, double *PWorld, double *PE) {
    double pB[16] = {0}, pBp[16] = {0}, JB[16][16];
    memset(JB, 0, sizeof JB);
    double hx = 0;
    for (int y = 0; y < N; y++) {
        int bp = y & (M - 1);
        const double *vy = V + (size_t)y * M;
        double s = 0;
        for (int b = 0; b < M; b++) { double v = vy[b]; s += v; pB[b] += v; JB[b][bp] += v; }
        pX[y] = s;
        if (s > 0.0) hx -= s * log(s);
    }
    for (int c = 0; c < M; c++) { double s = 0; for (int b = 0; b < M; b++) s += JB[b][c]; pBp[c] = s; }
    double pred = 0, pworld = 0, pself = 0, pe = 0;
    for (int y = 0; y < N; y++) {
        int bp = y & (M - 1);
        const double *vy = V + (size_t)y * M;
        for (int b = 0; b < M; b++) {
            double v = vy[b];
            if (v <= 0.0) continue;
            pred += v * log(v / (pB[b] * pX[y]));
            pworld += v * log(v * pBp[bp] / (JB[b][bp] * pX[y]));
        }
    }
    for (int b = 0; b < M; b++)
        for (int c = 0; c < M; c++)
            if (JB[b][c] > 0.0) pself += JB[b][c] * log(JB[b][c] / (pB[b] * pBp[c]));
    memset(JE, 0, sizeof(double) * (size_t)M * NE);
    memset(pE, 0, sizeof(double) * NE);
    for (int y = 0; y < N; y++) {
        int e = y >> m;
        const double *vy = V + (size_t)y * M;
        for (int b = 0; b < M; b++) JE[(size_t)b * NE + e] += vy[b];
    }
    for (int b = 0; b < M; b++)
        for (int e = 0; e < NE; e++) pE[e] += JE[(size_t)b * NE + e];
    for (int b = 0; b < M; b++)
        for (int e = 0; e < NE; e++) {
            double v = JE[(size_t)b * NE + e];
            if (v > 0.0) pe += v * log(v / (pB[b] * pE[e]));
        }
    *Pred = pred / LN2; *HX = hx / LN2; *PSelf = pself / LN2; *PWorld = pworld / LN2; *PE = pe / LN2;
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: selfimage rule n eps pifile K mlist\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]);
    eps = atof(argv[3]);
    const char *pifile = argv[4];
    int K = atoi(argv[5]);
    const char *mlist = argv[6];
    N = 1 << n;
    F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = Fmap(rule, x);
    double *pi = malloc(sizeof(double) * N), *uni = malloc(sizeof(double) * N);
    for (int x = 0; x < N; x++) uni[x] = 1.0 / N;
    if (strcmp(pifile, "-") == 0) {
        for (int x = 0; x < N; x++) pi[x] = 1.0 / N;
    } else {
        FILE *f = fopen(pifile, "rb");
        if (!f) { fprintf(stderr, "cannot open %s\n", pifile); return 2; }
        size_t got = fread(pi, sizeof(double), N, f);
        fclose(f);
        if ((int)got != N) { fprintf(stderr, "short pi file %s\n", pifile); return 3; }
    }
    /* Residuum ||pi P - pi||_1, Entropie, Minimum */
    {
        double *t = calloc(N, sizeof(double));
        for (int x = 0; x < N; x++) t[F[x]] += pi[x];
        noise_rows(t, 1);
        double res = 0, H = 0, mn = 1.0;
        for (int y = 0; y < N; y++) {
            res += fabs(t[y] - pi[y]);
            if (pi[y] > 0) H -= pi[y] * log(pi[y]);
            if (pi[y] < mn) mn = pi[y];
        }
        fprintf(stderr, "RES %d %d %.10g %.6e %.15g %.6e\n", rule, n, eps, res, H / LN2, mn);
        free(t);
    }
    pX = malloc(sizeof(double) * N);
    pE = malloc(sizeof(double) * N);
    JE = malloc(sizeof(double) * N);   /* M * NE = N */
    printf("rule,n,eps,m,ref,k,Rec,Self,World,Pred,HX,PredSelf,PredWorld,PredE\n");
    const char *refname[2] = {"pi", "u"};
    const double *wref[2] = {pi, uni};
    char buf[64];
    strncpy(buf, mlist, 63); buf[63] = 0;
    for (char *tok = strtok(buf, ","); tok; tok = strtok(NULL, ",")) {
        m = atoi(tok);
        M = 1 << m;
        NE = 1 << (n - m);
        double *g = calloc((size_t)N * M, sizeof(double)), *h = malloc(sizeof(double) * (size_t)N * M);
        double *V[2], *U = malloc(sizeof(double) * (size_t)N * M);
        for (int r = 0; r < 2; r++) V[r] = calloc((size_t)N * M, sizeof(double));
        for (int x = 0; x < N; x++) g[(size_t)x * M + (x & (M - 1))] = 1.0;
        for (int r = 0; r < 2; r++)
            for (int y = 0; y < N; y++) V[r][(size_t)y * M + (y & (M - 1))] = wref[r][y];
        for (int k = 0; k <= K; k++) {
            if (k > 0) {
                memcpy(h, g, sizeof(double) * (size_t)N * M);
                noise_rows(h, M);
                for (int x = 0; x < N; x++) memcpy(g + (size_t)x * M, h + (size_t)F[x] * M, sizeof(double) * M);
                for (int r = 0; r < 2; r++) {
                    memset(U, 0, sizeof(double) * (size_t)N * M);
                    for (int x = 0; x < N; x++) {
                        double *dst = U + (size_t)F[x] * M;
                        const double *src = V[r] + (size_t)x * M;
                        for (int b = 0; b < M; b++) dst[b] += src[b];
                    }
                    noise_rows(U, M);
                    double *tmp = V[r]; V[r] = U; U = tmp;
                }
            }
            for (int r = 0; r < 2; r++) {
                double Rec, Self, World, Pred, HX, PS, PW, PE;
                backward_stats(g, wref[r], &Rec, &Self, &World);
                forward_stats(V[r], &Pred, &HX, &PS, &PW, &PE);
                printf("%d,%d,%.6g,%d,%s,%d,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g\n",
                       rule, n, eps, m, refname[r], k, Rec, Self, World, Pred, HX, PS, PW, PE);
            }
        }
        free(g); free(h); free(U); free(V[0]); free(V[1]);
    }
    return 0;
}

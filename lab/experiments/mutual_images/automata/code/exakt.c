/* exakt.c -- exact zero tests for the images G (rest held fixed) and F (rest averaged, uniform reference).
 *
 * Same chain and same blocks as wechsel.c: O = cells 0..m-1, S(g) = cells m+g..2m+g-1, R(g) = the other cells,
 * g_k(x, c) = P(O_{t+k} = c | X_t = x) by the backward recursion g_k(x, .) = (N g_{k-1})(F(x), .).
 *
 * Mode A (rigorous, eps = 1/4).  With eps = 1/4 the numerators A_k(x, c) = 4^(n k) g_k(x, c) are non-negative
 * integers below 4^(n k) <= 2^576 (n <= 12, k <= 24); the noise step is u, v -> 3u + v, u + 3v per cell.  They are
 * carried modulo ten primes below 2^62 whose product exceeds 2^619.  Two numerators (or two sums of at most 2^8
 * numerators) that agree modulo all ten primes are equal as integers (Chinese remainder theorem, |difference| < 2^585).
 *      G_k = 0  iff  A_k((b1,b2,r), .) = A_k((b1,b2',r), .) for all b1, r, b2, b2'      (any full-support reference)
 *      F_k = 0  iff  sum_r A_k((b1,b2,r), .) = sum_r A_k((b1,b2',r), .) for all b1, b2, b2'   (uniform reference)
 * Mode B (identity in eps, probabilistic).  The same recursion in the field F_p, p = 2^61 - 1, with eps replaced by two
 * pseudo-random residues e1, e2 (noise step u, v -> (1-e)u + e v, e u + (1-e) v).  g_k(x, c) is a polynomial in eps of
 * degree <= n k <= 288; a polynomial that is not zero modulo p vanishes at a random residue with probability
 * <= 288 / 2^61 (Schwartz-Zippel), at both with probability < 2e-32.
 *
 * usage: exakt rule n m K
 * stdout, one line per (g, k): rule,n,m,g,k,zG_A,zF_A,zG_B,zF_B      (1 = exactly zero)
 * gcc -O3 -march=native -o exakt exakt.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned long long u64;
typedef __uint128_t u128;

#define NPA 10
static const u64 PA[NPA] = {4611686018427387847ULL, 4611686018427387817ULL, 4611686018427387787ULL,
                            4611686018427387761ULL, 4611686018427387751ULL, 4611686018427387737ULL,
                            4611686018427387733ULL, 4611686018427387709ULL, 4611686018427387701ULL,
                            4611686018427387631ULL};
static const u64 PB = (1ULL << 61) - 1;

static int n, N, m, M;
static int *F;

static int step_det(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i + n - 1) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

static inline u64 mulB(u64 a, u64 b) {          /* a*b mod 2^61 - 1 */
    u128 t = (u128)a * b;
    u64 lo = (u64)(t & PB), hi = (u64)(t >> 61);
    u64 s = lo + hi;
    s = (s & PB) + (s >> 61);
    return s >= PB ? s - PB : s;
}

/* one noise step on h (N x M); mode A: weights 3, 1 modulo p; mode B: weights 1-e, e in F_PB */
static void noise_A(u64 *h, u64 p) {
    for (int i = 0; i < n; i++) {
        int bit = 1 << i;
        for (int y = 0; y < N; y++) {
            if (y & bit) continue;
            u64 *a = h + (size_t)y * M, *b = h + (size_t)(y | bit) * M;
            for (int c = 0; c < M; c++) {
                u64 u = a[c], v = b[c];
                u64 s = 3 * u + v, t = u + 3 * v;      /* < 4p < 2^64 */
                a[c] = s % p; b[c] = t % p;
            }
        }
    }
}
static void noise_B(u64 *h, u64 e) {
    u64 f = (PB + 1 - e) % PB;
    for (int i = 0; i < n; i++) {
        int bit = 1 << i;
        for (int y = 0; y < N; y++) {
            if (y & bit) continue;
            u64 *a = h + (size_t)y * M, *b = h + (size_t)(y | bit) * M;
            for (int c = 0; c < M; c++) {
                u64 u = a[c], v = b[c];
                u64 s = mulB(f, u) + mulB(e, v), t = mulB(e, u) + mulB(f, v);
                a[c] = s >= PB ? s - PB : s; b[c] = t >= PB ? t - PB : t;
            }
        }
    }
}

/* tests for one channel; returns bit 0: G zero, bit 1: F zero */
static int tests(const u64 *gk, int g, u64 p, u64 *sum) {
    int sh = m + g, NR = 1 << (n - 2 * m);
    int zG = 1, zF = 1;
    memset(sum, 0, sizeof(u64) * (size_t)M * M * M);
    for (int b1 = 0; b1 < M; b1++)
        for (int r = 0; r < NR; r++) {
            int base = b1 | ((r & ((1 << g) - 1)) << m) | ((r >> g) << (2 * m + g));
            const u64 *p0 = gk + (size_t)base * M;
            for (int b2 = 0; b2 < M; b2++) {
                const u64 *q = gk + (size_t)(base | (b2 << sh)) * M;
                u64 *s = sum + ((size_t)b1 * M + b2) * M;
                for (int c = 0; c < M; c++) {
                    if (q[c] != p0[c]) zG = 0;
                    u64 t = s[c] + q[c];
                    s[c] = t >= p ? t - p : t;
                }
            }
        }
    for (int b1 = 0; b1 < M; b1++)
        for (int b2 = 1; b2 < M; b2++)
            for (int c = 0; c < M; c++)
                if (sum[((size_t)b1 * M + b2) * M + c] != sum[((size_t)b1 * M) * M + c]) zF = 0;
    return zG | (zF << 1);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: exakt rule n m K\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]); m = atoi(argv[3]);
    int K = atoi(argv[4]);
    N = 1 << n; M = 1 << m;
    if (2 * m > n || n > 12 || K > 24) { fprintf(stderr, "out of range\n"); return 1; }
    F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = step_det(rule, x);
    int ng = n - 2 * m + 1, NCH = NPA + 2;
    /* two pseudo-random residues for mode B (splitmix64, fixed seed so that the run is reproducible) */
    u64 eB[2];
    {
        u64 z = 0x9E3779B97F4A7C15ULL * (u64)(1000003 * rule + 1009 * n + m + 12345);
        for (int i = 0; i < 2; i++) {
            z += 0x9E3779B97F4A7C15ULL;
            u64 t = z;
            t = (t ^ (t >> 30)) * 0xBF58476D1CE4E5B9ULL;
            t = (t ^ (t >> 27)) * 0x94D049BB133111EBULL;
            t ^= t >> 31;
            eB[i] = 2 + t % (PB - 3);
        }
    }
    u64 **gk = malloc(sizeof(u64 *) * NCH);
    u64 *h = malloc(sizeof(u64) * (size_t)N * M), *sum = malloc(sizeof(u64) * (size_t)M * M * M);
    for (int ch = 0; ch < NCH; ch++) {
        gk[ch] = calloc((size_t)N * M, sizeof(u64));
        for (int x = 0; x < N; x++) gk[ch][(size_t)x * M + (x & (M - 1))] = 1;
    }
    for (int k = 1; k <= K; k++) {
        for (int ch = 0; ch < NCH; ch++) {
            memcpy(h, gk[ch], sizeof(u64) * (size_t)N * M);
            if (ch < NPA) noise_A(h, PA[ch]); else noise_B(h, eB[ch - NPA]);
            for (int x = 0; x < N; x++) memcpy(gk[ch] + (size_t)x * M, h + (size_t)F[x] * M, sizeof(u64) * M);
        }
        for (int g = 0; g < ng; g++) {
            int zGA = 1, zFA = 1, zGB = 1, zFB = 1;
            for (int ch = 0; ch < NCH; ch++) {
                int t = tests(gk[ch], g, ch < NPA ? PA[ch] : PB, sum);
                if (ch < NPA) { zGA &= t & 1; zFA &= (t >> 1) & 1; }
                else { zGB &= t & 1; zFB &= (t >> 1) & 1; }
            }
            printf("%d,%d,%d,%d,%d,%d,%d,%d,%d\n", rule, n, m, g, k, zGA, zFA, zGB, zFB);
        }
    }
    return 0;
}

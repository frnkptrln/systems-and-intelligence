/* privat.c -- privacy without noise (eps = 0): in which states does the content of the source block S never change
 * the trajectory of the observer block O?
 *
 * Ring with n cells, bit i = cell i, rule after Wolfram (index 4*l + 2*c + r, l = cell i-1), deterministic map F.
 * Observer O = cells 0..m-1, source S(g) = cells m+g..2m+g-1 (gap g to the right of O), rest R(g) = the other cells.
 *
 * Exact for all times: x ~ x' iff F^t(x)_O = F^t(x')_O for all t >= 0.  The classes are computed by partition
 * refinement, c_0(x) = x_O, c_{j+1}(x) = (c_j(x), c_j(F(x))), until the number of classes is stable (then it is stable
 * for ever).  c_j separates two states iff their O-trajectories differ at some time <= j.
 *
 * S is "private in the state (b1, r)" if all 2^m states (b1, b2, r) lie in one class: with the observer's own state b1
 * and the rest r held fixed, no content of S ever shows in O.  "private for r" requires this for every b1.
 * first[.] = first time at which the O-trajectories of a non-private group differ.
 *
 * usage: privat rule n m
 * stdout, one line per g: rule,n,m,g,groups,private_groups,rests,private_rests,rounds,classes,max_first,mean_first
 *   groups = 2^(n-m) pairs (b1, r); rests = 2^(n-2m); max_first/mean_first over the non-private groups (0 if none)
 * gcc -O3 -march=native -o privat privat.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n, N, m, M;

static int step_det(int rule, int x) {
    int y = 0;
    for (int i = 0; i < n; i++) {
        int l = (x >> ((i + n - 1) % n)) & 1, c = (x >> i) & 1, r = (x >> ((i + 1) % n)) & 1;
        y |= ((rule >> (4 * l + 2 * c + r)) & 1) << i;
    }
    return y;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: privat rule n m\n"); return 1; }
    int rule = atoi(argv[1]);
    n = atoi(argv[2]); m = atoi(argv[3]);
    N = 1 << n; M = 1 << m;
    int *F = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) F[x] = step_det(rule, x);
    int ng = n - 2 * m + 1, NR = 1 << (n - 2 * m);
    int *cls = malloc(sizeof(int) * N), *nw = malloc(sizeof(int) * N);
    int *map = malloc(sizeof(int) * (size_t)N * 2);            /* pair -> new label via direct table when small */
    /* first-separation time per group and g */
    int **first = malloc(sizeof(int *) * ng);
    for (int g = 0; g < ng; g++) { first[g] = malloc(sizeof(int) * (N / M)); for (int i = 0; i < N / M; i++) first[g][i] = -1; }
    for (int x = 0; x < N; x++) cls[x] = x & (M - 1);
    int ncls = M, rounds = 0;
    /* hash table for pairs */
    int HS = 1; while (HS < 4 * N) HS <<= 1;
    long long *hk = malloc(sizeof(long long) * HS);
    int *hv = malloc(sizeof(int) * HS);
    for (int j = 0;; j++) {
        /* record groups that are split by the current classes c_j (time <= j) */
        for (int g = 0; g < ng; g++) {
            int sh = m + g;
            for (int b1 = 0; b1 < M; b1++)
                for (int r = 0; r < NR; r++) {
                    int grp = b1 * NR + r;
                    if (first[g][grp] >= 0) continue;
                    int base = b1 | ((r & ((1 << g) - 1)) << m) | ((r >> g) << (2 * m + g));
                    int c0 = cls[base];
                    for (int b2 = 1; b2 < M; b2++)
                        if (cls[base | (b2 << sh)] != c0) { first[g][grp] = j; break; }
                }
        }
        /* refine */
        for (int i = 0; i < HS; i++) hk[i] = -1;
        int cnt = 0;
        for (int x = 0; x < N; x++) {
            long long key = (long long)cls[x] * N + cls[F[x]];
            unsigned h = (unsigned)((key * 0x9E3779B97F4A7C15ULL) >> 40) & (HS - 1);
            while (hk[h] != -1 && hk[h] != key) h = (h + 1) & (HS - 1);
            if (hk[h] == -1) { hk[h] = key; hv[h] = cnt++; }
            nw[x] = hv[h];
        }
        rounds = j + 1;
        int same = (cnt == ncls);
        memcpy(cls, nw, sizeof(int) * N);
        ncls = cnt;
        if (same) break;
    }
    for (int g = 0; g < ng; g++) {
        int priv = 0, privr = 0, maxf = 0;
        double sumf = 0;
        for (int r = 0; r < NR; r++) {
            int all = 1;
            for (int b1 = 0; b1 < M; b1++) {
                int fv = first[g][b1 * NR + r];
                if (fv < 0) priv++;
                else { all = 0; sumf += fv; if (fv > maxf) maxf = fv; }
            }
            privr += all;
        }
        int groups = N / M;
        printf("%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%.6f\n", rule, n, m, g, groups, priv, NR, privr, rounds, ncls, maxf,
               groups - priv > 0 ? sumf / (groups - priv) : 0.0);
    }
    (void)map;
    return 0;
}

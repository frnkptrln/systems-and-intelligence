/* setsim.c -- Mengen-Simulation (exakt bis auf vergessene Korrelation mit dem Aussenraum).
 *
 * Bereich R = [0, Wd) = k Pufferzellen + Wort w (Laenge m) + k Pufferzellen. Startmenge V_0 = alle Woerter
 * mit w in der Mitte und beliebigem Puffer. Schritt: V_{t+1} = { F(a v b)|_R : v in V_t, a,b in {0,1} },
 * d.h. die beiden Nachbarzellen ausserhalb von R sind in jedem Schritt beliebig (staerkster Gegner).
 * V_t enthaelt also alle tatsaechlich moeglichen Bereichszustaende (Ueberapproximation, daher korrekt):
 * Ist Spalte p in allen V_t (bis zur ersten Wiederholung der Mengenfolge) konstant, ist w blockierend in p.
 * Die Mengenfolge ist deterministisch; wiederholt sich eine Menge, ist die Folge periodisch.
 * Die dreiwertige Simulation ist der Spezialfall, in dem V_t durch das Produkt der Zellmengen ersetzt wird.
 *
 * usage: setsim rule word k maxsteps          (word als 0/1-String, links->rechts)
 * Ausgabe: blockierende Spalten (Wortkoordinaten), Mengengroessen, Zykluslaenge, Spaltenfolgen.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static inline u64 ra(int rule, u64 l, u64 c, u64 r) {
    u64 o = 0;
    if (rule & 1) o |= ~l & ~c & ~r; if (rule & 2) o |= ~l & ~c & r; if (rule & 4) o |= ~l & c & ~r; if (rule & 8) o |= ~l & c & r;
    if (rule & 16) o |= l & ~c & ~r; if (rule & 32) o |= l & ~c & r; if (rule & 64) o |= l & c & ~r; if (rule & 128) o |= l & c & r;
    return o;
}
#define HIST 16
int main(int argc, char **argv) {
    int rule = atoi(argv[1]); const char *ws = argv[2]; int k = atoi(argv[3]); int maxsteps = atoi(argv[4]);
    int m = strlen(ws), Wd = m + 2 * k;
    if (Wd > 28) { fprintf(stderr, "too wide\n"); return 1; }
    u64 NB = 1ULL << Wd, nwords = (NB + 63) / 64, mask = (1ULL << Wd) - 1;
    u64 *hist[HIST]; for (int i = 0; i < HIST; i++) hist[i] = calloc(nwords, 8);
    u64 *cur = calloc(nwords, 8), *nxt = calloc(nwords, 8);
    u64 w = 0; for (int i = 0; i < m; i++) if (ws[i] == '1') w |= 1ULL << (k + i);
    for (u64 b = 0; b < (1ULL << (2 * k)); b++) {
        u64 v = w | (b & ((1ULL << k) - 1)) | ((b >> k) << (k + m));
        cur[v >> 6] |= 1ULL << (v & 63);
    }
    u64 colmask = ((1ULL << m) - 1) << k, alive = colmask;
    int t, found = -1, period = 0; long maxsize = 0;
    static char colseq[64][4096];
    for (t = 0; t <= maxsteps; t++) {
        /* Spalten pruefen */
        u64 A = ~0ULL, O = 0; long sz = 0;
        for (u64 i = 0; i < nwords; i++) { u64 x = cur[i]; while (x) { int b = __builtin_ctzll(x); x &= x - 1; u64 v = (i << 6) | b; A &= v; O |= v; sz++; } }
        if (sz > maxsize) maxsize = sz;
        alive &= ~(A ^ O);
        if (t < 4096) for (int p = 0; p < m; p++) { int bb = k + p; colseq[p][t] = ((A ^ O) >> bb & 1) ? '*' : ('0' + ((A >> bb) & 1)); }
        if (!alive) break;
        /* Wiederholung? */
        for (int h = 1; h <= HIST && h <= t; h++) {
            u64 *H = hist[(t - h) % HIST];
            if (!memcmp(H, cur, nwords * 8)) { found = t - h; period = h; break; }
        }
        if (found >= 0) break;
        memcpy(hist[t % HIST], cur, nwords * 8);
        /* Schritt */
        memset(nxt, 0, nwords * 8);
        for (u64 i = 0; i < nwords; i++) {
            u64 x = cur[i];
            while (x) {
                int b = __builtin_ctzll(x); x &= x - 1;
                u64 v = (i << 6) | b;
                for (int a = 0; a < 2; a++) for (int c = 0; c < 2; c++) {
                    u64 l = ((v << 1) | a) & mask, r = (v >> 1) | ((u64)c << (Wd - 1));
                    u64 y = ra(rule, l, v, r) & mask;
                    nxt[y >> 6] |= 1ULL << (y & 63);
                }
            }
        }
        u64 *tmp = cur; cur = nxt; nxt = tmp;
    }
    printf("rule=%d word=%s k=%d steps=%d cycle_start=%d period=%d maxsetsize=%ld blocking_cols=", rule, ws, k, t, found, period, maxsize);
    if (found < 0) printf("(none: %s)", alive ? "unresolved" : "all columns broken");
    else for (int p = 0; p < m; p++) if ((alive >> (k + p)) & 1) printf("%d ", p);
    printf("\n");
    if (found >= 0) for (int p = 0; p < m; p++) if ((alive >> (k + p)) & 1) {
        int L = t < 4096 ? t : 4095; colseq[p][L] = 0;
        printf("  col %d seq %s\n", p, colseq[p]);
    }
    return 0;
}

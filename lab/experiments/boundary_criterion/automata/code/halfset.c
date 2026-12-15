/* halfset.c -- Beweis (oder Scheitern) einer Eindringtiefen-Schranke in einen homogenen Bereich.
 *
 * Halbgerade: Zellen [0, inf) tragen zur Zeit 0 den homogenen Hintergrund bg (0 oder 1), Zellen < 0 beliebig.
 * Bereich R = [-k, D]. Startmenge: Puffer [-k,-1] beliebig, [0,D] = bg. Schritt: linke Eingabe (Zelle -k-1)
 * in jedem Schritt beliebig, rechte Eingabe (Zelle D+1) = Hintergrundbahn bg(t).
 * Die Mengenfolge V_t ist eine Ueberapproximation aller echten Bereichszustaende, solange Zelle D+1 wirklich
 * Hintergrund ist. Zeigt die Rechnung, dass in allen V_t die Zellen >= d0 (mit d0 <= D) Hintergrund tragen,
 * folgt per Induktion ueber t, dass keine linke Ergaenzung je tiefer als d0-1 eindringt (fuer alle Zeiten).
 * Die Folge (V_t, t mod Periode(bg)) ist deterministisch; Wiederholung => periodisch => Aussage fuer alle t.
 *
 * usage: halfset rule bg k D maxsteps [mirror]   (mirror=1: Regel gespiegelt, d.h. Eindringen von rechts)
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
static int mirror(int r) { int s = 0; for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) for (int c = 0; c < 2; c++) if ((r >> (4 * c + 2 * b + a)) & 1) s |= 1 << (4 * a + 2 * b + c); return s; }
#define HIST 8
int main(int argc, char **argv) {
    int rule = atoi(argv[1]), bg0 = atoi(argv[2]), k = atoi(argv[3]), D = atoi(argv[4]), maxsteps = atoi(argv[5]);
    if (argc > 6 && atoi(argv[6])) rule = mirror(rule);
    int Wd = k + D + 1;            /* Bit i <-> Zelle i-k */
    if (Wd > 30) { fprintf(stderr, "too wide\n"); return 1; }
    u64 NB = 1ULL << Wd, nw = (NB + 63) / 64, mask = NB - 1;
    /* Hintergrundbahn */
    int bg[100000]; bg[0] = bg0;
    for (int t = 1; t <= maxsteps + 2; t++) { int b = bg[t - 1]; bg[t] = (rule >> (4 * b + 2 * b + b)) & 1; }
    int bper = (bg[1] == bg[0]) ? 1 : 2;   /* homogener Hintergrund: Periode 1 oder 2 */
    u64 *cur = calloc(nw, 8), *nxt = calloc(nw, 8), *hist[HIST];
    for (int i = 0; i < HIST; i++) hist[i] = calloc(nw, 8);
    u64 dom = ((1ULL << (D + 1)) - 1) << k;
    for (u64 b = 0; b < (1ULL << k); b++) { u64 v = b | (bg0 ? dom : 0); cur[v >> 6] |= 1ULL << (v & 63); }
    int maxdepth = -1, t, found = -1, period = 0; long maxsize = 0;
    int depth_at_t[4096];
    for (t = 0; t <= maxsteps; t++) {
        /* Tiefe: groesste Zelle i>=0 mit Abweichung vom Hintergrund */
        u64 bgw = bg[t] ? dom : 0, devmask = 0; long sz = 0;
        for (u64 i = 0; i < nw; i++) { u64 x = cur[i]; while (x) { int b = __builtin_ctzll(x); x &= x - 1; u64 v = (i << 6) | b; devmask |= (v ^ bgw) & dom; sz++; } }
        if (sz > maxsize) maxsize = sz;
        int d = devmask ? (63 - __builtin_clzll(devmask)) - k : -1;
        if (t < 4096) depth_at_t[t] = d;
        if (d > maxdepth) maxdepth = d;
        if (maxdepth >= D) break;       /* Annahme am rechten Rand nicht mehr gedeckt */
        if (t % bper == 0) {
            for (int h = 1; h <= HIST; h++) {
                int tt = t - h * bper; if (tt < 0) break;
                if (!memcmp(hist[(tt / bper) % HIST], cur, nw * 8)) { found = tt; period = h * bper; break; }
            }
            if (found >= 0) break;
            memcpy(hist[(t / bper) % HIST], cur, nw * 8);
        }
        memset(nxt, 0, nw * 8);
        u64 rin = (u64)bg[t] << (Wd - 1);
        for (u64 i = 0; i < nw; i++) {
            u64 x = cur[i];
            while (x) {
                int b = __builtin_ctzll(x); x &= x - 1;
                u64 v = (i << 6) | b;
                for (int a = 0; a < 2; a++) {
                    u64 l = ((v << 1) | a) & mask, r = (v >> 1) | rin;
                    u64 y = ra(rule, l, v, r) & mask;
                    nxt[y >> 6] |= 1ULL << (y & 63);
                }
            }
        }
        u64 *tmp = cur; cur = nxt; nxt = tmp;
    }
    int proved = (found >= 0 && maxdepth < D);
    printf("rule=%d bg=%d k=%d D=%d steps=%d cycle_start=%d period=%d maxsetsize=%ld maxdepth=%d %s\n", rule, bg0, k, D, t,
           found, period, maxsize, maxdepth, proved ? "PROVED: depth bounded for all times" : (maxdepth >= D ? "FAILED: reaches D" : "UNRESOLVED"));
    return 0;
}

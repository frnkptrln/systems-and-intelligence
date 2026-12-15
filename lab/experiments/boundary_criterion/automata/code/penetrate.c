/* penetrate.c -- wie tief kann eine beliebige linke Ergaenzung in einen homogenen Bereich eindringen?
 * Konfiguration: Zellen [-l,0) = Ergaenzung (alle 2^l Moeglichkeiten), Zellen [0, R) = Hintergrundwort
 * (periodisch wiederholt), rechts davon der Hintergrund bis zum Fensterrand. Simuliert T Schritte und
 * vergleicht jede Zelle i in [0, D) mit der Referenzbahn (Ergaenzung = Hintergrund). Ausgabe: groesste
 * erreichte Tiefe (erste Zelle von links, die je abweicht, zaehlt; Tiefe = max i mit Abweichung).
 * Fenster: Bitpaket ueber 4 Woerter (256 Zellen); Randmuell rechts erreicht Zellen < R-T nicht.
 * usage: penetrate rule l T bgword(z.B. 0 oder 01)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
#define NW 4
static inline u64 ra(int rule, u64 l, u64 c, u64 r) {
    u64 o = 0;
    if (rule & 1) o |= ~l & ~c & ~r; if (rule & 2) o |= ~l & ~c & r; if (rule & 4) o |= ~l & c & ~r; if (rule & 8) o |= ~l & c & r;
    if (rule & 16) o |= l & ~c & ~r; if (rule & 32) o |= l & ~c & r; if (rule & 64) o |= l & c & ~r; if (rule & 128) o |= l & c & r;
    return o;
}
static void step(int rule, u64 *x) {
    u64 y[NW];
    for (int w = 0; w < NW; w++) {
        u64 c = x[w], l = (c << 1) | (w ? x[w - 1] >> 63 : 0), r = (c >> 1) | (w < NW - 1 ? x[w + 1] << 63 : 0);
        y[w] = ra(rule, l, c, r);
    }
    memcpy(x, y, sizeof(y));
}
static int getb(const u64 *x, int i) { return (x[i >> 6] >> (i & 63)) & 1; }
static void setb(u64 *x, int i, int v) { if (v) x[i >> 6] |= 1ULL << (i & 63); else x[i >> 6] &= ~(1ULL << (i & 63)); }
int main(int argc, char **argv) {
    int rule = atoi(argv[1]), l = atoi(argv[2]), T = atoi(argv[3]);
    const char *bg = argv[4]; int bl = strlen(bg);
    int off = 64;            /* Zelle 0 sitzt bei Bit off */
    int Wc = NW * 64;
    /* Referenz */
    static u64 ref[2048][NW];
    u64 x[NW]; memset(x, 0, sizeof(x));
    for (int i = -off; i < Wc - off; i++) setb(x, i + off, bg[((i % bl) + bl) % bl] - '0');
    for (int t = 0; t <= T; t++) { memcpy(ref[t], x, sizeof(x)); step(rule, x); }
    int D = Wc - off - T - 1; /* vertrauenswuerdige Tiefe */
    int best = -1; unsigned long long bestc = 0; long hist[257]; memset(hist, 0, sizeof(hist));
    for (unsigned long long c = 0; c < (1ULL << l); c++) {
        memcpy(x, ref[0], sizeof(x));
        for (int k = 0; k < l; k++) setb(x, off - 1 - k, (c >> k) & 1);
        int dmax = -1;
        for (int t = 0; t <= T; t++) {
            for (int i = D - 1; i > dmax; i--) if (getb(x, off + i) != getb(ref[t], off + i)) { dmax = i; break; }
            step(rule, x);
        }
        hist[dmax + 1]++;
        if (dmax > best) { best = dmax; bestc = c; }
    }
    printf("rule=%d l=%d T=%d bg=%s trusted_depth=%d max_depth=%d witness(cells -1,-2,..)=", rule, l, T, bg, D, best);
    for (int k = 0; k < l; k++) printf("%d", (int)((bestc >> k) & 1));
    printf("\nhist(depth+1):");
    for (int i = 0; i <= 40 && i < 257; i++) if (hist[i]) printf(" %d:%ld", i - 1, hist[i]);
    printf("\n");
    return 0;
}

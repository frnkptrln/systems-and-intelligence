/* walls.c -- Waende (blockierende Woerter, Kurka 1997) in elementaren zellulaeren Automaten.
 *
 * Konvention: Regelnummer nach Wolfram, f(a,b,c) = (rule >> (4a+2b+c)) & 1, a = linker Nachbar.
 * Bitgepackte Fenster: Bit i = Zelle i (Zelle 0 ganz links). Woerter werden links->rechts ausgegeben.
 *
 * Modi:
 *   search  Lfull pad maxsteps rule...        kuerzestes dreiwertig blockierendes Wort je Regel (Laengen 1..Lfull)
 *   single  L pad maxsteps rule...            nur Laenge L: Zahl der dreiwertig blockierenden Woerter
 *   exact   mmax T rule...                    exakte Aufzaehlung aller Ergaenzungen vs. dreiwertig, Horizont T
 *   refute  L seed rule...                    exakte Widerlegung aller Woerter der Laenge L (jede Spalte)
 *   table   m pad maxsteps rule               Spaltenmasken dreiwertig blockierender Woerter der Laenge m
 *   ring    rule n seed t0 T1 T2 mw pad nverify   Abteile auf einem grossen Ring
 *
 * Dreiwertige Simulation: Werte 0,1,* ; ein Wert ist bestimmt, wenn alle Ergaenzungen der
 * unbekannten Nachbarn dasselbe liefern. Fenster [0,W) = pad + Wort + pad, ausserhalb immer *.
 * Das ist korrekt (sound): Werte, die so bestimmt sind, sind fuer jede Ergaenzung gleich, weil
 * die dreiwertige Fortsetzung monoton in der Informationsordnung ist und * ausserhalb die
 * schwaechste Annahme ist. Das Fenster ist ein endliches deterministisches System; wiederholt
 * sich sein Zustand, ist die Bahn fuer alle Zeiten bekannt.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;

static u64 rs = 0x243F6A8885A308D3ULL;
static inline u64 rnd(void) { /* splitmix64 */
    u64 z = (rs += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

static inline u64 lowmask(int w) { return w >= 64 ? ~0ULL : ((1ULL << w) - 1); }

/* Regel auf bitgepackten Woertern: l,c,r enthalten fuer jedes Bit den linken/mittleren/rechten Nachbarn */
static inline u64 ruleapply(int rule, u64 l, u64 c, u64 r) {
    u64 o = 0;
    if (rule & 1)   o |= ~l & ~c & ~r;
    if (rule & 2)   o |= ~l & ~c &  r;
    if (rule & 4)   o |= ~l &  c & ~r;
    if (rule & 8)   o |= ~l &  c &  r;
    if (rule & 16)  o |=  l & ~c & ~r;
    if (rule & 32)  o |=  l & ~c &  r;
    if (rule & 64)  o |=  l &  c & ~r;
    if (rule & 128) o |=  l &  c &  r;
    return o;
}
/* ein Schritt auf einem Fenster der Breite <= 64; ausserhalb wird 0 gelesen (Randmuell laeuft mit Tempo 1 ein) */
static inline u64 step1(int rule, u64 x, u64 mask) {
    return ruleapply(rule, (x << 1) & mask, x, x >> 1) & mask;
}
/* ein Schritt auf nw Woertern */
static void stepN(int rule, const u64 *x, u64 *y, int nw) {
    for (int w = 0; w < nw; w++) {
        u64 c = x[w];
        u64 l = (c << 1) | (w > 0 ? x[w - 1] >> 63 : 0);
        u64 r = (c >> 1) | (w < nw - 1 ? x[w + 1] << 63 : 0);
        y[w] = ruleapply(rule, l, c, r);
    }
}

/* ---------- dreiwertiger Schritt: K = bekannt, V = Wert (V Teilmenge von K) ---------- */
static inline void step3(int rule, u64 mask, u64 K, u64 V, u64 *Ko, u64 *Vo) {
    u64 KL = (K << 1) & mask, VL = (V << 1) & mask;
    u64 KR = K >> 1, VR = V >> 1;
    u64 L1 = ~KL | VL, L0 = ~KL | ~VL;
    u64 C1 = ~K | V, C0 = ~K | ~V;
    u64 R1 = ~KR | VR, R0 = ~KR | ~VR;
    u64 can1 = 0, can0 = 0, t;
    t = L0 & C0 & R0; if (rule & 1)   can1 |= t; else can0 |= t;
    t = L0 & C0 & R1; if (rule & 2)   can1 |= t; else can0 |= t;
    t = L0 & C1 & R0; if (rule & 4)   can1 |= t; else can0 |= t;
    t = L0 & C1 & R1; if (rule & 8)   can1 |= t; else can0 |= t;
    t = L1 & C0 & R0; if (rule & 16)  can1 |= t; else can0 |= t;
    t = L1 & C0 & R1; if (rule & 32)  can1 |= t; else can0 |= t;
    t = L1 & C1 & R0; if (rule & 64)  can1 |= t; else can0 |= t;
    t = L1 & C1 & R1; if (rule & 128) can1 |= t; else can0 |= t;
    *Ko = (can1 ^ can0) & mask;   /* genau ein Wert moeglich */
    *Vo = can1 & ~can0 & mask;
}

/* ---------- Hashtabelle zur Zykluserkennung ---------- */
#define HBITS 18
#define HSIZE (1u << HBITS)
static u64 hK[HSIZE], hV[HSIZE], hG[HSIZE];
static int hT[HSIZE];
static u64 GEN = 0;
static inline u64 hmix(u64 a, u64 b) {
    u64 h = a * 0x9E3779B97F4A7C15ULL ^ (b * 0xC2B2AE3D27D4EB4FULL + 0x165667B19E3779F9ULL);
    h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32;
    return h;
}
static inline int hlook(u64 K, u64 V, int t) {
    u64 h = hmix(K, V) & (HSIZE - 1);
    while (hG[h] == GEN) {
        if (hK[h] == K && hV[h] == V) return hT[h];
        h = (h + 1) & (HSIZE - 1);
    }
    hG[h] = GEN; hK[h] = K; hV[h] = V; hT[h] = t;
    return -1;
}

typedef struct { u64 alive; int mu, lam, status; } res3; /* status 0: keine Wand, 1: Zyklus gefunden, 2: ungeklaert */

/* Wort w (Laenge m) bei Bits [pad,pad+m); alive = Spalten (Fensterkoordinaten), die zu allen Zeiten bestimmt sind */
static res3 analyze(int rule, u64 word, int m, int pad, int maxsteps) {
    res3 r;
    int W = m + 2 * pad;
    u64 mask = lowmask(W);
    u64 K = lowmask(m) << pad, V = word << pad;
    u64 alive = K;
    GEN++;
    for (int t = 0; t <= maxsteps; t++) {
        alive &= K;
        if (!alive) { r.alive = 0; r.mu = -1; r.lam = -1; r.status = 0; return r; }
        int s = hlook(K, V, t);
        if (s >= 0) { r.alive = alive; r.mu = s; r.lam = t - s; r.status = 1; return r; }
        step3(rule, mask, K, V, &K, &V);
    }
    r.alive = alive; r.mu = -1; r.lam = -1; r.status = 2;
    return r;
}

/* Spalte p (Wortkoordinate) dreiwertig ueber len Schritte: -1 = *, sonst 0/1 */
static void coltraj(int rule, u64 word, int m, int pad, int p, int len, signed char *out) {
    int W = m + 2 * pad;
    u64 mask = lowmask(W);
    u64 K = lowmask(m) << pad, V = word << pad;
    for (int t = 0; t < len; t++) {
        int b = pad + p;
        out[t] = ((K >> b) & 1) ? (signed char)((V >> b) & 1) : -1;
        step3(rule, mask, K, V, &K, &V);
    }
}
/* minimale Periode der Spalte im Zyklus und ihre Einschwingzeit; c hat Laenge >= mu+2*lam */
static void colperiod(const signed char *c, int mu, int lam, int *per, int *tau) {
    int d;
    for (d = 1; d <= lam; d++) {
        if (lam % d) continue;
        int ok = 1;
        for (int t = mu; t < mu + lam; t++) if (c[t] != c[t + d]) { ok = 0; break; }
        if (ok) break;
    }
    *per = d;
    int tt = mu;
    while (tt > 0 && c[tt - 1] == c[tt - 1 + d]) tt--;
    *tau = tt;
}

static u64 revbits(u64 x, int m) { u64 r = 0; for (int i = 0; i < m; i++) { r = (r << 1) | (x & 1); x >>= 1; } return r; }
static void wordstr(u64 w, int m, char *s) { for (int i = 0; i < m; i++) s[i] = '0' + ((w >> i) & 1); s[m] = 0; }

/* ======================= search ======================= */
static void search_mode(int Lfull, int pad, int maxsteps, int *rules, int nr) {
    printf("rule,m_min,n_words,n_pairs,word,col,col_period,col_transient,mu,lam,per_min,per_max,unresolved\n");
    for (int ri = 0; ri < nr; ri++) {
        int rule = rules[ri];
        int found = 0; long unres = 0;
        for (int m = 1; m <= Lfull && !found; m++) {
            long nwords = 0, npairs = 0; int perMin = 1 << 30, perMax = 0;
            u64 repw = 0; int repc = -1, repper = 0, reptau = 0, repmu = 0, replam = 0;
            for (u64 idx = 0; idx < (1ULL << m); idx++) {
                u64 w = revbits(idx, m);           /* lexikographische Reihenfolge, Zelle 0 zuerst */
                res3 r = analyze(rule, w, m, pad, maxsteps);
                if (r.status == 2) { unres++; continue; }
                if (r.status == 1 && r.alive) {
                    u64 a = r.alive >> pad;
                    nwords++;
                    int len = r.mu + 2 * r.lam + 2;
                    signed char *c = (signed char *)malloc(len);
                    for (int p = 0; p < m; p++) if ((a >> p) & 1) {
                        npairs++;
                        coltraj(rule, w, m, pad, p, len, c);
                        int per, tau; colperiod(c, r.mu, r.lam, &per, &tau);
                        if (per < perMin) perMin = per;
                        if (per > perMax) perMax = per;
                        if (repc < 0) { repw = w; repc = p; repper = per; reptau = tau; repmu = r.mu; replam = r.lam; }
                    }
                    free(c);
                }
            }
            if (nwords) {
                char s[80]; wordstr(repw, m, s);
                printf("%d,%d,%ld,%ld,%s,%d,%d,%d,%d,%d,%d,%d,%ld\n", rule, m, nwords, npairs, s, repc, repper, reptau,
                       repmu, replam, perMin, perMax, unres);
                found = 1;
            }
        }
        if (!found) printf("%d,0,0,0,,,,,,,,,%ld\n", rule, unres);
        fflush(stdout);
    }
}

/* ======================= single (nur Laenge L) ======================= */
static void single_mode(int L, int pad, int maxsteps, int *rules, int nr) {
    printf("rule,L,n_words,n_pairs,first_word,first_col,unresolved,max_steps_seen\n");
    for (int ri = 0; ri < nr; ri++) {
        int rule = rules[ri];
        long nwords = 0, npairs = 0, unres = 0; u64 firstw = 0; int firstc = -1; int maxst = 0;
        for (u64 w = 0; w < (1ULL << L); w++) {
            res3 r = analyze(rule, w, L, pad, maxsteps);
            if (r.status == 2) { unres++; continue; }
            if (r.status == 1) { if (r.mu + r.lam > maxst) maxst = r.mu + r.lam; }
            if (r.status == 1 && r.alive) {
                u64 a = r.alive >> pad;
                nwords++; npairs += __builtin_popcountll(a);
                if (firstc < 0) { firstw = w; firstc = __builtin_ctzll(a); }
            }
        }
        char s[80] = ""; if (firstc >= 0) wordstr(firstw, L, s);
        printf("%d,%d,%ld,%ld,%s,%d,%ld,%d\n", rule, L, nwords, npairs, s, firstc, unres, maxst);
        fflush(stdout);
    }
}

/* ======================= exact (Aufzaehlung) vs dreiwertig, plus exakter Beweiser ======================= */
/* Exakter Beweiser (sound): Spalte p ist bis t1 fuer alle Ergaenzungen bestimmt, und zur Zeit t1 ist ein
 * zusammenhaengender Block [a,b) um p fuer alle Ergaenzungen bestimmt mit Inhalt u, und
 *   (R) u enthaelt das Ausgangswort w an derselben Stelle (Wiederkehr; Induktion ueber Perioden), oder
 *   (B) u ist dreiwertig blockierend in Spalte p-a.
 * Dann ist w blockierend in Spalte p.                                                                     */
static int pad_for(int len) { int p = (64 - len) / 2; return p > 16 ? 16 : p; }
/* Fixpunkt-Variante: (K) ein Teilblock des zur Zeit t1 bestimmten Blocks ist ein bereits bewiesenes Paar (Wort, Spalte).
 * Ausgabe je Paar (Regel, Wort, Spalte) mit Beweisart: 3 = dreiwertig, R/B/K = exakt (t1 angegeben). */
#define MMAXP 8
static void prove_mode(int mmax, int T, int *rules, int nr) {
    printf("rule,m,word,col,t_exact,t_3v,proof,proof_t1,col_seq\n");
    fprintf(stderr, "rule,pairs,proved_3v,proved_exact_extra,rounds,exact_through_T_unproved\n");
    static u64 accA[MMAXP + 1][1 << MMAXP][40], accO[MMAXP + 1][1 << MMAXP][40];
    static u64 known[MMAXP + 1][1 << MMAXP];
    static signed char pt1s[MMAXP + 1][1 << MMAXP][MMAXP];
    static char kinds[MMAXP + 1][1 << MMAXP][MMAXP];
    if (mmax > MMAXP || T > 30) { fprintf(stderr, "limits\n"); return; }
    for (int ri = 0; ri < nr; ri++) {
        int rule = rules[ri];
        memset(known, 0, sizeof(known));
        long pairs = 0, pr3 = 0, prx = 0, unp = 0;
        for (int m = 1; m <= mmax; m++) {
            int W = m + 2 * T; u64 mask = lowmask(W);
            for (u64 w = 0; w < (1ULL << m); w++) {
                for (int t = 0; t <= T; t++) { accA[m][w][t] = ~0ULL; accO[m][w][t] = 0; }
                u64 ncomp = 1ULL << (2 * T);
                for (u64 c = 0; c < ncomp; c++) {
                    u64 x = (c & lowmask(T)) | (w << T) | ((c >> T) << (T + m));
                    for (int t = 0; t <= T; t++) { accA[m][w][t] &= x; accO[m][w][t] |= x; if (t < T) x = step1(rule, x, mask); }
                }
                res3 full = analyze(rule, w, m, 16, 100000);
                known[m][w] = (full.status == 1) ? (full.alive >> 16) : 0;
                for (int p = 0; p < m; p++) { pt1s[m][w][p] = -1; kinds[m][w][p] = ((known[m][w] >> p) & 1) ? '3' : '-'; }
            }
        }
        int rounds = 0, changed = 1;
        while (changed) {
            changed = 0; rounds++;
            for (int m = 1; m <= mmax; m++) {
                int W = m + 2 * T;
                for (u64 w = 0; w < (1ULL << m); w++) for (int p = 0; p < m; p++) {
                    if ((known[m][w] >> p) & 1) continue;
                    int b = T + p, hx = T + 1;
                    for (int t = 0; t <= T; t++) if ((((accA[m][w][t] ^ accO[m][w][t]) >> b) & 1)) { hx = t; break; }
                    for (int t1 = 1; t1 <= T && t1 < hx; t1++) {
                        u64 trusted = lowmask(W - t1) & ~lowmask(t1);
                        u64 D = ~(accA[m][w][t1] ^ accO[m][w][t1]) & trusted;
                        int a0 = b, b0 = b + 1;
                        while (a0 - 1 >= 0 && ((D >> (a0 - 1)) & 1)) a0--;
                        while (b0 < W && ((D >> b0) & 1)) b0++;
                        int len = b0 - a0;
                        u64 u = (accA[m][w][t1] >> a0) & lowmask(len);
                        char k = 0;
                        if (a0 <= T && b0 >= T + m && ((u >> (T - a0)) & lowmask(m)) == w) k = 'R';
                        if (!k) {
                            int pd = pad_for(len);
                            if (pd >= 2) { res3 rr = analyze(rule, u, len, pd, 100000); if (rr.status == 1 && ((rr.alive >> (pd + b - a0)) & 1)) k = 'B'; }
                        }
                        if (!k) {
                            for (int a = a0; a <= b && !k; a++) for (int l = 1; l <= mmax && a + l <= b0 && !k; l++) {
                                if (a + l <= b) continue;
                                u64 us = (accA[m][w][t1] >> a) & lowmask(l);
                                if ((known[l][us] >> (b - a)) & 1) k = 'K';
                            }
                        }
                        if (k) { known[m][w] |= 1ULL << p; pt1s[m][w][p] = t1; kinds[m][w][p] = k; changed = 1; break; }
                    }
                }
            }
        }
        for (int m = 1; m <= mmax; m++) {
            int W = m + 2 * T, mm = m; (void)W;
            u64 mask = lowmask(m + 2 * T);
            for (u64 idx = 0; idx < (1ULL << m); idx++) {
                u64 w = revbits(idx, m);
                u64 K3[40], K = lowmask(m) << T, V = w << T;
                for (int t = 0; t <= T; t++) { K3[t] = K; step3(rule, mask, K, V, &K, &V); }
                for (int p = 0; p < mm; p++) {
                    int b = T + p, hx = T + 1, h3 = T + 1;
                    for (int t = 0; t <= T; t++) {
                        if (hx > T && (((accA[m][w][t] ^ accO[m][w][t]) >> b) & 1)) hx = t;
                        if (h3 > T && !((K3[t] >> b) & 1)) h3 = t;
                    }
                    pairs++;
                    char k = kinds[m][w][p];
                    if (k == '3') pr3++; else if (k != '-') prx++;
                    if (k == '-' && hx == T + 1) unp++;
                    char s[80]; wordstr(w, m, s);
                    char cs[80]; int nt = (hx < T + 1 ? hx : T + 1);
                    for (int t = 0; t < nt; t++) cs[t] = '0' + ((accA[m][w][t] >> b) & 1);
                    cs[nt] = 0;
                    printf("%d,%d,%s,%d,%d,%d,%c,%d,%s\n", rule, m, s, p, hx, h3, k, pt1s[m][w][p], cs);
                }
            }
        }
        fprintf(stderr, "%d,%ld,%ld,%ld,%d,%ld\n", rule, pairs, pr3, prx, rounds, unp);
        fflush(stdout); fflush(stderr);
    }
}
static void exact_mode(int mmax, int T, int *rules, int nr) {
    /* Zeilen: jede Abweichung exakt/dreiwertig und jeder exakte Beweis */
    printf("rule,m,word,col,t_exact,t_3v,block3v,proof_t1,proof_kind,col_seq\n");
    fprintf(stderr, "rule,pairs,pairs_disc,pairs_exactT_not3v,cells_disc,cells_unsound,proved_3v,proved_exact_only\n");
    for (int ri = 0; ri < nr; ri++) {
        int rule = rules[ri];
        long pairs = 0, pdisc = 0, pexT = 0, cdisc = 0, cuns = 0, pr3 = 0, prx = 0;
        for (int m = 1; m <= mmax; m++) {
            int W = m + 2 * T;
            u64 mask = lowmask(W);
            for (u64 idx = 0; idx < (1ULL << m); idx++) {
                u64 w = revbits(idx, m);
                u64 accA[64], accO[64];
                for (int t = 0; t <= T; t++) { accA[t] = ~0ULL; accO[t] = 0; }
                u64 ncomp = 1ULL << (2 * T);
                for (u64 c = 0; c < ncomp; c++) {
                    u64 left = c & lowmask(T), right = c >> T;
                    u64 x = left | (w << T) | (right << (T + m));
                    for (int t = 0; t <= T; t++) {
                        accA[t] &= x; accO[t] |= x;
                        if (t < T) x = step1(rule, x, mask);
                    }
                }
                u64 K3[64], K = lowmask(m) << T, V = w << T;
                for (int t = 0; t <= T; t++) { K3[t] = K; step3(rule, mask, K, V, &K, &V); }
                res3 full = analyze(rule, w, m, 16, 100000);
                u64 alive3 = (full.status == 1) ? (full.alive >> 16) : 0;
                for (int p = 0; p < m; p++) {
                    int b = T + p, hx = T + 1, h3 = T + 1;
                    for (int t = 0; t <= T; t++) {
                        int ex = !(((accA[t] ^ accO[t]) >> b) & 1);
                        int tv = (K3[t] >> b) & 1;
                        if (tv && !ex) cuns++;
                        if (ex && !tv) cdisc++;
                        if (!ex && hx > T) hx = t;
                        if (!tv && h3 > T) h3 = t;
                    }
                    pairs++;
                    int b3 = (alive3 >> p) & 1;
                    /* exakter Beweisversuch */
                    int pt1 = -1; char kind = '-';
                    for (int t1 = 1; t1 <= T && t1 < hx; t1++) {
                        u64 trusted = lowmask(W - t1) & ~lowmask(t1);
                        u64 D = ~(accA[t1] ^ accO[t1]) & trusted;
                        if (!((D >> b) & 1)) break;
                        int a0 = b, b0 = b + 1;
                        while (a0 - 1 >= 0 && ((D >> (a0 - 1)) & 1)) a0--;
                        while (b0 < W && ((D >> b0) & 1)) b0++;
                        int len = b0 - a0;
                        u64 u = (accA[t1] >> a0) & lowmask(len);
                        if (a0 <= T && b0 >= T + m && ((u >> (T - a0)) & lowmask(m)) == w) { pt1 = t1; kind = 'R'; break; }
                        int pd = pad_for(len);
                        if (pd >= 2) {
                            res3 rr = analyze(rule, u, len, pd, 100000);
                            if (rr.status == 1 && ((rr.alive >> (pd + b - a0)) & 1)) { pt1 = t1; kind = 'B'; break; }
                        }
                    }
                    if (b3) pr3++;
                    else if (pt1 >= 0) prx++;
                    if (hx != h3 || pt1 >= 0) {
                        if (hx != h3) pdisc++;
                        char s[80]; wordstr(w, m, s);
                        char cs[80]; int nt = (hx < T + 1 ? hx : T + 1);
                        for (int t = 0; t < nt; t++) cs[t] = '0' + ((accA[t] >> b) & 1);
                        cs[nt] = 0;
                        printf("%d,%d,%s,%d,%d,%d,%d,%d,%c,%s\n", rule, m, s, p, hx, h3, b3, pt1, kind, cs);
                    }
                    if (hx == T + 1 && h3 <= T) pexT++;
                }
            }
        }
        fprintf(stderr, "%d,%ld,%ld,%ld,%ld,%ld,%ld,%ld\n", rule, pairs, pdisc, pexT, cdisc, cuns, pr3, prx);
        fflush(stdout); fflush(stderr);
    }
}

/* ======================= refute: exakte Widerlegung ======================= */
#define MAXNW 16
static int nwT(int L, int T) { return (L + 2 * T + 63) / 64; }
static inline void setbit(u64 *x, int i, int v) { if (v) x[i >> 6] |= 1ULL << (i & 63); else x[i >> 6] &= ~(1ULL << (i & 63)); }
static inline u64 getbits(const u64 *x, int pos, int L) { /* L <= 32 */
    int wi = pos >> 6, of = pos & 63;
    u64 v = x[wi] >> of;
    if (of + L > 64) v |= x[wi + 1] << (64 - of);
    return v & lowmask(L);
}
/* Simuliere Fenster [0, L+2T) mit Wort bei [T,T+L) und gegebener Ergaenzung; traj[t] = Spaltenbits des Worts */
static void simtraj(int rule, u64 word, int L, int T, const u64 *init, u64 *traj) {
    int nw = nwT(L, T);
    u64 a[MAXNW], b[MAXNW];
    memcpy(a, init, nw * sizeof(u64));
    for (int t = 0; t <= T; t++) {
        traj[t] = getbits(a, T, L);
        if (t < T) { stepN(rule, a, b, nw); memcpy(a, b, nw * sizeof(u64)); }
    }
    (void)word;
}
static void fill_random(u64 *x, int nw) { for (int i = 0; i < nw; i++) x[i] = rnd(); }
static void put_word(u64 *x, u64 word, int L, int T) { for (int i = 0; i < L; i++) setbit(x, T + i, (word >> i) & 1); }
static void clear_tail(u64 *x, int L, int T) { int W = L + 2 * T, nw = nwT(L, T); for (int i = W; i < nw * 64; i++) setbit(x, i, 0); }
/* periodische Muster: Index q in [0,30): Laenge 1..4, Inhalt */
static int pat_bit(int q, int k) {
    int len, val;
    if (q < 2) { len = 1; val = q; }
    else if (q < 6) { len = 2; val = q - 2; }
    else if (q < 14) { len = 3; val = q - 6; }
    else { len = 4; val = q - 14; }
    return (val >> (k % len)) & 1;
}
static u64 refute_stage(int rule, u64 word, int L, int T, int kind, int ncomp, u64 need) {
    int nw = nwT(L, T);
    if (nw > MAXNW) return need;
    u64 init[MAXNW], tr0[1024], tr[1024];
    if (T + 1 > 1024) return need;
    /* Referenz: zufaellig */
    fill_random(init, nw); put_word(init, word, L, T); clear_tail(init, L, T);
    simtraj(rule, word, L, T, init, tr0);
    if (kind == 0) {
        for (int j = 0; j < ncomp && need; j++) {
            fill_random(init, nw); put_word(init, word, L, T); clear_tail(init, L, T);
            simtraj(rule, word, L, T, init, tr);
            u64 d = 0; for (int t = 0; t <= T; t++) d |= tr[t] ^ tr0[t];
            need &= ~d;
        }
    } else {
        for (int ql = 0; ql < 30 && need; ql++) for (int qr = 0; qr < 30 && need; qr++) {
            memset(init, 0, sizeof(init));
            for (int k = 0; k < T; k++) { setbit(init, T - 1 - k, pat_bit(ql, k)); setbit(init, T + L + k, pat_bit(qr, k)); }
            put_word(init, word, L, T);
            simtraj(rule, word, L, T, init, tr);
            u64 d = 0; for (int t = 0; t <= T; t++) d |= tr[t] ^ tr0[t];
            need &= ~d;
        }
    }
    return need;
}
static void refute_mode(int L, u64 seed, int *rules, int nr) {
    printf("rule,L,words,unrefuted_words,unrefuted_pairs,stage1,stage2,stage3,stage4\n");
    for (int ri = 0; ri < nr; ri++) {
        int rule = rules[ri];
        rs = seed ^ (0x1234567ULL * (rule + 1));
        long unw = 0, unp = 0, st[5] = {0, 0, 0, 0, 0};
        int T1 = (64 - L) / 2; if (T1 < 8) T1 = 8;
        for (u64 w = 0; w < (1ULL << L); w++) {
            u64 need = lowmask(L);
            need = refute_stage(rule, w, L, T1, 0, 8, need);
            if (!need) { st[1]++; continue; }
            need = refute_stage(rule, w, L, 64, 0, 32, need);
            if (!need) { st[2]++; continue; }
            need = refute_stage(rule, w, L, 160, 1, 0, need);
            if (!need) { st[3]++; continue; }
            need = refute_stage(rule, w, L, 400, 0, 64, need);
            if (!need) { st[4]++; continue; }
            unw++; unp += __builtin_popcountll(need);
            char s[80]; wordstr(w, L, s);
            fprintf(stderr, "UNREFUTED rule=%d word=%s cols=", rule, s);
            for (int p = 0; p < L; p++) if ((need >> p) & 1) fprintf(stderr, "%d ", p);
            fprintf(stderr, "\n");
        }
        printf("%d,%d,%llu,%ld,%ld,%ld,%ld,%ld,%ld\n", rule, L, (unsigned long long)(1ULL << L), unw, unp, st[1], st[2], st[3], st[4]);
        fflush(stdout); fflush(stderr);
    }
}

/* ======================= table ======================= */
static void table_mode(int m, int pad, int maxsteps, int rule) {
    for (u64 w = 0; w < (1ULL << m); w++) {
        res3 r = analyze(rule, w, m, pad, maxsteps);
        u64 a = (r.status == 1) ? (r.alive >> pad) : 0;
        printf("%llu %llu %d\n", (unsigned long long)w, (unsigned long long)a, r.status);
    }
}

/* ======================= ring: Abteile ======================= */
static void ringstep(int rule, const unsigned char *x, unsigned char *y, int n) {
    for (int i = 0; i < n; i++) {
        int l = x[i == 0 ? n - 1 : i - 1], c = x[i], r = x[i == n - 1 ? 0 : i + 1];
        y[i] = (rule >> (4 * l + 2 * c + r)) & 1;
    }
}
static void mark_walls(const unsigned char *x, int n, int mw, const u64 *cm, unsigned char *wall) {
    memset(wall, 0, n);
    for (int s = 0; s < n; s++) {
        u64 w = 0;
        for (int k = 0; k < mw; k++) w |= (u64)x[(s + k) % n] << k;
        u64 a = cm[w];
        for (int k = 0; k < mw; k++) if ((a >> k) & 1) wall[(s + k) % n] = 1;
    }
}
static u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }
static void ring_mode(int rule, int n, u64 seed, int t0, int T1, int T2, int mw, int pad, int nverify, const char *tabfile) {
    /* Saat gemischt (frueher: seed*G + rule; dann waren Saaten verschobene Kopien derselben Folge) */
    rs = mix64(seed * 0x9E3779B97F4A7C15ULL + 0x632BE59BD9B4E019ULL) ^ mix64((u64)rule + 0x1234567ULL);
    u64 *cm = (u64 *)calloc(1ULL << mw, sizeof(u64));
    if (tabfile) { /* Tabelle: Zeilen "wortindex spaltenmaske" (Bit i = Zelle i), bewiesene Waende */
        FILE *f = fopen(tabfile, "r"); unsigned long long wi, am;
        if (!f) { fprintf(stderr, "no table\n"); exit(1); }
        while (fscanf(f, "%llu %llu", &wi, &am) == 2) if (wi < (1ULL << mw)) cm[wi] |= am;
        fclose(f);
    } else {
        for (u64 w = 0; w < (1ULL << mw); w++) { res3 r = analyze(rule, w, mw, pad, 100000); cm[w] = (r.status == 1) ? (r.alive >> pad) : 0; }
    }
    unsigned char *x = (unsigned char *)malloc(n), *y = (unsigned char *)malloc(n), *wall = (unsigned char *)malloc(n);
    for (int i = 0; i < n; i++) x[i] = rnd() & 1;
    mark_walls(x, n, mw, cm, wall);
    int w0cnt = 0; for (int i = 0; i < n; i++) w0cnt += wall[i];
    for (int t = 0; t < t0; t++) { ringstep(rule, x, y, n); memcpy(x, y, n); }
    int Ttot = T1 + T2;
    unsigned char *hist = (unsigned char *)malloc((size_t)(Ttot + 1) * n);
    memcpy(hist, x, n);
    for (int t = 1; t <= Ttot; t++) { ringstep(rule, hist + (size_t)(t - 1) * n, hist + (size_t)t * n, n); }
    mark_walls(x, n, mw, cm, wall);
    int nwall = 0; for (int i = 0; i < n; i++) nwall += wall[i];
    printf("S rule=%d seed=%llu n=%d mw=%d walls_t0=%d walls0=%d\n", rule, (unsigned long long)seed, n, mw, nwall, w0cnt);
    if (nwall == 0) { printf("NOWALLS\n"); return; }
    int first = 0; while (!wall[first]) first++;
    /* Abteile: maximale Laeufe von Nicht-Wand-Zellen */
    int i = 0, nver = 0, nmis = 0;
    while (i < n) {
        int a = (first + i) % n;
        if (wall[a]) { i++; continue; }
        int s = 0; while (i + s < n && !wall[(first + i + s) % n]) s++;
        /* Abteil: Innenzellen a..a+s-1 (zyklisch), Waende a-1 und a+s */
        int segl = s + 2;
        /* Periode des Segments (Waende + Inneres) im Fenster [T1, T1+T2) */
        int per = -1;
        for (int P = 1; P <= T2 / 2 && per < 0; P++) {
            int ok = 1;
            for (int t = T1; t + P < T1 + T2 && ok; t++) {
                const unsigned char *u = hist + (size_t)t * n, *v = hist + (size_t)(t + P) * n;
                for (int k = 0; k < segl; k++) { int c = (a - 1 + k + n) % n; if (u[c] != v[c]) { ok = 0; break; } }
            }
            if (ok) per = P;
        }
        /* Periode nur des Inneren */
        int peri = -1;
        for (int P = 1; P <= T2 / 2 && peri < 0; P++) {
            int ok = 1;
            for (int t = T1; t + P < T1 + T2 && ok; t++) {
                const unsigned char *u = hist + (size_t)t * n, *v = hist + (size_t)(t + P) * n;
                for (int k = 0; k < s; k++) { int c = (a + k) % n; if (u[c] != v[c]) { ok = 0; break; } }
            }
            if (ok) peri = P;
        }
        /* Perioden der beiden Waende */
        int pw[2] = {-1, -1};
        for (int side = 0; side < 2; side++) {
            int c = side == 0 ? (a - 1 + n) % n : (a + s) % n;
            for (int P = 1; P <= T2 / 2 && pw[side] < 0; P++) {
                int ok = 1;
                for (int t = T1; t + P < T1 + T2; t++) if (hist[(size_t)t * n + c] != hist[(size_t)(t + P) * n + c]) { ok = 0; break; }
                if (ok) pw[side] = P;
            }
        }
        /* eingefroren seit t0? */
        int frozen = 1;
        for (int t = 1; t <= Ttot && frozen; t++) for (int k = 0; k < s; k++) { int c = (a + k) % n; if (hist[(size_t)t * n + c] != hist[c]) { frozen = 0; break; } }
        /* Innenzustand bei t0 (bis 64 Zellen) */
        u64 st = 0; for (int k = 0; k < s && k < 64; k++) st |= (u64)hist[(a + k) % n] << k;
        printf("C %d %d %d %llu %d %d %d\n", s, per, frozen, (unsigned long long)st, peri, pw[0], pw[1]);
        /* Pruefung: aussen alles zufaellig neu, Segment muss gleich bleiben */
        if (nver < nverify) {
            unsigned char *z = (unsigned char *)malloc(n), *z2 = (unsigned char *)malloc(n);
            int lo = a - 1 - (mw - 1), hi = a + s + (mw - 1); /* zertifizierter Bereich */
            if (hi - lo + 1 < n) {
                for (int c = 0; c < n; c++) z[c] = rnd() & 1;
                for (int c = lo; c <= hi; c++) z[(c + 2 * n) % n] = hist[(c + 2 * n) % n];
                int mis = 0;
                for (int t = 0; t <= Ttot; t++) {
                    for (int k = 0; k < segl; k++) { int c = (a - 1 + k + n) % n; if (z[c] != hist[(size_t)t * n + c]) { mis = 1; break; } }
                    if (mis) break;
                    ringstep(rule, z, z2, n); memcpy(z, z2, n);
                }
                nver++; nmis += mis;
            }
            free(z); free(z2);
        }
        i += s;
    }
    printf("V %d %d\n", nver, nmis);
    free(hist); free(x); free(y); free(wall); free(cm);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage\n"); return 1; }
    const char *mode = argv[1];
    int rules[256], nr = 0;
    if (!strcmp(mode, "search")) {
        int Lfull = atoi(argv[2]), pad = atoi(argv[3]), maxst = atoi(argv[4]);
        for (int i = 5; i < argc; i++) rules[nr++] = atoi(argv[i]);
        search_mode(Lfull, pad, maxst, rules, nr);
    } else if (!strcmp(mode, "single")) {
        int L = atoi(argv[2]), pad = atoi(argv[3]), maxst = atoi(argv[4]);
        for (int i = 5; i < argc; i++) rules[nr++] = atoi(argv[i]);
        single_mode(L, pad, maxst, rules, nr);
    } else if (!strcmp(mode, "exact")) {
        int mmax = atoi(argv[2]), T = atoi(argv[3]);
        for (int i = 4; i < argc; i++) rules[nr++] = atoi(argv[i]);
        exact_mode(mmax, T, rules, nr);
    } else if (!strcmp(mode, "prove")) {
        int mmax = atoi(argv[2]), T = atoi(argv[3]);
        for (int i = 4; i < argc; i++) rules[nr++] = atoi(argv[i]);
        prove_mode(mmax, T, rules, nr);
    } else if (!strcmp(mode, "refute")) {
        int L = atoi(argv[2]); u64 seed = strtoull(argv[3], 0, 10);
        for (int i = 4; i < argc; i++) rules[nr++] = atoi(argv[i]);
        refute_mode(L, seed, rules, nr);
    } else if (!strcmp(mode, "table")) {
        table_mode(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]), atoi(argv[5]));
    } else if (!strcmp(mode, "ring")) {
        ring_mode(atoi(argv[2]), atoi(argv[3]), strtoull(argv[4], 0, 10), atoi(argv[5]), atoi(argv[6]), atoi(argv[7]),
                  atoi(argv[8]), atoi(argv[9]), atoi(argv[10]), argc > 11 ? argv[11] : NULL);
    } else { fprintf(stderr, "unknown mode\n"); return 1; }
    return 0;
}

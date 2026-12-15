/* Pruefer: Beweis, dass (Wort w, Spalte p) eine Wand ist (Kurkas 1-blockierendes Wort, Radius 1).
   Eigene Implementierung (nicht walls.c).

   Verfahren: Mengen-Simulation eines gepolsterten Segments mit beliebiger Randeingabe.
   Segment = r Zellen links + w + r Zellen rechts, Breite W = m + 2r.
   S_0 = alle Segmentzustaende mit w in der Mitte (Polster beliebig).
   S_{t+1} = { G(s, a, b) : s in S_t, a,b in {0,1} },  G = ein ECA-Schritt des Segments mit
             den Randwerten a (links) und b (rechts) als beliebiger Eingabe.
   Korrektheit: Fuer jede Konfiguration x mit w an [0,m) liegt die Einschraenkung von F^t(x)
   auf das Segment in S_t (Induktion; die echten Randwerte sind eine der Wahlen a,b).
   Ist Spalte p auf jedem S_t konstant, ist (w,p) eine Wand.
   Abbruch fuer alle Zeiten: Step ist monoton (A subset B => Step(A) subset Step(B)).
   Gilt S_t subset S_j fuer ein j<t, dann S_{t+k} subset S_{j+k} fuer alle k, also liegt
   jedes spaetere S_T in einem S_T' mit j <= T' < t; dort ist die Spalte konstant.
   Unvollstaendig: Wenn die Spalte auf S_t nicht konstant ist, beweist das nichts (naechstes r).

   Aufruf: wallprove RULE WORD COL RMAX TMAX
   Ausgabe: PROVEN r=.. t_stop=.. j=.. colseq=..  oder  FAILED ... */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int RULE;
static unsigned char g[8]; /* g[v] mit v = links + 2*mitte + 4*rechts */

static inline uint32_t stepseg(uint32_t s, int W, int a, int b){
  /* ext: bit0 = a (links von Zelle 0), bits 1..W = s, bit W+1 = b */
  uint64_t ext=((uint64_t)b<<(W+1))|((uint64_t)s<<1)|(uint64_t)a;
  uint32_t out=0;
  for(int i=0;i<W;i++){ int v=(ext>>i)&7; out|=(uint32_t)g[v]<<i; }
  return out;
}

int main(int argc,char**argv){
  RULE=atoi(argv[1]); const char*w=argv[2]; int p=atoi(argv[3]); int RMAX=atoi(argv[4]); int TMAX=atoi(argv[5]);
  for(int v=0;v<8;v++){ int l=v&1, c=(v>>1)&1, r=(v>>2)&1; g[v]=(RULE>>(4*l+2*c+r))&1; }
  int m=strlen(w);
  for(int r=0;r<=RMAX;r++){
    int W=m+2*r; if(W>22){ printf("FAILED rule=%d word=%s col=%d: padding exceeded\n",RULE,w,p); return 0; }
    size_t NS=(size_t)1<<W; size_t NWd=(NS+63)/64;
    uint64_t **hist=malloc(sizeof(uint64_t*)*(TMAX+2));
    uint64_t *cur=calloc(NWd,8);
    /* S_0 */
    uint32_t wbits=0; for(int i=0;i<m;i++) if(w[i]=='1') wbits|=1u<<(r+i);
    for(uint32_t pad=0;pad<(1u<<(2*r));pad++){
      uint32_t s=wbits;
      for(int i=0;i<r;i++) if((pad>>i)&1) s|=1u<<i;              /* linke Polsterzellen 0..r-1 */
      for(int i=0;i<r;i++) if((pad>>(r+i))&1) s|=1u<<(r+m+i);    /* rechte Polsterzellen */
      cur[s>>6]|=1ULL<<(s&63);
    }
    int colbit=r+p;
    char *colseq=malloc(TMAX+2); int ok=1; int tstop=-1, jstop=-1;
    for(int t=0;t<=TMAX;t++){
      /* Spalte konstant? */
      int seen0=0, seen1=0; size_t cnt=0;
      for(size_t k=0;k<NWd;k++){ uint64_t x=cur[k]; while(x){ int b=__builtin_ctzll(x); x&=x-1; uint32_t s=(uint32_t)(k*64+b); cnt++; if((s>>colbit)&1) seen1=1; else seen0=1; } }
      if(seen0&&seen1){ ok=0; tstop=t; break; }
      colseq[t]=seen1?'1':'0';
      /* Enthaltensein in frueherem S_j */
      for(int j=0;j<t;j++){
        uint64_t *h=hist[j]; int sub=1;
        for(size_t k=0;k<NWd;k++) if(cur[k]&~h[k]){ sub=0; break; }
        if(sub){ jstop=j; tstop=t; break; }
      }
      hist[t]=cur;
      if(jstop>=0) break;
      /* naechster Schritt */
      uint64_t *nx=calloc(NWd,8);
      for(size_t k=0;k<NWd;k++){ uint64_t x=cur[k]; while(x){ int b=__builtin_ctzll(x); x&=x-1; uint32_t s=(uint32_t)(k*64+b);
        for(int a=0;a<2;a++) for(int bb=0;bb<2;bb++){ uint32_t y=stepseg(s,W,a,bb); nx[y>>6]|=1ULL<<(y&63); } } }
      cur=nx;
      if(t==TMAX){ ok=0; tstop=-2; }
    }
    if(ok && jstop>=0){
      colseq[tstop]=0;
      /* Spaltenfolge fuer alle Zeiten: v_T = v_{T-(t-j)} fuer T>=t */
      int d=tstop-jstop; char seq[256]; int Lq=0;
      for(int T=0;T<120 && Lq<255;T++){ int TT=T; while(TT>=tstop) TT-=d; seq[Lq++]=colseq[TT]; }
      seq[Lq]=0;
      /* kleinste Periode q der Spaltenfolge ab jstop (q teilt d) */
      int per=-1; for(int q=1;q<=d;q++){ if(d%q) continue; int good=1; for(int T=jstop;T<jstop+d && T+q<Lq;T++) if(seq[T]!=seq[T+q]){ good=0; break; } if(good){ per=q; break; } }
      printf("PROVEN rule=%d word=%s col=%d r=%d W=%d t_stop=%d contained_in_S_%d colperiod=%d colseq=%.*s\n",RULE,w,p,r,W,tstop,jstop,per,40,seq);
      return 0;
    }
    for(int t=0;t<=TMAX;t++){ /* aufraeumen */ }
    free(colseq);
  }
  printf("FAILED rule=%d word=%s col=%d up to r=%d\n",RULE,w,p,RMAX);
  return 0;
}

/* Pruefer: exakte Widerlegung von Wandkandidaten (Wort w, Spalte p) fuer eine ECA-Regel.
   Eigene Implementierung (nicht walls.c).

   Prinzip: Jede Ringkonfiguration der Groesse N ist eine (N-periodische) Konfiguration auf Z.
   Fuer ein Wort w der Laenge L an den Stellen [P0, P0+L) werden eine Referenz-Ergaenzung und
   Angriffs-Ergaenzungen (Templates) auf demselben Ring simuliert. Unterscheidet sich die Bahn
   von Spalte p zu irgendeiner Zeit t <= T, ist (w,p) exakt widerlegt: Zeugenpaar = (Referenz, Template).

   Bit-Slicing: 64 Woerter je Durchlauf (Bahn k = Wort k), alle mit derselben Ergaenzung.

   Aufruf:
     refute_bs RULE L MODE SEED [infile] [outfile]
   MODE: R = Zufalls- und periodische Ergaenzungen (Stufe 1)
         W = Wellenangriffe fuer Regel 37 (Stufe 2)
   infile: Liste "wortbits spaltenmaske" der noch offenen Paare (fehlt: alle Woerter, alle Spalten)
   outfile: offene Paare nach diesem Lauf
   stdout: Zusammenfassung; Zeugen (Template-ID, Zeit) fuer die ersten Paare je Template.
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
static int RULE;
static int NT; static int TT; /* Ringgroesse, Horizont */

static int MT[8], NMT;
static inline u64 rulef(u64 l, u64 c, u64 r){
  u64 out=0;
  for(int q=0;q<NMT;q++){ int k=MT[q];
    u64 a=(k&4)?l:~l, b=(k&2)?c:~c, d=(k&1)?r:~r;
    out|=a&b&d;
  }
  return out;
}
static void stepring(const u64*a,u64*b,int N){
  b[0]=rulef(a[N-1],a[0],a[1]);
  for(int i=1;i<N-1;i++) b[i]=rulef(a[i-1],a[i],a[i+1]);
  b[N-1]=rulef(a[N-2],a[N-1],a[0]);
}

/* splitmix64 */
static u64 sm_state;
static u64 sm(void){ u64 z=(sm_state+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }

typedef struct { int N; int T; int P0; unsigned char *bits; char desc[160]; } Tpl;

/* Woerter/Masken */
static int L;
static u64 *words; static u64 *masks; static long nw;   /* masks: offene Spalten (bit p) */
static int *wit_tpl; static int *wit_t;                  /* je (wort, spalte) */

static void run_batch(long *idx, int nb, Tpl *ref, Tpl *tpls, int ntpl, long *count_by_tpl){
  /* idx: nb Wortindizes (nb<=64). Referenz und Templates muessen dasselbe N und P0 haben */
  int N=ref->N, T=ref->T, P0=ref->P0;
  u64 *a=malloc(sizeof(u64)*N), *b=malloc(sizeof(u64)*N);
  u64 *reftr=malloc(sizeof(u64)*(size_t)(T+1)*L);
  u64 lanes=(nb==64)?~0ULL:((1ULL<<nb)-1);
  /* Spaltenmasken je Bahn -> offene Bahnen je Spalte */
  u64 open[64]; for(int p=0;p<L;p++){ open[p]=0; for(int k=0;k<nb;k++) if((masks[idx[k]]>>p)&1) open[p]|=1ULL<<k; }
  /* Referenz */
  for(int i=0;i<N;i++) a[i]= ref->bits[i]?~0ULL:0ULL;
  for(int p=0;p<L;p++){ u64 v=0; for(int k=0;k<nb;k++) if((words[idx[k]]>>p)&1) v|=1ULL<<k; a[P0+p]=v; }
  for(int t=0;t<=T;t++){ for(int p=0;p<L;p++) reftr[(size_t)t*L+p]=a[P0+p]; if(t<T){ stepring(a,b,N); u64*tmp=a;a=b;b=tmp; } }
  for(int j=0;j<ntpl;j++){
    u64 anyopen=0; for(int p=0;p<L;p++) anyopen|=open[p]; if(!(anyopen&lanes)) break;
    Tpl *tp=&tpls[j]; if(tp->N!=N||tp->P0!=P0||tp->T!=T){ fprintf(stderr,"tpl mismatch\n"); exit(1); }
    for(int i=0;i<N;i++) a[i]= tp->bits[i]?~0ULL:0ULL;
    for(int p=0;p<L;p++){ u64 v=0; for(int k=0;k<nb;k++) if((words[idx[k]]>>p)&1) v|=1ULL<<k; a[P0+p]=v; }
    for(int t=0;t<=T;t++){
      u64 still=0;
      for(int p=0;p<L;p++){
        u64 d=(a[P0+p]^reftr[(size_t)t*L+p])&open[p]&lanes;
        if(d){
          for(int k=0;k<nb;k++) if((d>>k)&1){ long w=idx[k]; masks[w]&=~(1ULL<<p); wit_tpl[w*L+p]=j; wit_t[w*L+p]=t; count_by_tpl[j]++; }
          open[p]&=~d;
        }
        still|=open[p];
      }
      if(!(still&lanes)) break;
      if(t<T){ stepring(a,b,N); u64*tmp=a;a=b;b=tmp; }
    }
  }
  free(a); free(b); free(reftr);
}

static Tpl mk(int N,int T,int P0){ Tpl t; t.N=N; t.T=T; t.P0=P0; t.bits=calloc(N,1); t.desc[0]=0; return t; }

int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage\n"); return 1; }
  RULE=atoi(argv[1]); NMT=0; for(int k=0;k<8;k++) if((RULE>>k)&1) MT[NMT++]=k;
  L=atoi(argv[2]); char mode=argv[3][0]; u64 seed=strtoull(argv[4],0,10);
  const char *inf=(argc>5)?argv[5]:NULL; const char *outf=(argc>6)?argv[6]:NULL;
  sm_state=seed*0x12345ULL+77;
  /* Woerter laden */
  if(inf && strcmp(inf,"-")){
    FILE*f=fopen(inf,"r"); long cap=1024; words=malloc(8*cap); masks=malloc(8*cap); nw=0;
    unsigned long long w,m; while(fscanf(f,"%llu %llu",&w,&m)==2){ if(nw==cap){cap*=2; words=realloc(words,8*cap); masks=realloc(masks,8*cap);} words[nw]=w; masks[nw]=m; nw++; }
    fclose(f);
  } else {
    nw=1L<<L; words=malloc(8*nw); masks=malloc(8*nw);
    for(long w=0;w<nw;w++){ words[w]=w; masks[w]=(L==64)?~0ULL:((1ULL<<L)-1); }
  }
  wit_tpl=malloc(sizeof(int)*nw*L); wit_t=malloc(sizeof(int)*nw*L);
  for(long i=0;i<nw*L;i++){ wit_tpl[i]=-1; wit_t[i]=-1; }
  long open0=0; for(long w=0;w<nw;w++) open0+=__builtin_popcountll(masks[w]);

  /* Templates bauen */
  int ntpl=0; Tpl *tpls=NULL; Tpl ref;
  if(mode=='R'){
    /* Ring: Wort in der Mitte, Zufall/periodisch aussen */
    int N=L+2*96, T=400, P0=96;
    ref=mk(N,T,P0); /* Referenz: alles 0 */
    int cap=1400; tpls=malloc(sizeof(Tpl)*cap);
    for(int r=0;r<32;r++){
      Tpl t=mk(N,T,P0); for(int i=0;i<N;i++) if(i<P0||i>=P0+L) t.bits[i]=sm()&1; snprintf(t.desc,sizeof t.desc,"random-a seed=%llu #%d",(unsigned long long)seed,r); tpls[ntpl++]=t;
    }
    /* periodische Ergaenzungen, links und rechts unabhaengig, Periode 1..4 */
    for(int pl=1;pl<=4;pl++) for(int ul=0;ul<(1<<pl);ul++) for(int pr=1;pr<=4;pr++) for(int ur=0;ur<(1<<pr);ur++){
      if(ntpl>=cap) break;
      Tpl t=mk(N,T,P0);
      for(int i=0;i<P0;i++){ int d=P0-1-i; t.bits[i]=(ul>>(d%pl))&1; }
      for(int i=P0+L;i<N;i++){ int d=i-(P0+L); t.bits[i]=(ur>>(d%pr))&1; }
      snprintf(t.desc,sizeof t.desc,"periodic left p=%d u=%d right p=%d u=%d",pl,ul,pr,ur);
      tpls[ntpl++]=t;
    }
    for(int r=0;r<300 && ntpl<cap;r++){
      Tpl t=mk(N,T,P0); for(int i=0;i<N;i++) if(i<P0||i>=P0+L) t.bits[i]=sm()&1; snprintf(t.desc,sizeof t.desc,"random seed=%llu #%d",(unsigned long long)seed,r); tpls[ntpl++]=t;
    }
  } else if(mode=='r'){
    int N=L+2*96, T=400, P0=96;
    ref=mk(N,T,P0);
    int cap=24; tpls=malloc(sizeof(Tpl)*cap);
    for(int r=0;r<cap;r++){
      Tpl t=mk(N,T,P0); for(int i=0;i<N;i++) if(i<P0||i>=P0+L) t.bits[i]=sm()&1; snprintf(t.desc,sizeof t.desc,"random-lite seed=%llu #%d",(unsigned long long)seed,r); tpls[ntpl++]=t;
    }
  } else if(mode=='W'){
    /* Wellenangriffe fuer Regel 37: Wellenmuster links (laeuft nach rechts) und/oder gespiegelt rechts */
    const char *pats[]={"###.#.#.....#...####.","##....####.","#.#.#.....#....##"};
    int npat=3; int Lw=252; int G=8; int N=Lw+G+L+G+Lw+16; int T=1200; int P0=Lw+G;
    ref=mk(N,T,P0);
    int cap=20000; tpls=malloc(sizeof(Tpl)*cap);
    for(int fill=0;fill<2;fill++) for(int pi=0;pi<npat;pi++){
      int pl=strlen(pats[pi]);
      for(int side=0;side<3;side++) for(int rot=0;rot<pl;rot++) for(int g=0;g<G;g++){
        if(ntpl>=cap) break;
        Tpl t=mk(N,T,P0); for(int i=0;i<N;i++) t.bits[i]=fill;
        if(side==0||side==2){ /* linke Welle endet bei P0-g */
          int end=P0-g; int start=end-Lw; if(start<0) start=0;
          for(int i=start;i<end;i++){ int j=(i-start+rot)%pl; t.bits[i]=(pats[pi][j]=='#'); }
        }
        if(side==1||side==2){ /* rechte Welle (gespiegelt) beginnt bei P0+L+g */
          int st=P0+L+g; int en=st+Lw; if(en>N) en=N;
          for(int i=st;i<en;i++){ int j=(en-1-i+rot)%pl; t.bits[i]=(pats[pi][j]=='#'); }
        }
        snprintf(t.desc,sizeof t.desc,"wave pat=%s side=%s rot=%d gap=%d fill=%d Lw=%d N=%d P0=%d",pats[pi],side==0?"left":side==1?"right":"both",rot,g,fill,Lw,N,P0);
        tpls[ntpl++]=t;
      }
    }
  }
  long *count_by_tpl=calloc(ntpl,sizeof(long));
  /* Batches aus offenen Woertern */
  long *idx=malloc(sizeof(long)*64); int nb=0; long done=0;
  for(long w=0;w<nw;w++){
    if(!masks[w]) continue;
    idx[nb++]=w;
    if(nb==64){ run_batch(idx,nb,&ref,tpls,ntpl,count_by_tpl); nb=0; done+=64; }
  }
  if(nb) run_batch(idx,nb,&ref,tpls,ntpl,count_by_tpl);
  long open1=0, openw=0; for(long w=0;w<nw;w++){ open1+=__builtin_popcountll(masks[w]); if(masks[w]) openw++; }
  printf("rule=%d L=%d mode=%c seed=%llu words=%ld open_pairs_before=%ld open_pairs_after=%ld open_words_after=%ld templates=%d N=%d T=%d\n",
         RULE,L,mode,(unsigned long long)seed,nw,open0,open1,openw,ntpl,ref.N,ref.T);
  /* Template-Statistik (nur benutzte) */
  int shown=0; for(int j=0;j<ntpl && shown<15;j++) if(count_by_tpl[j]){ printf("  tpl %d refuted %ld pairs: %s\n",j,count_by_tpl[j],tpls[j].desc); shown++; }
  if(outf){ FILE*f=fopen(outf,"w"); for(long w=0;w<nw;w++) if(masks[w]) fprintf(f,"%llu %llu\n",(unsigned long long)words[w],(unsigned long long)masks[w]); fclose(f); }
  /* benutzte Templates als Bitstrings (Referenz = id -1) */
  if(outf){ char fn[512]; snprintf(fn,sizeof fn,"%s.tpl",outf); FILE*f=fopen(fn,"w");
    fprintf(f,"-1 %d %d %d ",ref.N,ref.T,ref.P0); for(int i=0;i<ref.N;i++) fputc(ref.bits[i]?'1':'0',f); fprintf(f," reference\n");
    for(int j=0;j<ntpl;j++) if(count_by_tpl[j]){ fprintf(f,"%d %d %d %d ",j,tpls[j].N,tpls[j].T,tpls[j].P0); for(int i=0;i<tpls[j].N;i++) fputc(tpls[j].bits[i]?'1':'0',f); fprintf(f," %s\n",tpls[j].desc); }
    fclose(f); }
  /* Zeugen-Datei: wort spalte tpl t (nur fuer in diesem Lauf widerlegte) */
  if(outf){ char fn[512]; snprintf(fn,sizeof fn,"%s.witness",outf); FILE*f=fopen(fn,"w");
    for(long w=0;w<nw;w++) for(int p=0;p<L;p++) if(wit_tpl[w*L+p]>=0) fprintf(f,"%llu %d %d %d\n",(unsigned long long)words[w],p,wit_tpl[w*L+p],wit_t[w*L+p]);
    fclose(f); }
  return 0;
}

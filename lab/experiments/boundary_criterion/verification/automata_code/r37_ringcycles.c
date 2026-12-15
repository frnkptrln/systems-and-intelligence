/* Pruefer: Regel 37 auf Ringen der Groesse N, alle 2^N Zustaende.
   Findet alle Zyklen des Funktionsgraphen und markiert "bewegte" Zyklen:
   Zyklen, die einen Zustand x und eine echte Verschiebung sigma^s(x) != x enthalten.
   Ausgabe je N: Zahl der Zyklen, Zahl bewegter Zyklen, Beispiele (Periode, Shift-Zeit, Shift).
   Eigene Implementierung des Pruefers (nicht walls.c).
   Aufruf: r37_ringcycles RULE NMIN NMAX MAXEX */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int RULE;
static inline uint32_t rotl1(uint32_t x, int N){ uint32_t m=(N==32)?0xffffffffu:((1u<<N)-1); return ((x<<1)|(x>>(N-1)))&m; }
static inline uint32_t rotr1(uint32_t x, int N){ uint32_t m=(N==32)?0xffffffffu:((1u<<N)-1); return ((x>>1)|(x<<(N-1)))&m; }
/* bit i = Zelle i; linker Nachbar von i ist i-1, rechter i+1 (zyklisch) */
static inline uint32_t stepF(uint32_t x, int N){
  uint32_t m=(N==32)?0xffffffffu:((1u<<N)-1);
  uint32_t L=rotl1(x,N); /* L bit i = x_{i-1} */
  uint32_t R=rotr1(x,N); /* R bit i = x_{i+1} */
  uint32_t out=0;
  for(int k=0;k<8;k++) if((RULE>>k)&1){
    uint32_t a=(k&4)?L:~L, b=(k&2)?x:~x, c=(k&1)?R:~R;
    out|=a&b&c;
  }
  return out&m;
}
static uint32_t rot(uint32_t x,int s,int N){ for(int i=0;i<s;i++) x=rotl1(x,N); return x; }
static void pr(uint32_t x,int N){ for(int i=0;i<N;i++) putchar(((x>>i)&1)?'#':'.'); }

int main(int argc,char**argv){
  RULE=atoi(argv[1]); int nmin=atoi(argv[2]), nmax=atoi(argv[3]); int maxex=atoi(argv[4]);
  for(int N=nmin;N<=nmax;N++){
    uint32_t S=1u<<N;
    uint32_t *nx=malloc(sizeof(uint32_t)*S);
    int32_t *cid=malloc(sizeof(int32_t)*S); /* -1 unbesucht, -2 in Bearbeitung, >=0 Zyklus-ID oder -3 transient */
    for(uint32_t x=0;x<S;x++){ nx[x]=stepF(x,N); cid[x]=-1; }
    /* Zyklen finden: Pfad verfolgen */
    uint32_t *path=malloc(sizeof(uint32_t)*S);
    int ncyc=0;
    uint32_t *cycrep=malloc(sizeof(uint32_t)*S); uint32_t *cyclen=malloc(sizeof(uint32_t)*S);
    for(uint32_t s0=0;s0<S;s0++){
      if(cid[s0]!=-1) continue;
      uint32_t len=0; uint32_t x=s0;
      while(cid[x]==-1){ cid[x]=-2; path[len++]=x; x=nx[x]; }
      if(cid[x]==-2){ /* neuer Zyklus ab x */
        uint32_t L=0; uint32_t y=x; do{ cid[y]=ncyc; y=nx[y]; L++; }while(y!=x);
        cycrep[ncyc]=x; cyclen[ncyc]=L; ncyc++;
      }
      for(uint32_t i=0;i<len;i++) if(cid[path[i]]==-2) cid[path[i]]=-3;
    }
    int nmov=0, ex=0;
    for(int c=0;c<ncyc;c++){
      uint32_t x=cycrep[c];
      int moving=0, sbest=0;
      for(int s=1;s<N;s++){ uint32_t y=rot(x,s,N); if(y!=x && cid[y]==c){ moving=1; sbest=s; break; } }
      if(moving){
        nmov++;
        if(ex<maxex){
          /* Zeit q bis sigma^s(x) */
          uint32_t y=x; int q=0; uint32_t tgt=rot(x,sbest,N);
          do{ y=nx[y]; q++; }while(y!=tgt && q<(int)cyclen[c]+2);
          printf("N=%d cyc=%d P=%u shift s=%d after q=%d : ",N,c,cyclen[c],sbest,q); pr(x,N); printf("\n");
          ex++;
        }
      }
    }
    printf("N=%d cycles=%d moving=%d\n",N,ncyc,nmov); fflush(stdout);
    free(nx); free(cid); free(path); free(cycrep); free(cyclen);
  }
  return 0;
}

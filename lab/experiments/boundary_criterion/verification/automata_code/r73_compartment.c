/* Pruefer: Regel 73 (oder andere), abgeschottetes Abteil aus s Zellen mit festen Randwerten
   (links BL, rechts BR), alle 2^s Anfangszustaende. Direkte Pfadverfolgung (kein Quadrieren).
   Ausgabe je s: Zahl der Zyklen, max. Periode, Zustaende auf Zyklen, Becken-Entropie (bit,
   Gleichverteilung der Anfangszustaende), Anteil des groessten Beckens.
   Aufruf: r73_compartment RULE SMIN SMAX BL BR */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

int main(int argc,char**argv){
  int rule=atoi(argv[1]), smin=atoi(argv[2]), smax=atoi(argv[3]), BL=atoi(argv[4]), BR=atoi(argv[5]);
  printf("s,cycles,log2_cycles,max_period,states_on_cycles,basin_entropy_bits,largest_basin_share\n");
  for(int s=smin;s<=smax;s++){
    uint32_t S=1u<<s;
    uint32_t *nx=malloc(4*(size_t)S);
    for(uint32_t x=0;x<S;x++){
      uint32_t y=0;
      for(int i=0;i<s;i++){
        int l=(i==0)?BL:((x>>(i-1))&1);
        int c=(x>>i)&1;
        int r=(i==s-1)?BR:((x>>(i+1))&1);
        y|=(uint32_t)((rule>>(4*l+2*c+r))&1)<<i;   /* Wolfram: Bit 4*links+2*mitte+rechts */
      }
      nx[x]=y;
    }
    int32_t *lab=malloc(4*(size_t)S); for(uint32_t x=0;x<S;x++) lab[x]=-1; /* -1 neu, -2 auf Pfad, >=0 Attraktor-ID */
    uint32_t *path=malloc(4*(size_t)S);
    int ncyc=0; uint32_t *clen=malloc(4*(size_t)S);
    for(uint32_t x0=0;x0<S;x0++){
      if(lab[x0]>=0) continue;
      uint32_t n=0, x=x0;
      while(lab[x]==-1){ lab[x]=-2; path[n++]=x; x=nx[x]; }
      int id;
      if(lab[x]==-2){ /* neuer Zyklus */
        id=ncyc++; uint32_t L=0, y=x; do{ L++; y=nx[y]; }while(y!=x); clen[id]=L;
      } else id=lab[x];
      for(uint32_t i=0;i<n;i++) lab[path[i]]=id;
    }
    uint64_t *basin=calloc(ncyc,8); for(uint32_t x=0;x<S;x++) basin[lab[x]]++;
    uint32_t maxp=0; uint64_t oncyc=0; double H=0; uint64_t bmax=0;
    for(int c=0;c<ncyc;c++){ if(clen[c]>maxp) maxp=clen[c]; oncyc+=clen[c]; double p=(double)basin[c]/S; H-=p*log2(p); if(basin[c]>bmax) bmax=basin[c]; }
    printf("%d,%d,%.4f,%u,%llu,%.4f,%.4f\n",s,ncyc,log2((double)ncyc),maxp,(unsigned long long)oncyc,H,(double)bmax/S);
    fflush(stdout);
    free(nx); free(lab); free(path); free(clen); free(basin);
  }
  return 0;
}

/* Pruefer: unbedingtes I(B1_{t+k};B2_t) unter u (Def. 1 der Theorie) neben F; n m eps K out: double[88][ng][K][2]
   Vorwaertsrechnung: Start B1=b,B2=d, Rest gleichverteilt; zugleich zweiter Rechenweg fuer F (gegen pruef.c). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "rep.h"
static int n,N;
static int step(int rule,int x){int y=0;for(int i=0;i<n;i++){int l=x>>((i+n-1)%n)&1,c=x>>i&1,r=x>>((i+1)%n)&1;y|=(rule>>(4*l+2*c+r)&1)<<i;}return y;}
int main(int c,char**v){n=atoi(v[1]);int m=atoi(v[2]);double e=atof(v[3]);int K=atoi(v[4]);N=1<<n;int M=1<<m,ng=n-2*m+1;FILE*f=fopen(v[5],"wb");
 int*Fm=malloc(N*4);double*p=malloc(N*8),*q=malloc(N*8);static double J[16][32][8][8][8];
 for(int R=0;R<88;R++){for(int x=0;x<N;x++)Fm[x]=step(REP[R],x);
  for(int g=0;g<ng;g++){for(int b=0;b<M;b++)for(int d=0;d<M;d++){for(int x=0;x<N;x++)p[x]=((x&(M-1))==b&&(x>>(m+g)&(M-1))==d)?(double)M*M/N:0;
    for(int k=0;k<K;k++){memset(q,0,N*8);for(int x=0;x<N;x++)q[Fm[x]]+=p[x];
      for(int h=1;h<N;h<<=1)for(int i=0;i<N;i+=2*h)for(int j=i;j<i+h;j++){double a=q[j],z=q[j+h];q[j]=(1-e)*a+e*z;q[j+h]=e*a+(1-e)*z;}
      double*t=p;p=q;q=t;for(int s=0;s<M;s++)J[g][k][b][d][s]=0;for(int x=0;x<N;x++)J[g][k][b][d][x&(M-1)]+=p[x];}}
   for(int k=0;k<K;k++){double I=0,Fk=0,pc[8]={0},pd[8][8]={{0}},pb[8][8]={{0}};
    for(int b=0;b<M;b++)for(int d=0;d<M;d++)for(int s=0;s<M;s++){double t=J[g][k][b][d][s];pc[s]+=t/M/M;pd[d][s]+=t/M;pb[b][s]+=t/M;}
    for(int d=0;d<M;d++)for(int s=0;s<M;s++){if(pd[d][s]>0)I+=pd[d][s]/M*log2(pd[d][s]/pc[s]);for(int b=0;b<M;b++){double t=J[g][k][b][d][s];if(t>0)Fk+=t/M/M*log2(t/pb[b][s]);}}
    double o[2]={I,Fk};fwrite(o,8,2,f);}}}
 fclose(f);}

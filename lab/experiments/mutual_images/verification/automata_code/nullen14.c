/* Pruefer: Nulltest. eps als Restklasse mod p=2^61-1: eps=1/4 und zwei Zufallswerte. ungleich mod p => ungleich.
   Ausgabe je (Klasse,m,g,k): Bits: G nicht null, F(u) nicht null, je Modus. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
#define P ((1ULL<<61)-1)
static u64 mul(u64 a,u64 b){u128 t=(u128)a*b;u64 r=(u64)(t&P)+(u64)(t>>61);return r>=P?r-P:r;}
static u64 add(u64 a,u64 b){u64 r=a+b;return r>=P?r-P:r;}
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}
static int n,N;
#include "rep.h"
static int step(int rule,int x){int y=0;for(int i=0;i<n;i++){int l=x>>((i+n-1)%n)&1,c=x>>i&1,r=x>>((i+1)%n)&1;y|=(rule>>(4*l+2*c+r)&1)<<i;}return y;}
int main(int c,char**v){int K=24;u64 E[3]={pw(4,P-2),0x123456789abcdefULL%P,0x0f1e2d3c4b5a697ULL%P};FILE*f=fopen(v[1],"w");fprintf(f,"rule,n,m,g,k,Gpos,Fpos\n");
 for(n=13;n<=14;n++){N=1<<n;int*Fm=malloc(N*4);u64*u=malloc(N*8),*t=malloc(N*8);
 for(int R=0;R<88;R++){if(REP[R]!=30&&REP[R]!=45&&REP[R]!=106&&REP[R]!=154)continue;for(int x=0;x<N;x++)Fm[x]=step(REP[R],x);
  for(int m=2;m<=3;m++){int M=1<<m,ng=n-2*m+1;static unsigned char G[3][16][25],F[3][16][25];memset(G,0,sizeof G);memset(F,0,sizeof F);
   for(int e=0;e<3;e++){u64 ep=E[e],eq=add(1,P-ep);
    for(int s=1;s<M;s++){for(int x=0;x<N;x++)u[x]=(__builtin_popcount(x&s)&1)?P-1:1;
     for(int k=1;k<=K;k++){for(int h=1;h<N;h<<=1)for(int i=0;i<N;i+=2*h)for(int j=i;j<i+h;j++){u64 a=u[j],b=u[j+h];u[j]=add(mul(eq,a),mul(ep,b));u[j+h]=add(mul(ep,a),mul(eq,b));}
      for(int x=0;x<N;x++)t[x]=u[Fm[x]];memcpy(u,t,N*8);
      for(int g=0;g<ng;g++){int sh=m+g,mk=(M-1)<<sh;if(!G[e][g][k])for(int x=0;x<N;x++)if(u[x]!=u[x&~mk]){G[e][g][k]=1;break;}
       if(!F[e][g][k]){u64 S[8][8]={{0}};for(int x=0;x<N;x++){u64*q=&S[x&(M-1)][x>>sh&(M-1)];*q=add(*q,u[x]);}for(int b=0;b<M;b++)for(int d=1;d<M;d++)if(S[b][d]!=S[b][0])F[e][g][k]=1;}}}}}
   for(int g=0;g<ng;g++)for(int k=1;k<=K;k++){int a=0,b=0;for(int e=0;e<3;e++){a|=G[e][g][k]<<e;b|=F[e][g][k]<<e;}fprintf(f,"%d,%d,%d,%d,%d,%d,%d\n",REP[R],n,m,g,k,a,b);}}}
 free(Fm);free(u);free(t);}fclose(f);}

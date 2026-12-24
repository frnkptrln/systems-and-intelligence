/* Pruefer: eigene Rechnung, nach den Definitionen des Berichts, ohne Blick in den Code des Autors.
   pi: Kette der Rotationsbahnen (Halsketten), GTH.  Zukunft von B1: Erwartungswerte der Walsh-Zeichen
   chi_S, S in B1, rueckwaerts; Rauschen = Faktor (1-2eps)^|T| im Walsh-Raum.
   Aufruf: pruef n m eps K mitpi out   ->  double [88][ng][nref][K][4] (F,G,Self,Rec), dann stat [88][ng][3] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int REP[88]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,18,19,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,40,41,42,43,44,45,46,50,51,54,56,57,58,60,62,72,73,74,76,77,78,90,94,104,105,106,108,110,122,126,128,130,132,134,136,138,140,142,146,150,152,154,156,160,162,164,168,170,172,178,184,200,204,232};
static int n,N; static int *Fm; static double *mult;
static int step(int rule,int x){int y=0;for(int i=0;i<n;i++){int l=x>>((i+n-1)%n)&1,c=x>>i&1,r=x>>((i+1)%n)&1;y|=(rule>>(4*l+2*c+r)&1)<<i;}return y;}
static void wht(double*a){for(int h=1;h<N;h<<=1)for(int i=0;i<N;i+=2*h)for(int j=i;j<i+h;j++){double u=a[j],v=a[j+h];a[j]=u+v;a[j+h]=u-v;}}
static void noise(double*a){wht(a);for(int i=0;i<N;i++)a[i]*=mult[i];wht(a);}   /* mult enthaelt 1/N */
static int rot(int x){return ((x<<1)|(x>>(n-1)))&(N-1);}
static double stationary(double eps,double*pi){
  int*orb=malloc(N*sizeof(int)),*rep=malloc(N*sizeof(int)),*sz=calloc(N,sizeof(int)),q=0;
  for(int x=0;x<N;x++)orb[x]=-1;
  for(int x=0;x<N;x++)if(orb[x]<0){int y=x;do{orb[y]=q;sz[q]++;y=rot(y);}while(y!=x);rep[q++]=x;}
  double*Q=calloc((size_t)q*q,sizeof(double)),pw[32];
  for(int d=0;d<=n;d++)pw[d]=pow(eps,d)*pow(1-eps,n-d);
  for(int a=0;a<q;a++){int f=Fm[rep[a]];for(int y=0;y<N;y++)Q[(size_t)a*q+orb[y]]+=pw[__builtin_popcount(f^y)];}
  for(int k=q-1;k>0;k--){double s=0;for(int j=0;j<k;j++)s+=Q[(size_t)k*q+j];
    for(int i=0;i<k;i++)Q[(size_t)i*q+k]/=s;
    for(int i=0;i<k;i++){double t=Q[(size_t)i*q+k];if(t!=0)for(int j=0;j<k;j++)Q[(size_t)i*q+j]+=t*Q[(size_t)k*q+j];}}
  double*p=calloc(q,sizeof(double)),tot=1;p[0]=1;
  for(int k=1;k<q;k++){double s=0;for(int i=0;i<k;i++)s+=p[i]*Q[(size_t)i*q+k];p[k]=s;tot+=s;}
  for(int x=0;x<N;x++)pi[x]=p[orb[x]]/tot/sz[orb[x]];
  double*z=calloc(N,sizeof(double)),res=0;for(int x=0;x<N;x++)z[Fm[x]]+=pi[x];noise(z);
  for(int x=0;x<N;x++)res+=fabs(z[x]-pi[x]);
  free(orb);free(rep);free(sz);free(Q);free(p);free(z);return res;}
static inline double pl(double p,double q){return p>0?p*log2(p/q):0;}
int main(int c,char**v){
  n=atoi(v[1]);int m=atoi(v[2]);double eps=atof(v[3]);int K=atoi(v[4]),mitpi=atoi(v[5]);N=1<<n;int M=1<<m;
  int ng=n-2*m+1,nref=mitpi?5:1,nR=1<<(n-2*m);
  Fm=malloc(N*sizeof(int));mult=malloc(N*sizeof(double));for(int i=0;i<N;i++)mult[i]=pow(1-2*eps,__builtin_popcount(i))/N;
  FILE*f=fopen(v[6],"wb");double maxres=0;
  double*pi=malloc(N*8),*g=malloc((size_t)N*M*8),*u[8],*tmp=malloc(N*8);for(int s=0;s<M;s++)u[s]=malloc(N*8);
  double*W=malloc((size_t)ng*nref*N*8);int*iR=malloc((size_t)ng*N*4);
  size_t len=(size_t)ng*nref*K*4;double*out=malloc(len*8);double*st=malloc(88*ng*3*8);
  double*pbr=malloc((size_t)M*nR*8),*gb=malloc((size_t)M*nR*M*8);
  for(int gg=0;gg<ng;gg++)for(int x=0;x<N;x++){int lo=(x>>m)&((1<<gg)-1),hi=x>>(2*m+gg);iR[(size_t)gg*N+x]=lo|hi<<gg;}
  for(int R=0;R<88;R++){
    for(int x=0;x<N;x++)Fm[x]=step(REP[R],x);
    if(mitpi){double r=stationary(eps,pi);if(r>maxres)maxres=r;}
    for(int gg=0;gg<ng;gg++){
      int*ir=iR+(size_t)gg*N;
      #define B1(x) ((x)&(M-1))
      #define B2(x) (((x)>>(m+gg))&(M-1))
      double*w=W+(size_t)gg*nref*N;for(int x=0;x<N;x++)w[x]=1.0/N;
      if(mitpi){
        double a[8]={0},b[8]={0},ab[64]={0},one=0;double*r=calloc(nR,8),*e=calloc(N/M,8),*ar=calloc(M*nR,8),*br=calloc(M*nR,8);
        for(int x=0;x<N;x++){double p=pi[x];a[B1(x)]+=p;b[B2(x)]+=p;ab[B1(x)*M+B2(x)]+=p;r[ir[x]]+=p;e[x>>m]+=p;ar[B1(x)*nR+ir[x]]+=p;br[B2(x)*nR+ir[x]]+=p;if(x&1)one+=p;}
        for(int x=0;x<N;x++){w[N+x]=pi[x];w[2*N+x]=a[B1(x)]*b[B2(x)]*r[ir[x]];w[3*N+x]=a[B1(x)]*e[x>>m];int q=__builtin_popcount(x);w[4*N+x]=pow(one,q)*pow(1-one,n-q);}
        double I=0,IR=0,Ha=0;for(int i=0;i<M;i++){Ha-=pl(a[i],1);for(int j=0;j<M;j++)I+=pl(ab[i*M+j],a[i]*b[j]);}
        for(int x=0;x<N;x++)IR+=pl(pi[x],ar[B1(x)*nR+ir[x]]*br[B2(x)*nR+ir[x]]/r[ir[x]]);
        double*s=st+((size_t)R*ng+gg)*3;s[0]=I;s[1]=IR;s[2]=Ha;free(r);free(e);free(ar);free(br);}
    }
    for(int s=0;s<M;s++)for(int x=0;x<N;x++)u[s][x]=(__builtin_popcount(x&s)&1)?-1:1;
    for(int k=0;k<K;k++){
      for(int s=1;s<M;s++){noise(u[s]);for(int x=0;x<N;x++)tmp[x]=u[s][Fm[x]];memcpy(u[s],tmp,N*8);}
      for(int x=0;x<N;x++)for(int cc=0;cc<M;cc++){double t=0;for(int s=0;s<M;s++)t+=(__builtin_popcount(cc&s)&1)?-u[s][x]:u[s][x];g[(size_t)x*M+cc]=t/M;}
      for(int gg=0;gg<ng;gg++){int*ir=iR+(size_t)gg*N;for(int rf=0;rf<nref;rf++){
        double*w=W+((size_t)gg*nref+rf)*N;
        double J[8][8][8];memset(J,0,sizeof J);memset(pbr,0,(size_t)M*nR*8);memset(gb,0,(size_t)M*nR*M*8);
        for(int x=0;x<N;x++){int b=B1(x),d=B2(x),q=b*nR+ir[x];double p=w[x];pbr[q]+=p;for(int cc=0;cc<M;cc++){double t=p*g[(size_t)x*M+cc];J[b][d][cc]+=t;gb[(size_t)q*M+cc]+=t;}}
        double pc[8]={0},pbc[8][8]={{0}},pb[8]={0},pbd[8][8]={{0}};
        for(int b=0;b<M;b++)for(int d=0;d<M;d++)for(int cc=0;cc<M;cc++){double t=J[b][d][cc];pc[cc]+=t;pbc[b][cc]+=t;pb[b]+=t;pbd[b][d]+=t;}
        double Fk=0,Gk=0,S=0,Rec=0;
        for(int b=0;b<M;b++)for(int cc=0;cc<M;cc++){S+=pl(pbc[b][cc],pb[b]*pc[cc]);for(int d=0;d<M;d++)if(pbd[b][d]>0)Fk+=pl(J[b][d][cc],pbd[b][d]*pbc[b][cc]/pb[b]);}
        for(int x=0;x<N;x++){double p=w[x];if(p<=0)continue;int q=B1(x)*nR+ir[x];for(int cc=0;cc<M;cc++){double t=g[(size_t)x*M+cc];if(t>0){double lt=log2(t);Gk+=p*t*(lt-log2(gb[(size_t)q*M+cc]/pbr[q]));Rec+=p*t*(lt-log2(pc[cc]));}}}
        double*o=out+(((size_t)gg*nref+rf)*K+k)*4;o[0]=Fk;o[1]=Gk;o[2]=S;o[3]=Rec;}}
    }
    fwrite(out,8,len,f);
  }
  if(mitpi)fwrite(st,8,88*ng*3,f);
  fclose(f);printf("n=%d m=%d eps=%s maxres=%.2e\n",n,m,v[3],maxres);}

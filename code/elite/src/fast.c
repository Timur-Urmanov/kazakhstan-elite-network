// Быстрые реализации: gcc -O3 -march=native -shared -fPIC -o fast.so fast.c
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
static u64 s[4];
static inline u64 rotl(u64 x,int k){return(x<<k)|(x>>(64-k));}
static inline u64 nx(void){u64 r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static inline int ri(int n){return(int)(((unsigned __int128)nx()*n)>>64);}
static inline double rd(void){return(nx()>>11)*(1.0/9007199254740992.0);}
void seed(u64 x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;u64 z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}}
#define MX 512
static int p[MX];static double cw[MX];
static inline int fd(int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}
static double share(int n,const double*w,double T,int m,const int*a,const int*b){
  for(int i=0;i<n;i++)p[i]=i;
  for(int i=0;i<m;i++){int x=fd(a[i]),y=fd(b[i]);if(x!=y)p[x]=y;}
  memset(cw,0,n*sizeof(double));double M=0;for(int i=0;i<n;i++)if(w[i]>0){int r=fd(i);cw[r]+=w[i];if(cw[r]>M)M=cw[r];}return M/T;}
double share1(int n,const double*w,double T,int m,const int*a,const int*b){return share(n,w,T,m,a,b);}
// Н1: случайные концы того же типа из списков допустимых узлов. rej[0] петли, rej[1] дубли
void null_rand(int n,const double*w,double T,int m,const int*blk,const int*pa,const int*pb,const int*off,const int*pool,int reps,double*out,u64*rej){
  static uint8_t*B=0;if(!B)B=calloc(64L*MX*MX,1);int*a=malloc(m*4),*b=malloc(m*4);
  for(int r=0;r<reps;r++){for(int i=0;i<m;i++){int tr=0;for(;;){int x=pool[off[pa[i]]+ri(off[pa[i]+1]-off[pa[i]])],y=pool[off[pb[i]]+ri(off[pb[i]+1]-off[pb[i]])];
      if(x==y){rej[0]++;continue;}int lo=x<y?x:y,hi=x<y?y:x;uint8_t*q=B+((long)blk[i]*MX+lo)*MX+hi;if(*q&&tr++<1000){rej[1]++;continue;}*q=1;a[i]=x;b[i]=y;break;}}
    out[r]=share(n,w,T,m,a,b);
    for(int i=0;i<m;i++){int lo=a[i]<b[i]?a[i]:b[i],hi=a[i]<b[i]?b[i]:a[i];B[((long)blk[i]*MX+lo)*MX+hi]=0;}}
  free(a);free(b);}
// Н2: обмен концами внутри блока (слой, типы). Степени каждого узла в каждом слое сохраняются. t[i] год связи, lo/hi окно узла
void null_swap(int n,const double*w,double T,int m,const int*a0,const int*b0,const int*blk,const int*sym,const int*yr,const int*lo,const int*hi,int burn,int thin,int reps,double*out,u64*st){
  uint8_t*B=calloc(64L*MX*MX,1);int*a=malloc(m*4),*b=malloc(m*4);memcpy(a,a0,m*4);memcpy(b,b0,m*4);
  int*bs=malloc(65*4),*be=malloc(65*4);for(int i=0;i<65;i++)bs[i]=be[i]=0;for(int i=0;i<m;i++){if(!i||blk[i]!=blk[i-1])bs[blk[i]]=i;be[blk[i]]=i+1;}
  #define K(g,x,y) B[((long)(g)*MX+((x)<(y)?(x):(y)))*MX+((x)<(y)?(y):(x))]
  for(int i=0;i<m;i++)K(blk[i],a[i],b[i])=1;
  long tot=(long)burn+(long)thin*reps;int r=0;
  for(long k=0;k<tot;k++){int i=ri(m),g=blk[i],c=be[g]-bs[g];st[0]++;
    if(c>1){int j=bs[g]+ri(c);if(j!=i){int x=a[i],y=b[i],u=a[j],v=b[j];if(sym[g]&&(nx()>>63)){int t=u;u=v;v=t;}
      if(x==v||u==y)st[1]++;else if(x==u||y==v){}else if(K(g,x,v)||K(g,u,y))st[2]++;
      else if(lo[v]>yr[i]||hi[v]<yr[i]||lo[y]>yr[j]||hi[y]<yr[j]||lo[u]>yr[j]||hi[u]<yr[j])st[3]++;
      else{K(g,x,y)=0;K(g,u,v)=0;K(g,x,v)=1;K(g,u,y)=1;a[i]=x;b[i]=v;a[j]=u;b[j]=y;st[4]++;}}}
    if(k>=burn&&(k-burn)%thin==thin-1&&r<reps)out[r++]=share(n,w,T,m,a,b);}
  free(B);free(a);free(b);free(bs);free(be);}
// Н3: перестановка состояний внутри страт
void null_wealth(int n,const double*w,double T,int m,const int*a,const int*b,int ns,const int*off,const int*mem,int reps,double*out){
  double*v=malloc(n*8);memcpy(v,w,n*8);for(int r=0;r<reps;r++){for(int q=0;q<ns;q++)for(int i=off[q+1]-off[q]-1;i>0;i--){int j=ri(i+1),x=mem[off[q]+i],y=mem[off[q]+j];double t=v[x];v[x]=v[y];v[y]=t;}out[r]=share(n,v,T,m,a,b);}free(v);}
// Н4: случайная группа k узлов из списка становится выпускниками (узел hub). Базовые связи неизменны
void null_group(int n,const double*w,double T,int m,const int*a,const int*b,int hub,int k,int np,const int*pool,int reps,double*out){
  int*x=malloc((m+k)*4),*y=malloc((m+k)*4),*q=malloc(np*4);memcpy(x,a,m*4);memcpy(y,b,m*4);memcpy(q,pool,np*4);
  for(int r=0;r<reps;r++){for(int i=0;i<k;i++){int j=i+ri(np-i),t=q[i];q[i]=q[j];q[j]=t;x[m+i]=q[i];y[m+i]=hub;}out[r]=share(n,w,T,m+k,x,y);}free(x);free(y);free(q);}
// Н5: добавить h случайных связей
void add_random(int n,const double*w,double T,int m,const int*a,const int*b,int h,int np,const int*pool,int reps,double*out){
  int*x=malloc((m+h)*4),*y=malloc((m+h)*4);memcpy(x,a,m*4);memcpy(y,b,m*4);for(int r=0;r<reps;r++){for(int i=0;i<h;i++){int u,v;do{u=pool[ri(np)];v=pool[ri(np)];}while(u==v);x[m+i]=u;y[m+i]=v;}out[r]=share(n,w,T,m+h,x,y);}free(x);free(y);}
// неизвестные даты: начало равномерно в [sl,sh], конец равномерно в [el,eh]; доля по годам
void dates_mc(int n,const double*w,double T,int m,const int*a,const int*b,const int*sl,const int*sh,const int*el,const int*eh,int y0,int Y,int reps,float*out){
  int*x=malloc(m*4),*y=malloc(m*4),*S=malloc(m*4),*E=malloc(m*4);for(int r=0;r<reps;r++){for(int i=0;i<m;i++){S[i]=sl[i]+ri(sh[i]-sl[i]+1);E[i]=el[i]+ri(eh[i]-el[i]+1);}
    for(int t=0;t<Y;t++){int c=0;for(int i=0;i<m;i++)if(S[i]<=y0+t&&y0+t<=E[i]){x[c]=a[i];y[c++]=b[i];}out[(long)r*Y+t]=(float)share(n,w,T,c,x,y);}}
  free(x);free(y);free(S);free(E);}
// достижимость по времени. Источник i обозначен битом. hop=1: не более одной связи за год
#define WD 8
static u64 R[MX][WD],Q[MX][WD];
static int keep[MX];void set_keep(int n,const int*k){memcpy(keep,k,n*4);}
static void reach(int n,int m,const int*a,const int*b,const int*st,const int*en,int y0,int Y,int hop){
  memset(R,0,sizeof R);for(int i=0;i<n;i++)R[i][i>>6]|=1ULL<<(i&63);
  for(int t=y0;t<y0+Y;t++){if(hop==1){memcpy(Q,R,sizeof(u64)*WD*n);for(int i=0;i<m;i++)if(st[i]<=t&&t<=en[i])for(int k=0;k<WD;k++){Q[a[i]][k]|=R[b[i]][k];Q[b[i]][k]|=R[a[i]][k];}memcpy(R,Q,sizeof(u64)*WD*n);}
    else{for(int i=0;i<n;i++)p[i]=i;for(int i=0;i<m;i++)if(st[i]<=t&&t<=en[i]){int x=fd(a[i]),y=fd(b[i]);if(x!=y)p[x]=y;}
      memset(Q,0,sizeof(u64)*WD*n);for(int i=0;i<n;i++){int r=fd(i);for(int k=0;k<WD;k++)Q[r][k]|=R[i][k];}for(int i=0;i<n;i++){int r=fd(i);for(int k=0;k<WD;k++)R[i][k]=Q[r][k];}
      if(hop==2&&t<y0+Y-1)for(int i=0;i<n;i++)if(!keep[i]){memset(R[i],0,sizeof R[i]);}}}}
void reach_matrix(int n,int m,const int*a,const int*b,const int*st,const int*en,int y0,int Y,int hop,uint8_t*out){reach(n,m,a,b,st,en,y0,Y,hop);for(int i=0;i<n;i++)for(int v=0;v<n;v++)out[i*n+v]=(R[v][i>>6]>>(i&63))&1;}
static double frac(int n,const u64*mask,int nr,const double*w){long c=0;for(int v=0;v<n;v++)if(w[v]>0)for(int k=0;k<WD;k++)c+=__builtin_popcountll(R[v][k]&mask[k]);return(double)(c-nr)/((double)nr*(nr-1));}
// Н6: интервалы связей переставлены между связями одного слоя, топология неизменна
void null_times(int n,const double*w,int m,const int*a,const int*b,const int*st0,const int*en0,const int*blk,const int*lo,int y0,int Y,int reps,double*out){
  u64 mask[WD]={0};int nr=0;for(int i=0;i<n;i++)if(w[i]>0){mask[i>>6]|=1ULL<<(i&63);nr++;}
  int*st=malloc(m*4),*en=malloc(m*4);memcpy(st,st0,m*4);memcpy(en,en0,m*4);int*bs=calloc(65,4),*be=calloc(65,4);for(int i=0;i<m;i++){if(!i||blk[i]!=blk[i-1])bs[blk[i]]=i;be[blk[i]]=i+1;}
  #define OK(i,S) (lo[a[i]]<=(S)&&lo[b[i]]<=(S))
  for(int r=0;r<reps;r++){for(int k=0;k<3*m;k++){int i=ri(m),g=blk[i],j=bs[g]+ri(be[g]-bs[g]);if(OK(i,st[j])&&OK(j,st[i])){int t=st[i];st[i]=st[j];st[j]=t;t=en[i];en[i]=en[j];en[j]=t;}}
    reach(n,m,a,b,st,en,y0,Y,0);out[r]=frac(n,mask,nr,w);}free(st);free(en);free(bs);free(be);}
// h различных пар из списка возможных (сценарий пропущенных связей)
void add_pairs(int n,const double*w,double T,int m,const int*a,const int*b,int h,int np,const int*pu,const int*pv,int reps,double*out){
  if(h>np)h=np;int*x=malloc((m+h+1)*4),*y=malloc((m+h+1)*4),*q=malloc((np+1)*4);memcpy(x,a,m*4);memcpy(y,b,m*4);for(int i=0;i<np;i++)q[i]=i;
  for(int r=0;r<reps;r++){for(int i=0;i<h;i++){int j=i+ri(np-i),t=q[i];q[i]=q[j];q[j]=t;x[m+i]=pu[q[i]];y[m+i]=pv[q[i]];}out[r]=share(n,w,T,m+h,x,y);}free(x);free(y);free(q);}

/* Kävelymatkat maastossa: yksi lähtö, monta kohdetta (Dijkstra; yhteen kohteeseen A*). Verkko: export.mjs. Käyttö: walklib.py.
 * Osa Dogiex's AI Guiden rakennusputkea; oma toteutus. */
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{ uint32_t n; int GX,GY; double cell,x0,y0; const uint32_t*start,*to; const float*cost; const int16_t*px,*py; const uint8_t*town[2]; const uint32_t*cs,*cn; const double*ex; int nex;
 float*d,*y; uint32_t*st; uint8_t*done; uint32_t gen; uint32_t*hv; float*hk; size_t hn,hc; uint32_t*comp; uint8_t*F; } G;
static uint32_t fnd(uint32_t*c,uint32_t a){ while(c[a]!=a){ c[a]=c[c[a]]; a=c[a]; } return a; }
G* w_new(uint32_t n,int GX,int GY,double cell,double x0,double y0,const uint32_t*start,const uint32_t*to,const float*cost,const int16_t*px,const int16_t*py,const uint8_t*tA,const uint8_t*tH,const uint32_t*cs,const uint32_t*cn,const double*ex,int nex,int side){
 G*g=calloc(1,sizeof(G)); g->n=n;g->GX=GX;g->GY=GY;g->cell=cell;g->x0=x0;g->y0=y0;g->start=start;g->to=to;g->cost=cost;g->px=px;g->py=py;g->town[0]=tA;g->town[1]=tH;g->cs=cs;g->cn=cn;g->ex=ex;g->nex=nex;
 g->d=malloc(n*4);g->y=malloc(n*4);g->st=calloc(n,4);g->done=malloc(n);g->hc=1<<20;g->hv=malloc(g->hc*4);g->hk=malloc(g->hc*4);
 g->comp=malloc(n*4); for(uint32_t i=0;i<n;i++) g->comp[i]=i;
 for(uint32_t i=0;i<n;i++) for(uint32_t e=start[i];e<start[i+1];e++){ uint32_t a=fnd(g->comp,i),b=fnd(g->comp,to[e]); if(a!=b) g->comp[a]=b; }
 for(int i=0;i<nex;i++) if(ex[4*i+3]==0||ex[4*i+3]==side+1){ uint32_t a=fnd(g->comp,(uint32_t)ex[4*i]),b=fnd(g->comp,(uint32_t)ex[4*i+1]); if(a!=b) g->comp[a]=b; }
 for(uint32_t i=0;i<n;i++) g->comp[i]=fnd(g->comp,i);
 /* F: paikat, joihin pääsee keskuksesta. Jos lähtö on F:ssä ja maali ei, reittiä ei ole */
 uint32_t*Q=malloc(n*4ul),bestn=0; uint8_t*T=malloc(n); g->F=calloc(n,1); uint32_t sd=12345;
 for(int tr=0;tr<12&&bestn<n/3;tr++){ uint32_t h; do{ sd=sd*1664525u+1013904223u; h=sd%n; }while(start[h+1]-start[h]<8); memset(T,0,n); uint32_t a=0,b=0; Q[b++]=h; T[h]=1;
  while(a<b){ uint32_t v=Q[a++]; for(uint32_t e=start[v];e<start[v+1];e++) if(!T[to[e]]){T[to[e]]=1;Q[b++]=to[e];} for(int i=0;i<nex;i++) if((uint32_t)ex[4*i]==v&&(!ex[4*i+3]||ex[4*i+3]==side+1)&&!T[(uint32_t)ex[4*i+1]]){T[(uint32_t)ex[4*i+1]]=1;Q[b++]=(uint32_t)ex[4*i+1];} }
  if(b>bestn){ bestn=b; memcpy(g->F,T,n);} }
 free(Q);free(T);
 return g; }
static void push(G*g,float k,uint32_t v){ if(g->hn==g->hc){ g->hc*=2; g->hv=realloc(g->hv,g->hc*4); g->hk=realloc(g->hk,g->hc*4);} size_t i=g->hn++; while(i){ size_t p=(i-1)/4; if(g->hk[p]<=k) break; g->hk[i]=g->hk[p]; g->hv[i]=g->hv[p]; i=p;} g->hk[i]=k; g->hv[i]=v; }
static uint32_t pop(G*g){ uint32_t r=g->hv[0]; float k=g->hk[--g->hn]; uint32_t v=g->hv[g->hn]; size_t i=0,n=g->hn; for(;;){ size_t c=4*i+1,b; if(c>=n) break; b=c; for(size_t j=c+1;j<c+4&&j<n;j++) if(g->hk[j]<g->hk[b]) b=j; if(g->hk[b]>=k) break; g->hk[i]=g->hk[b]; g->hv[i]=g->hv[b]; i=b;} if(n){g->hk[i]=k; g->hv[i]=v;} return r; }
static int snap(G*g,double x,double y,uint32_t*out){ int gx=floor((x-g->x0)/g->cell),gy=floor((y-g->y0)/g->cell),best=1<<30,n=0; for(int dx=-6;dx<=6;dx++) for(int dy=-6;dy<=6;dy++){ int q=dx*dx+dy*dy,a=gx+dx,b=gy+dy; if(q>=best||a<0||b<0||a>=g->GX||b>=g->GY) continue; uint32_t c=(uint32_t)a*g->GY+b,s=g->cs[c],e=g->cs[c+1]; if(s==e) continue; best=q; n=0; for(;s<e&&n<16;s++) out[n++]=g->cn[s]; } return n; }
/* arvio jäljellä olevasta matkasta; hissit, laivat ja portaalit huomioiden (ei koskaan yli todellisen) */
static double hh(G*g,uint32_t v,double tx,double ty,double tail,int sd){ double c=g->cell*hypot(g->px[v]-tx,g->py[v]-ty); if(c<=tail) return c; double b=1e18; for(int i=0;i<g->nex;i++){ const double*x=g->ex+4*i; if(x[3]&&x[3]!=sd+1) continue; uint32_t a=x[0]; double q=g->cell*hypot(g->px[a]-g->px[v],g->py[a]-g->py[v]); if(q<b) b=q; } return c<b+tail?c:b+tail; }
/* sd: 0=A 1=H lisäkaarille; dear: vihollisen kaupungit x6. out: jaardit, -1 = ei reittiä */
void w_far(G*g,double fx,double fy,int k,const double*xy,double*out,int sd,int dear){
 uint32_t s[16],t[16]; int ns=snap(g,fx,fy,s),left=0; const uint8_t*T=g->town[sd]; uint8_t fr[256]; memset(fr,0,256); fr[0]=1;
 uint32_t*gn=malloc(k*16*4+4); int*gc=malloc(k*4+4);
 for(int i=0;i<k;i++){ out[i]=-1; gc[i]=0; int m=snap(g,xy[2*i],xy[2*i+1],t); for(int j=0;j<m;j++){ int ok=0; for(int a=0;a<ns;a++) if(g->comp[s[a]]==g->comp[t[j]]&&!(g->F[s[a]]&&!g->F[t[j]])) ok=1; if(ok) gn[i*16+gc[i]++]=t[j]; fr[T[t[j]]]=1; } if(gc[i]) left++; }
 for(int a=0;a<ns;a++) fr[T[s[a]]]=1;
 if(!left){ free(gn); free(gc); return; }
 g->gen+=2; if(g->gen<2||g->gen>0xfffffff0u){ memset(g->st,0,g->n*4); g->gen=2; } uint32_t G0=g->gen; g->hn=0;
 int one=k==1; double tx=0,ty=0,tail=1e18; if(one){ tx=g->px[gn[0]]; ty=g->py[gn[0]]; for(int i=0;i<g->nex;i++){ const double*x=g->ex+4*i; if(x[3]&&x[3]!=sd+1) continue; uint32_t b=x[1]; double q=x[2]+g->cell*hypot(g->px[b]-tx,g->py[b]-ty); if(q<tail) tail=q; } }
 #define H(v) (one?hh(g,v,tx,ty,tail,sd):0)
 #define REL(v,nd,ny) do{ uint32_t v_=v; float n_=nd; if(g->st[v_]!=G0){ g->st[v_]=G0; g->done[v_]=0; g->d[v_]=INFINITY; } if(!g->done[v_]&&n_<g->d[v_]){ g->d[v_]=n_; g->y[v_]=ny; push(g,n_+H(v_),v_); } }while(0)
 for(int a=0;a<ns;a++) REL(s[a],0,0);
 /* maalit pieneen hajautustauluun */
 int hs=1; while(hs<k*32) hs*=2; int*ht=malloc(hs*4); memset(ht,-1,hs*4); int*nx=malloc(k*16*4+4);
 for(int i=0;i<k;i++) for(int j=0;j<gc[i];j++){ int q=i*16+j,b=(gn[q]*2654435761u)&(hs-1); nx[q]=ht[b]; ht[b]=q; }
 while(g->hn&&left){ uint32_t v=pop(g); if(g->done[v]) continue; g->done[v]=1; float d=g->d[v],y=g->y[v];
  for(int q=ht[(v*2654435761u)&(hs-1)];q>=0;q=nx[q]) if(gn[q]==v&&out[q/16]<0){ int i=q/16; out[i]=y; left--; }
  if(!left) break;
  for(uint32_t e=g->start[v];e<g->start[v+1];e++){ uint32_t w=g->to[e]; float c=g->cost[e]; if(dear&&!fr[T[w]]) c*=6; int a=g->px[w]-g->px[v],b=g->py[w]-g->py[v]; float l=(a*a+b*b)==1?1.f:(a*a+b*b)==2?1.41421356f:sqrtf(a*a+b*b); REL(w,d+c,y+l*(float)g->cell); }
  for(int i=0;i<g->nex;i++){ const double*x=g->ex+4*i; if((uint32_t)x[0]==v&&(!x[3]||x[3]==sd+1)) REL((uint32_t)x[1],d+x[2],y+x[2]); } }
 free(ht);free(nx);free(gn);free(gc); }

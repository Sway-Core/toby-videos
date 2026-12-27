#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define SS 1.25f
#ifdef HD
#define W 1800
#define H 3200
#define OW 1440
#define OH 2560
#else
#define W 1350
#define H 2400
#define OW 1080
#define OH 1920
#endif
#define RES (OH/1920.f)
#define SM 2048
typedef struct{float x,y,z;}v3;
static v3 V(float x,float y,float z){v3 r={x,y,z};return r;}
static v3 add(v3 a,v3 b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}
static v3 sub(v3 a,v3 b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static v3 mul(v3 a,float k){return V(a.x*k,a.y*k,a.z*k);}
static v3 had(v3 a,v3 b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static float dot(v3 a,v3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static v3 crs(v3 a,v3 b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static v3 nrm(v3 a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));}
static v3 mix(v3 a,v3 b,float k){return add(a,mul(sub(b,a),k));}
static float clampf(float x,float a,float b){return x<a?a:x>b?b:x;}
static float smooth(float a,float b,float x){float t=clampf((x-a)/(b-a),0,1);return t*t*(3-2*t);}

/* vertex: pos3 nrm3 col3 emis1 = 10 floats */
static float zb[W*H],nb[W*H*3],ab[W*H*4],smap[SM*SM],rz[(W/2)*(H/2)],rc[(W/2)*(H/2)*3];
static v3 E,R,U,Fw,L,Lr,Lu; static float FOC,CXo,CYo,SOFT;
static float hsh(int x,int y){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777216.f;}
static float noise(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);
  float p=hsh(i,j),q=hsh(i+1,j),r=hsh(i,j+1),s=hsh(i+1,j+1);return p+(q-p)*a+(r-p)*b+(p-q-r+s)*a*b;}

typedef struct{float x,y,w;float a[10];}PV;
static void tri(PV p[3],int tw,int th,float*depth,float*nout,float*aout,float*cout,int ylo,int yhi){
  float minx=fminf(p[0].x,fminf(p[1].x,p[2].x)),maxx=fmaxf(p[0].x,fmaxf(p[1].x,p[2].x));
  float miny=fminf(p[0].y,fminf(p[1].y,p[2].y)),maxy=fmaxf(p[0].y,fmaxf(p[1].y,p[2].y));
  int x0=minx<0?0:(int)minx,x1=maxx>tw-1?tw-1:(int)maxx+1,y0=miny<ylo?ylo:(int)miny,y1=maxy>yhi-1?yhi-1:(int)maxy+1;
  if(x1>tw-1)x1=tw-1; if(y1>yhi-1)y1=yhi-1;
  float d=(p[1].x-p[0].x)*(p[2].y-p[0].y)-(p[2].x-p[0].x)*(p[1].y-p[0].y); if(fabsf(d)<1e-6f)return; float id=1/d;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
    float px=x+.5f,py=y+.5f;
    float l1=((px-p[0].x)*(p[2].y-p[0].y)-(p[2].x-p[0].x)*(py-p[0].y))*id;
    float l2=((p[1].x-p[0].x)*(py-p[0].y)-(px-p[0].x)*(p[1].y-p[0].y))*id;
    float l0=1-l1-l2; if(l0<-1e-4f||l1<-1e-4f||l2<-1e-4f)continue;
    float iw=l0*p[0].w+l1*p[1].w+l2*p[2].w; int k=y*tw+x;
    if(iw<=depth[k])continue; depth[k]=iw;
    if(nout){float z=1/iw,w0=l0*p[0].w*z,w1=l1*p[1].w*z,w2=l2*p[2].w*z,a[10];
      for(int i=3;i<10;i++)a[i]=w0*p[0].a[i]+w1*p[1].a[i]+w2*p[2].a[i];
      nout[k*3]=a[3];nout[k*3+1]=a[4];nout[k*3+2]=a[5];memcpy(aout+k*4,a+6,16);}
    if(cout){float nx=p[0].a[3]*l0+p[1].a[3]*l1+p[2].a[3]*l2,ny=p[0].a[4]*l0+p[1].a[4]*l1+p[2].a[4]*l2,nz=p[0].a[5]*l0+p[1].a[5]*l1+p[2].a[5]*l2;
      v3 n=nrm(V(nx,ny,nz));float lit=.55f+.45f*fmaxf(0,dot(n,L));if(p[0].a[9]>0)lit=1;
      for(int i=0;i<3;i++)cout[k*3+i]=p[0].a[6+i]*lit;}
  }
}
/* mode 0 camera, 1 shadow, 2 mirrored */
static void draw(const float*v,int nt,int mode,int ylo,int yhi){
  for(int t=0;t<nt;t++){
    float in[4][10],poly[4][10];int n=0;
    for(int i=0;i<3;i++){memcpy(in[i],v+t*30+i*10,40);if(mode==2){in[i][1]=-in[i][1];}}
    if(mode==1){PV p[3];for(int i=0;i<3;i++){v3 q=V(in[i][0],in[i][1],in[i][2]);q.z-=4;
        p[i].x=SM/2+dot(q,Lr)*SM/30;p[i].y=SM/2+dot(q,Lu)*SM/30;p[i].w=dot(q,L)+100;}
      tri(p,SM,SM,smap,0,0,0,ylo,yhi);continue;}
    float zc[3];for(int i=0;i<3;i++)zc[i]=dot(sub(V(in[i][0],in[i][1],in[i][2]),E),Fw);
    for(int i=0;i<3;i++){int j=(i+1)%3;
      if(zc[i]>.2f)memcpy(poly[n++],in[i],40);
      if((zc[i]>.2f)!=(zc[j]>.2f)){float k=(.2f-zc[i])/(zc[j]-zc[i]);for(int a=0;a<10;a++)poly[n][a]=in[i][a]+(in[j][a]-in[i][a])*k;n++;}}
    if(n<3)continue; PV p[4]; float s=mode==2?.5f:1;
    for(int i=0;i<n;i++){v3 q=sub(V(poly[i][0],poly[i][1],poly[i][2]),E);float z=dot(q,Fw);
      p[i].x=(CXo+FOC*dot(q,R)/z)*s;p[i].y=(CYo-FOC*dot(q,U)/z)*s;p[i].w=1/z;memcpy(p[i].a,poly[i],40);}
    for(int i=1;i+1<n;i++){PV q[3]={p[0],p[i],p[i+1]};
      if(mode==0)tri(q,W,H,zb,nb,ab,0,ylo,yhi); else tri(q,W/2,H/2,rz,0,0,rc,ylo,yhi);}
  }
}
static float shadow(v3 p){v3 q=p;q.z-=4;float x=SM/2+dot(q,Lr)*SM/30,y=SM/2+dot(q,Lu)*SM/30,d=dot(q,L)+100;
  if(x<3||y<3||x>SM-4||y>SM-4)return 1;float s=0;
  if(SOFT>.5f){if(x<12||y<12||x>SM-13||y>SM-13)return 1;
    for(int j=-9;j<=9;j+=3)for(int i=-9;i<=9;i+=3)s+=smap[((int)(y+j))*SM+(int)(x+i)]>d+.11f?0:1;return .38f+.62f*s/49;}
  for(int j=-2;j<=2;j+=2)for(int i=-2;i<=2;i+=2)s+=smap[((int)(y+j))*SM+(int)(x+i)]>d+.06f?0:1;return s/9;}

/* P: 0 eye,3 at,6 fov focal(px at out res),7 sunx 8 suny 9 sunz, 10 suncol, 13 skytop, 16 skylow, 19 amb, 22 fogcol,
   25 scroll, 26 time, 27 crackx,28 crackz,29 crackR, 30 holex,31 holez,32 holeR, 33 aurora, 34 stars, 35 vignette, 36 focus dist, 37 flash, 38 redtint */
static v3 g3(const float*P,int i){return V(P[i],P[i+1],P[i+2]);}
static v3 sky(const float*P,v3 d){
  float h=clampf(d.y,0,1);v3 c=mix(g3(P,16),g3(P,13),powf(h,.55f));
  float s=fmaxf(0,dot(d,L)); v3 sc=g3(P,10);
  v3 vis=nrm(V(.28f,P[8]*.25f+.06f,1)); float s2=fmaxf(0,dot(d,vis));
  c=add(c,mul(sc,powf(s2,40)*.35f+(s2>.9993f?1.2f:0))); (void)s;
  if(P[33]>0&&d.y>.02f){float a=atan2f(d.x,d.z),t=P[26]*.12f;
    for(int k=0;k<2;k++){float base=.13f+k*.1f+.07f*sinf(a*3+k*2+t)+.05f*noise(a*5+t,k*7);float q=d.y-base;
      float band=q>0?expf(-q*11):expf(q*60);float ray=.45f+.55f*noise(a*38+t*2,k*3+t);
      c=add(c,mul(k?V(.45f,.2f,.75f):V(.1f,.9f,.55f),band*ray*P[33]*.55f));}}
  if(P[34]>0&&d.y>.03f){float a=atan2f(d.x,d.z)*260,b=d.y*260;int i=floorf(a),j=floorf(b);
    if(hsh(i,j)>.985f){float fx=a-i-.5f,fy=b-j-.5f;float m=fmaxf(0,1-(fx*fx+fy*fy)*6)*P[34];c=add(c,V(m,m,m));}}
  return c;
}
static void shade_field(const float*P,v3 p,v3 view,float dist,v3*out){
  float wx=p.x+P[25],wz=p.z;
  if(P[39]>2.5f){
    float sh=shadow(p);v3 a;float n1=noise(wx*.6f,wz*.6f),n2=noise(wx*6,wz*6),n3=noise(wx*23,wz*23);
    if(wz<3.4f){float ox=wx+(((int)floorf(wz/.6f+100))&1)*.4f;float fx=fabsf(fmodf(ox+100,.8f)-.4f),fz=fabsf(fmodf(wz+100,.6f)-.3f);
      a=mul(V(.34f,.29f,.46f),.8f+.35f*hsh((int)floorf(ox/.8f+200),(int)floorf(wz/.6f+200))+.1f*n3);if(fx>.37f||fz>.27f)a=mul(a,.55f);}
    else{a=mul(((int)floorf(wx/1.6f+100)&1)?V(.11f,.34f,.24f):V(.14f,.40f,.27f),.8f+.25f*n1+.2f*n2*smooth(25,5,dist)+.15f*n3*smooth(12,3,dist));}
    v3 li=add(g3(P,19),mul(g3(P,10),fmaxf(0,L.y)*sh*.85f));
    for(int i=-1;i<=1;i+=2){float dx=p.x-i*3.4f,dz=p.z-3.2f;li=add(li,mul(V(1.1f,.72f,.32f),expf(-(dx*dx+dz*dz)*.22f)));}
    *out=had(a,li);return;
  }
  if(P[39]>1.5f){
    float sh=shadow(p),t=P[26];v3 a;float spec=0;
    if(wz>0&&wz<8){
      float w1=noise(wx*2.2f+t*.7f,wz*2.2f-t*.5f),w2=noise(wx*5-t,wz*5+t*.8f);
      a=mix(V(.02f,.36f,.60f),V(.10f,.66f,.80f),w1*.6f+w2*.4f);
      a=add(a,mul(V(.35f,.45f,.45f),smooth(.05f,0,fabsf(w1-w2))*.6f));
      if(fabsf(fmodf(wx+100*2.4f,2.4f)-1.2f)>1.13f)a=mul(a,.85f);
      spec=smooth(.72f,.9f,w2)*.35f;
    }else{float n=noise(wx*9,wz*9);a=mul(V(.80f,.84f,.86f),.92f+.12f*n);
      if(fabsf(fmodf(wx+100,.8f)-.4f)>.385f||fabsf(fmodf(wz+100,.8f)-.4f)>.385f)a=mul(a,.72f);}
    *out=add(had(a,add(g3(P,19),mul(g3(P,10),fmaxf(0,L.y)*sh*.75f))),V(spec,spec,spec));return;
  }
  float n1=noise(wx*.6f,wz*.6f),n2=noise(wx*6,wz*6),n3=noise(wx*23,wz*23);
  v3 g=((int)floorf(wx/1.6f)&1)?V(.20f,.55f,.16f):V(.26f,.63f,.19f);
  g=mul(g,.86f+.16f*n1+.14f*n2*smooth(25,5,dist)+.1f*n3*smooth(12,3,dist));
  if(wz>3.4f&&wz<8.5f){g=mul(V(.78f,.27f,.20f),.9f+.14f*n2+.06f*n3); if(fabsf(fmodf(wz-3.4f,1.25f))<.06f)g=V(.95f,.95f,.92f);}
  if(fabsf(wx)<.09f&&wz<3.4f&&wz>-3)g=V(.96f,.96f,.93f);
  float mud=smooth(1.9f,.9f,fabsf(wx)+fabsf(wz)*.9f+(n2-.5f)*.9f); g=mix(g,mul(V(.33f,.21f,.11f),.85f+.3f*n3),mud);
  float sh=shadow(p);*out=had(g,add(g3(P,19),mul(g3(P,10),fmaxf(0,L.y)*sh*.85f)));
}
static void shade_ground(const float*P,v3 p,v3 view,int sx,int sy,float dist,v3*out){
  float wx=p.x,wz=p.z+P[25];
  float n1=noise(wx*.35f,wz*.35f),n2=noise(wx*1.7f,wz*1.7f),n3=noise(wx*7,wz*7);
  float snow=smooth(.58f,.75f,n1*.75f+n2*.25f);
  v3 ice=mix(V(.20f,.40f,.55f),V(.38f,.62f,.74f),n2);
  /* skate scratches and inner fractures */
  float sc=fabsf(noise(wx*3.1f+noise(wz*.3f,wx)*2,wz*.22f)-.5f);ice=add(ice,mul(V(.25f,.28f,.3f),smooth(.01f,0,sc)*.35f));
  float fr=fabsf(noise(wx*.6f+n2*.6f,wz*.6f)-.5f);ice=add(ice,mul(V(.3f,.4f,.45f),smooth(.007f,0,fr)*.35f));
  v3 alb=mix(ice,V(.86f,.9f,.95f),snow); alb=add(alb,mul(V(1,1,1),(n3-.5f)*.05f));
  float sh=shadow(p); float nl=fmaxf(0,L.y);
  v3 col=had(alb,add(g3(P,19),mul(g3(P,10),nl*sh*.85f)));
  /* reflection */
  float fres=.10f+.75f*powf(1-clampf(-view.y,0,1),4);
  v3 rd=V(view.x,-view.y,view.z); v3 refl=sky(P,rd);
  int rx=sx/2+(int)((n2-.5f)*7),ry=sy/2+(int)((n3-.5f)*5);
  if(rx>=0&&ry>=0&&rx<W/2&&ry<H/2){int k=ry*(W/2)+rx;if(rz[k]>0){refl=V(rc[k*3],rc[k*3+1],rc[k*3+2]);fres=fmaxf(fres,.26f);}}
  col=mix(col,refl,fres*(1-snow*.85f));
  v3 hv=nrm(sub(L,view));col=add(col,mul(g3(P,10),powf(fmaxf(0,hv.y),220)*sh*.9f*(1-snow)));
  if(hsh((int)(wx*40),(int)(wz*40))>.997f&&sh>.5f)col=add(col,mul(V(.6f,.6f,.7f),snow*smooth(14,3,dist)));
  if(P[29]>0){float dx=p.x-P[27],dz=p.z-P[28],r=sqrtf(dx*dx+dz*dz);
    if(r<P[29]*1.1f){float a=atan2f(dz,dx)+(noise(r*2.2f,7)-.5f)*.28f+(noise(r*8,2)-.5f)*.1f;
      float spokes=fabsf(sinf(a*4.5f))*r/4.5f; float fade=smooth(P[29],P[29]*.5f,r);
      float m=smooth(.022f,.006f,spokes);
      float rr=r+(noise(a*5,3)-.5f)*.3f;float id=floorf(rr/.6f+.5f);
      m=fmaxf(m,smooth(.014f,.004f,fabsf(rr-id*.6f))*(noise(a*2.5f,id*5)>.55f));
      float edge=smooth(.06f,.022f,spokes)*(1-m);
      col=add(col,mul(V(.55f,.72f,.82f),edge*fade*.55f));col=mix(col,V(.01f,.04f,.09f),m*fade*.95f);}}
  if(P[32]>0){float dx=p.x-P[30],dz=p.z-P[31],r=sqrtf(dx*dx+dz*dz),a=atan2f(dz,dx);float Rh=P[32]*(1+.22f*(noise(a*4,1)-.5f)+.1f*(noise(a*11,4)-.5f));
    if(r<Rh){float w=sinf(r*14-P[26]*5)*.5f+.5f;v3 wat=mix(V(.004f,.015f,.035f),sky(P,rd),.16f+.06f*w);col=mix(wat,V(.3f,.55f,.65f),smooth(Rh*.88f,Rh,r)*.6f);}
    else if(r<Rh+.09f)col=mix(V(.85f,.93f,1),col,(r-Rh)/.09f);}
  *out=col;
}

static float hdr[W*H*3],half[OW*OH*3];
static float q1[(OW/4)*(OH/4)*3],q2[(OW/4)*(OH/4)*3],qg[(OW/4)*(OH/4)*3],tmpq[(OW/4)*(OH/4)*3];
static void blur(float*b,int w,int h,int r){
  for(int pass=0;pass<2;pass++){
    #pragma omp parallel for
    for(int y=0;y<h;y++){float s[3]={0};for(int x=-r;x<=r;x++){int xx=x<0?0:x;for(int c=0;c<3;c++)s[c]+=b[(y*w+xx)*3+c];}
      for(int x=0;x<w;x++){for(int c=0;c<3;c++)tmpq[(y*w+x)*3+c]=s[c]/(2*r+1);int a=x+r+1;if(a>w-1)a=w-1;int d=x-r;if(d<0)d=0;for(int c=0;c<3;c++)s[c]+=b[(y*w+a)*3+c]-b[(y*w+d)*3+c];}}
    #pragma omp parallel for
    for(int x=0;x<w;x++){float s[3]={0};for(int y=-r;y<=r;y++){int yy=y<0?0:y;for(int c=0;c<3;c++)s[c]+=tmpq[(yy*w+x)*3+c];}
      for(int y=0;y<h;y++){for(int c=0;c<3;c++)b[(y*w+x)*3+c]=s[c]/(2*r+1);int a=y+r+1;if(a>h-1)a=h-1;int d=y-r;if(d<0)d=0;for(int c=0;c<3;c++)s[c]+=tmpq[(a*w+x)*3+c]-tmpq[(d*w+x)*3+c];}}
  }
}
/* particles: n x (x,y,z,size,r,g,b,alpha) */
void render(const float*P,const float*v,int nt,const float*part,int np,uint8_t*out){
  E=g3(P,0);v3 at=g3(P,3);Fw=nrm(sub(at,E));R=nrm(crs(V(0,1,0),Fw));U=crs(Fw,R);
  FOC=P[6]*SS*RES;CXo=W/2;CYo=H*.46f;SOFT=P[40];
  if(P[41]!=0){v3 r0=R,u0=U;float cr=cosf(P[41]),sr=sinf(P[41]);R=add(mul(r0,cr),mul(u0,sr));U=sub(mul(u0,cr),mul(r0,sr));}
  L=nrm(g3(P,7));Lr=nrm(crs(V(0,1,0),L));Lu=crs(L,Lr);
  memset(zb,0,sizeof zb);memset(rz,0,sizeof rz);memset(smap,0,sizeof smap);
  #pragma omp parallel for num_threads(2)
  for(int s=0;s<2;s++){draw(v,nt,1,s*SM/2,(s+1)*SM/2);draw(v,nt,0,s*H/2,(s+1)*H/2);if(P[39]<.5f)draw(v,nt,2,s*H/4,(s+1)*H/4);}
  v3 amb=g3(P,19),sun=g3(P,10),fog=g3(P,22);
  #pragma omp parallel for schedule(dynamic,16)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    int k=y*W+x;v3 d=add(Fw,add(mul(R,(x+.5f-CXo)/FOC),mul(U,(CYo-y-.5f)/FOC)));v3 vd=nrm(d);
    float tg=d.y<-1e-5f?-E.y/d.y:1e9f; /* t equals view depth */
    float zo=zb[k]>0?1/zb[k]:1e9f; v3 col; float depth;
    if(zo<1e8f&&zo<tg+.001f){
      v3 n=nrm(V(nb[k*3],nb[k*3+1],nb[k*3+2]));v3 p=add(E,mul(d,zo));v3 alb=V(ab[k*4],ab[k*4+1],ab[k*4+2]);
      if(ab[k*4+3]>.5f)col=mul(alb,1.25f);
      else{float sh=shadow(add(p,mul(n,SOFT>.5f?.09f:.04f)));float nl=clampf(dot(n,L),0,1);
        float hemi=.75f+.25f*n.y;
        /* screen space occlusion */
        float occ=0;int rad=(int)(FOC*.09f/zo)+2;
        static const int of[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,1},{1,-1},{-1,-1}};
        for(int i=0;i<8;i++){int xx=x+of[i][0]*rad,yy=y+of[i][1]*rad;if(xx<0||yy<0||xx>=W||yy>=H)continue;float o=zb[yy*W+xx];if(o>0){float df=zo-1/o;if(df>.03f&&df<.5f)occ+=1;}}
        float ao=(1-occ*(SOFT>.5f?.035f:.07f))*(.72f+.28f*smooth(0,.9f,p.y));
        col=had(alb,add(mul(amb,hemi*ao),mul(sun,nl*sh*.95f)));
        v3 hv=nrm(sub(L,vd));col=add(col,mul(sun,powf(fmaxf(0,dot(n,hv)),48)*sh*(SOFT>.5f?.07f:.18f)));
        float rim=powf(1-clampf(-dot(n,vd),0,1),3);col=add(col,mul(g3(P,16),rim*.35f));
        col=add(col,mul(had(alb,V(.3f,.45f,.6f)),clampf(-n.y,0,1)*.25f));
      }
      depth=zo;
    }else if(tg<300){v3 p=add(E,mul(d,tg));if(P[39]>.5f)shade_field(P,p,vd,tg,&col);else shade_ground(P,p,vd,x,y,tg,&col);depth=tg;}
    else{col=sky(P,vd);depth=1e9f;}
    if(depth<1e8f){float f=1-expf(-fmaxf(0,depth-9)*.018f);col=mix(col,fog,clampf(f,0,.92f));}
    hdr[k*3]=col.x;hdr[k*3+1]=col.y;hdr[k*3+2]=col.z;zb[k]=zb[k];
  }
  /* downsample 3x3 -> 2x2 */
  #pragma omp parallel for
  for(int y=0;y<OH;y++)for(int x=0;x<OW;x++){float fx=x*SS,fy=y*SS;float s[3]={0},ws=0;
    for(int j=(int)fy;j<fy+SS&&j<H;j++){float wy=fminf(j+1,fy+SS)-fmaxf(j,fy);for(int i=(int)fx;i<fx+SS&&i<W;i++){float w=wy*(fminf(i+1,fx+SS)-fmaxf(i,fx));ws+=w;for(int c=0;c<3;c++)s[c]+=w*hdr[(j*W+i)*3+c];}}
    for(int c=0;c<3;c++)half[(y*OW+x)*3+c]=s[c]/ws;}
  /* particles with depth */
  for(int i=0;i<np;i++){const float*p=part+i*8;v3 q=sub(V(p[0],p[1],p[2]),E);float z=dot(q,Fw);if(z<.4f)continue;
    float sx=(CXo+FOC*dot(q,R)/z)/SS,sy=(CYo-FOC*dot(q,U)/z)/SS,r=P[6]*RES*p[3]/z;if(r>26*RES)r=26*RES;if(r<.8f)r=.8f;
    for(int y=sy-r;y<=sy+r;y++)for(int x=sx-r;x<=sx+r;x++){if(x<0||y<0||x>=OW||y>=OH)continue;float dx=(x-sx)/r,dy=(y-sy)/r,m=1-dx*dx-dy*dy;if(m<=0)continue;
      float o=zb[(int)(y*SS)*W+(int)(x*SS)];if(o>0&&1/o<z)continue;m=fminf(1,m*1.8f)*p[7];for(int c=0;c<3;c++)half[(y*OW+x)*3+c]+=(p[4+c]-half[(y*OW+x)*3+c])*m;}}
  int qw=OW/4,qh=OH/4;
  #pragma omp parallel for
  for(int y=0;y<qh;y++)for(int x=0;x<qw;x++){float s[3]={0},g[3]={0};for(int j=0;j<4;j++)for(int i=0;i<4;i++){float*c=half+((y*4+j)*OW+x*4+i)*3;
        for(int k=0;k<3;k++){s[k]+=c[k]/16;g[k]+=fmaxf(0,c[k]-.82f)/16;}}
      for(int k=0;k<3;k++){q1[(y*qw+x)*3+k]=s[k];qg[(y*qw+x)*3+k]=g[k];}}
  blur(q1,qw,qh,(int)(2*RES+.5f));blur(qg,qw,qh,(int)(7*RES+.5f));
  float focus=P[36];
  #pragma omp parallel for
  for(int y=0;y<OH;y++)for(int x=0;x<OW;x++){
    float o=zb[(int)(y*SS)*W+(int)(x*SS)],z=o>0?1/o:0;
    float dv=((int)(y*SS)+.5f-CYo); (void)dv;
    float blurk=z>0?smooth(focus*1.5f,focus*3.5f,z):0;
    if(z==0){v3 d=add(Fw,add(mul(R,(x*SS-CXo)/FOC),mul(U,(CYo-y*SS)/FOC)));blurk=d.y<0?smooth(focus*1.5f,focus*3.5f,-E.y/d.y):0;}
    float fx=(x-1.5f)/4.f,fy=(y-1.5f)/4.f;fx=clampf(fx,0,qw-1.001f);fy=clampf(fy,0,qh-1.001f);int i=fx,j=fy;float a=fx-i,b=fy-j;
    float nx=(x-OW/2.f)/OH,ny=(y-OH/2.f)/OH;float vig=1-P[35]*smooth(.2f,.62f,sqrtf(nx*nx*2.2f+ny*ny));
    float col[3];
    for(int c=0;c<3;c++){int k=(j*qw+i)*3+c;
      float bl=(q1[k]*(1-a)+q1[k+3]*a)*(1-b)+(q1[k+qw*3]*(1-a)+q1[k+qw*3+3]*a)*b;
      float gl=(qg[k]*(1-a)+qg[k+3]*a)*(1-b)+(qg[k+qw*3]*(1-a)+qg[k+qw*3+3]*a)*b;
      float v0=half[(y*OW+x)*3+c];v0+=(bl-v0)*blurk*.9f;col[c]=(v0+gl*1.3f)*vig;}
    col[0]+=P[38]*.18f;col[1]*=1-P[38]*.25f;col[2]*=1-P[38]*.3f;
    float g=(hsh(x+(int)(P[26]*997),y)-.5f)*.012f;
    uint8_t*px=out+(y*OW+x)*4;
    for(int c=0;c<3;c++){float t=col[c];t=t>.8f?.8f+.2f*(1-expf(-(t-.8f)*4)):t;t=t+(t*t*(3-2*t)-t)*.28f+g+P[37];px[2-c]=(uint8_t)(clampf(t,0,1)*255);}px[3]=255;}
}
void getz(float*o){memcpy(o,zb,sizeof zb);}

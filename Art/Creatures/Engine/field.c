/* field.c - measures how far any point is from an animal made of muscles. Compiled once, called from beast.py.
   Each muscle is a tapered pill (kind 0) or a squashed ball (kind 1). They melt into each other like clay; "cut" ones carve.
   Row: kind, cut, melt, ax,ay,az, bx,by,bz, ra, rb, sx,sy,sz(squash axis), k(squash), mirror, r3 */
#include <math.h>
#define N 17
static inline float prim(const float*q,float x,float y,float z){
  float ax=q[3],ay=q[4],az=q[5];
  if(q[0]<.5f){ float dx=q[6]-ax,dy=q[7]-ay,dz=q[8]-az,px=x-ax,py=y-ay,pz=z-az;
    float s=px*q[11]+py*q[12]+pz*q[13], m=s*(1.f/q[14]-1.f); px+=m*q[11];py+=m*q[12];pz+=m*q[13];
    float L=dx*dx+dy*dy+dz*dz+1e-9f,t=(px*dx+py*dy+pz*dz)/L; t=t<0?0:t>1?1:t; float ex=px-dx*t,ey=py-dy*t,ez=pz-dz*t;
    float r=q[9]+(q[10]-q[9])*t; return (sqrtf(ex*ex+ey*ey+ez*ez)-r)*(q[14]<1?q[14]:1.f); }
  /* ball: a=centre, b=long axis dir, s=side axis dir; radii ra(long) rb(side) r3 */
  float px=x-ax,py=y-ay,pz=z-az,ux=q[6],uy=q[7],uz=q[8],vx=q[11],vy=q[12],vz=q[13],wx=uy*vz-uz*vy,wy=uz*vx-ux*vz,wz=ux*vy-uy*vx;
  float a=(px*ux+py*uy+pz*uz)/q[9],b=(px*vx+py*vy+pz*vz)/q[10],c=(px*wx+py*wy+pz*wz)/q[16]; float k0=sqrtf(a*a+b*b+c*c)+1e-9f;
  float a2=a/q[9],b2=b/q[10],c2=c/q[16]; return k0*(k0-1.f)/(sqrtf(a2*a2+b2*b2+c2*c2)+1e-9f); }
void field(const float*P,long n,const float*Q,int m,float*out,int*who){
  for(long i=0;i<n;i++){ float x=P[3*i],y=P[3*i+1],z=P[3*i+2],d=9.f,best=9.f;int w=0;
    for(int j=0;j<m;j++){ const float*q=Q+N*j; float e=prim(q,q[15]>.5f?fabsf(x):x,y,z),k=q[2];
      if(q[1]>.5f){ float h=k-fabsf(-e-d); d=(-e>d?-e:d); if(h>0)d+=h*h/(4*k);} 
      else { if(e<best){best=e;w=j;} float h=k-fabsf(e-d); d=e<d?e:d; if(h>0)d-=h*h/(4*k);} }
    out[i]=d; if(who)who[i]=w; } }

// A small, original panorama renderer. C++17, no external assets.
// Coordinate system: X east, Y north, Z up. The middle column looks north.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <cstdint>
#include <cstdio>
#include <string>
#include <vector>
using std::max;
using std::min;
using std::abs;
constexpr double PI = 3.14159265358979323846;
struct V {
  double x,y,z;
  double operator[](int i) const {return i==0?x:i==1?y:z;}
  V operator+(V v)const{return{x+v.x,y+v.y,z+v.z};}
  V operator-(V v)const{return{x-v.x,y-v.y,z-v.z};}
  V operator*(double s)const{return{x*s,y*s,z*s};}
  V operator*(V v)const{return{x*v.x,y*v.y,z*v.z};}
};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V unit(V v){return v*(1/std::sqrt(max(1e-24,dot(v,v))));}
V lo(V v,V w){return {min(v.x,w.x),min(v.y,w.y),min(v.z,w.z)};}
V hi(V v,V w){return {max(v.x,w.x),max(v.y,w.y),max(v.z,w.z)};}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V axis(int k,double s=1){return {k==0?s:0,k==1?s:0,k==2?s:0};}
V rgb(int hex){
 auto c=[](int n){double v=(n&255)/255.;return v*v;};
 return {c(hex>>16),c(hex>>8),c(hex)};
}
double fract(double x){return x-std::floor(x);}
uint32_t hash32(uint32_t x){
 x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);
}
double noise(int a,int b,int c=0){return hash32(uint32_t(a)*734213u+uint32_t(b)*9781u+uint32_t(c)*47201u)/4294967296.;}
double clamp(double a){return max(0.,min(1.,a));}
enum Surface{paint,flooring,wood,glass,leaf,metal,stone,plaster,bulb,rug};
struct Obj{V l,h,c,r,color;int shape; Surface mat;};
std::vector<Obj> world;
const int chalk=0xeee4cf,oak=0xb47c4e,walnut=0x704632,brick=0xbf6042,green=0x42766b,navy=0x173c46,cream=0xfff4d5,ochre=0xe8a43a,bronze=0xc79752;
void box(V c,V size,int hex, Surface mat=paint){
 auto r=size*.5;world.push_back({c-r,c+r,c,r,rgb(hex),0,mat});
}
void sphere(V c,V r,int hex,Surface mat=paint){world.push_back({c-r,c+r,c,r,rgb(hex),1,mat});}
void tube(V c,double rad,double height,int hex,Surface mat=paint){
 V r={rad,rad,height*.5};world.push_back({c-r,c+r,c,r,rgb(hex),2,mat});
}
const V origin[5]={{0,-6,0},{0,0,0},{-6,0,0},{6,0,0},{0,6,0}};
const V up={0,0,1};
struct Wall {
 V at,right,in;
 V local(double x,double y,double z)const{return at+right*x+in*y+up*z;}
 V size(double x,double y,double z)const{return {abs(right.x)*x+abs(in.x)*y,abs(right.y)*x+abs(in.y)*y,z};}
 void panel(double x,double y,double z,double w,double d,double h,int col,Surface mat=paint)const{
  box(local(x,y,z),size(w,d,h),col,mat);
 }
 void disk(double x,double y,double z,double r,int col,Surface mat=paint)const{
  sphere(local(x,y,z),size(r,.018,r),col,mat);
 }
 void wall(int col)const{
  panel(0,-.065,2.1,6,.13,4.2,col,plaster);
  panel(0,.015,.072,5.98,.04,.144,walnut,wood);
  panel(0,.082,4.08,6,.18,.17,oak,wood);
 }
 void frame(int style,double x=0,double w=3.42,double z=2.08)const{
  double h=w*.74;
  panel(x,.043,z,w+.08,.09,h+.08,walnut,wood);
  panel(x,.094,z,w,.025,h,cream);
  const int cs[]={brick,green,ochre,navy};
  panel(x,.114,z,w*.89,.016,h*.86,cs[style%4]);
  auto line=[&](double xx,double yy,double ww,double hh,int c,int layer){
   panel(x+w*xx,.13+.018*layer,z+h*yy,w*ww,.012,h*hh,c);
  };
  auto sun=[&](double xx,double yy,double r,int c,int layer){
   disk(x+w*xx,.13+.024*layer,z+h*yy,h*r,c);
  };
  switch(style%4){
   case 0:
    sun(.1,.076,.27,0xffdb8c,1);
    line(-.24,0,.19,.86,0x943d34,1);
    sun(.1,-.15,.22,navy,3);
    line(.1,-.25,.326,.32,navy,6);
    for(int j=0;j<6;j++)line(-.365+j*.036,-.21,.012,.39,cream,4);
    break;
   case 1:
    line(-.18,.04,.25,.6,navy,1);
    sun(-.06,.04,.29,0xc1d2a2,3);
    sun(-.055,.05,.185,green,5);
    sun(.19,-.15,.16,ochre,6);
    line(.20,.16,.018,.49,cream,5);
    break;
   case 2:
    sun(0,0,.356,brick,2);sun(0,0,.28,cream,4);sun(0,0,.197,brick,6);sun(0,0,.13,navy,8);
    line(-.26,-.108,.055,.62,navy,6);
    break;
   default:
    for(int i=0;i<5;i++){line(-.28+i*.125,-.14+i*.055,.087,.38,0x63978b,2);sun(-.28+i*.125,.05+i*.055,.059,0xffcc68,2);}
    line(0,-.33,.72,.025,cream,3);
  }
  panel(x+w*.38,.04,z-h*.5-.27,.28,.055,.12,0xe9d7b3);
  for(int i=0;i<3;i++)panel(x+w*.38-.026,.078,z-h*.5-.245-i*.019,.18-.025*i,.004,.004,navy);
 }
 void window(bool slats)const{
  panel(0,-.065,.34,6,.13,.68,chalk,plaster);
  panel(0,-.065,3.91,6,.13,.58,chalk,plaster);
  for(int s:{-1,1})panel(s*2.59,-.065,2.14,.82,.13,3.04,chalk,plaster);
  panel(0,.035,.69,4.69,.32,.105,oak,wood);
  for(int i=-2;i<=2;i++)panel(i*1.11,-.022,2.12,.064,.11,3,navy);
  panel(0,-.03,3.12,4.52,.09,.055,navy);
  if(slats)for(int i=-6;i<=6;i++)panel(i*.32,.28,2.188,.073,.25,3,oak,wood);
  panel(0,-3.75,2.93,5.8,.01,9,0xe1f3ed,glass);
  for(int i=0;i<8;i++){
   double x=(i-3.5)*.545,z=.5+noise(i,8)*1.75;
   sphere(local(x,-2.25-noise(0,i),z*.39),size(.92,.68,z),i%2?0x88a58a:0x668976,leaf);
  }
 }
 void bookshelf()const{
  panel(0,.14,1.79,4.95,.29,3.49,walnut,wood);
  for(int i=-2;i<=2;i++)panel(i*1.21,.27,1.8,.062,.54,3.52,oak,wood);
  for(int j=0;j<=6;j++)panel(0,.273,.12+j*.56,4.96,.56,.06,oak,wood);
  int colors[]={brick,green,ochre,cream,0x568492,0xb89d7b,navy};
  for(int i=0;i<4;i++)for(int j=0;j<6;j++){
   if((i+j)%4==1){
    sphere(local(-1.815+i*1.21,.365,.33+j*.56),size(.19,.12,.18),i%2?cream:green,stone);
    continue;
   }
   for(int k=0;k<10;k++){
    double h=.225+noise(i*11+k,j)*.21;
    double x=-2.322+i*1.21+k*.11;
    panel(x,.365,.15+j*.56+h*.5,.093,.25,h,colors[(int)(noise(9+i,k+j*10)*7)]);
   }
  }
 }
 void bench(int fabric)const{
  panel(0,1.18,.39,2.16,.65,.11,oak,wood);
  panel(0,1.18,.512,2.08,.63,.145,fabric,rug);
  for(double side:{-.8,.8})panel(side,1.18,.178,.11,.53,.356,walnut,wood);
 }
 void plant(double x,double y,double h)const{
  V center=local(x,y,0);
  tube(center+up*.24,.247,.48,brick,stone);tube(center+up*.48,.263,.055,0xc97a53,stone);
  tube(center+up*.5,.225,.02,0x46372d);
  for(int i=0;i<13;i++){
   double a=i*2.4,t=h*(.55+.45*noise(7,i));
   V o=center+V{cos(a),sin(a),0}*(.08+.175*noise(i,4));
   tube(o+up*(t*.5+.22),.014,t-.44,green,leaf);
   sphere(o+up*t,{.093+.10*abs(cos(a)),.083+.1*abs(sin(a)),.286+.22*noise(5,i)},i%3==1?0x497b60:i%3?0x315d46:0x73955f,leaf);
  }
 }
};
void make(){
 // Openings in the shared perimeter of the central room.
 for(int side=0;side<4;side++){
  V out=axis(side%2,side<2?1:-1),i=out*(-1),x=cross(up,i);
  Wall w{out*2.94,x,i};
  int col=(side==1||side==2)?0xe1c6a5:0xe4c3a4;
  for(int s:{-1,1}){
   w.panel(s*2.08,-.06,2.1,1.84,.12,4.2,col,plaster);
   w.panel(s*1.18,-.06,1.57,.095,.31,3.14,walnut,wood);
   w.panel(s*2.08,-.06,.077,1.84,.21,.154,walnut,wood);
   for(int j=0;j<4;j++)w.panel(s*(2.40+j*.143),-.056,2.05,.06,.24,4.10,oak,wood);
  }
  w.panel(0,-.06,3.61,2.32,.12,1.18,col,plaster);
  w.panel(0,-.06,3.07,2.47,.31,.13,walnut,wood);
  w.panel(0,-.067,4.04,5.8,.33,.22,oak,wood);
  w.frame((side+1)%4,-1.82,1.03,1.78);
  w.disk(1.83,.047,1.95,.36,side==1?brick:navy);
  w.disk(1.83,.082,1.95,.237,0xfbd093);
 }
 for(int room=0;room<5;room++){
  V o=origin[room];
  box(o+V{0,0,-.09},{6.02,6.02,.18},room==4?0xcdb89c:0xe4d5be,flooring);
  box(o+V{0,0,4.26},{6.1,6.1,.12},chalk,plaster);
  box(o+V{0,0,4.16},{3.7,3.72,.068},0xfff3d9,glass);
  for(int j=-3;j<=3;j++)box(o+V{j*.616,0,4.05},{.074,5.92,.162},oak,wood);
  for(int s:{-1,1})box(o+V{0,s*1.86,4.05},{5.9,.12,.16},oak,wood);
  if(room==1){
   tube({0,0,.018},1.75,.028,0xab6c51,rug);
   tube({0,0,.034},1.61,.012,0xe8c7a9,rug);
   tube({0,0,.043},1.55,.008,0xb45d44,rug);
   for(int i:{-1,1})for(int j:{-1,1}){
    V q={i*1.98,j*1.98,0};
    tube(q+up*1.95,.14,3.9,0xa65037,plaster);
    for(double h:{.14,3.79})tube(q+up*h,.212,.24,bronze,metal);
    tube(q+up*3.95,.293,.17,brick,stone);
   }
   continue;
  }
  V outward=unit(o),x=cross(outward,up);
  Wall back{o+outward*3,x,outward*(-1)},left{o-x*3,outward,x},right{o+x*3,outward*(-1),x*(-1)};
  if(room==0){
   back.wall(0xd8b997);back.frame(3);
   left.window(false);right.wall(chalk);right.frame(1);right.bench(0x35685e);
   back.plant(-2.06,.9,1.61);back.plant(2.1,.9,1.38);
  }else if(room==2){
   back.wall(0x516c64);back.bookshelf();left.window(false);right.wall(0xeac898);
   right.frame(3);right.bench(brick);left.bench(green);
   back.plant(-2.18,1.26,1.26);
   tube(o+up*.015,1.39,.025,0xcc9b57,rug);
  }else if(room==3){
   back.wall(0x285661);left.wall(0xe8ccb0);left.frame(0);
   right.window(false);back.plant(2,.84,1.62);
   V spot=o+outward*1.88;
   tube(spot+up*.395,.67,.79,0xe4d1ad,stone);
   tube(spot+up*.856,.55,.135,0x283c37,metal);
   sphere(spot+up*1.4525,{.53,.53,.53},0xd57443,stone);
   sphere(spot+up*2.2675,{.285,.285,.285},0xf3c16b,metal);
   for(int i=-2;i<=2;i++)back.panel(i*.41,.037,2.35,.042,.10,2.76,0x54868a);
  }else{
   back.wall(0xd6926e);back.frame(2,.0,3.73,2.23);
   left.window(true);right.wall(chalk);right.frame(1);right.bench(0x37665f);
   back.plant(2.06,.99,1.52);
   back.bench(0xaa6446);
   box(o+V{0,0,.016},{3.86,2.9,.024},0x55877d,rug);
  }
  for(int s:{-1,1}){
   V q=o+x*(1.31*s);
   tube(q+up*3.805,.012,.65,navy,metal);
   tube(q+up*3.49,.207,.14,bronze,metal);
   sphere(q+up*3.325,{.185,.185,.185},0xffdb92,bulb);
  }
 }
}
struct Node {V l,h;int begin,end,left,right;};
std::vector<Node> tree;
int build(int a,int b){
 V low=world[a].l,high=world[a].h;
 for(int k=a+1;k<b;k++){low=lo(low,world[k].l);high=hi(high,world[k].h);}
 int i=int(tree.size());
 tree.push_back({low,high,a,b,-1,-1});
 if(b-a>3){
  V range=high-low;
  int k=range.x>range.y?0:1;
  if(range.z>range[k])k=2;
  int m=(a+b)/2;
  std::nth_element(world.begin()+a,world.begin()+m,world.begin()+b,[k](const Obj&a,const Obj&b){return a.c[k]<b.c[k];});
  int l=build(a,m),r=build(m,b);
  tree[i].left=l;tree[i].right=r;
 }
 return i;
}
struct Ray{
 V p,d,inv;
 static double inverse(double x){return abs(x)<1e-11?1e18:1/x;}
 Ray(V p,V d):p(p),d(d),inv{inverse(d.x),inverse(d.y),inverse(d.z)}{}
};
struct Hit{double t;int id;V n;};
bool bounds(V l,V h,const Ray&r,double maxT,double& entry,int& k){
 V a=(l-r.p)*r.inv,b=(h-r.p)*r.inv;
 V near=lo(a,b),far=hi(a,b);
 k=near.x>near.y?0:1;
 if(near.z>near[k])k=2;
 entry=near[k];
 return entry<maxT && min(min(far.x,far.y),far.z)>=max(entry,.00001);
}
void test(int i,const Ray&r,Hit&h){
 const Obj&o=world[i];int k;double t;
 if(!bounds(o.l,o.h,r,h.t,t,k))return;
 if(!o.shape){
  if(t>1e-5)h={t,i,axis(k,r.d[k]>0?-1:1)};
  return;
 }
 V p=r.p-o.c;
 if(o.shape==1){
  V inv={1/o.r.x,1/o.r.y,1/o.r.z};
  V s=p*inv,d=r.d*inv;
  double a=dot(d,d),b=dot(d,s),det=b*b-a*(dot(s,s)-1);
  if(det>=0){
   t=(-b-std::sqrt(det))/a;
   if(t>1e-5 && t<h.t)h={t,i,unit((s+d*t)*inv)};
  }
 }else{
  double a=r.d.x*r.d.x+r.d.y*r.d.y,b=p.x*r.d.x+p.y*r.d.y,det=b*b-a*(p.x*p.x+p.y*p.y-o.r.x*o.r.x);
  if(a>1e-12 && det>=0){
   t=(-b-std::sqrt(det))/a;
   if(t>1e-5 && t<h.t && abs(p.z+t*r.d.z)<=o.r.z)h={t,i,unit({p.x+t*r.d.x,p.y+t*r.d.y,0})};
  }
  if(abs(r.d.z)>1e-12){
   double side=r.d.z>0?-1:1;
   t=(side*o.r.z-p.z)*r.inv.z;
   V v=p+r.d*t;
   if(t>1e-5 && t<h.t && v.x*v.x+v.y*v.y<=o.r.x*o.r.x)h={t,i,up*side};
  }
 }
}
void trace(const Ray&r,Hit&h,int ix=0){
 auto&n=tree[ix];
 int k;double a;
 if(!bounds(n.l,n.h,r,h.t,a,k))return;
 if(n.left<0){for(int i=n.begin;i<n.end;i++)test(i,r,h);return;}
 auto &l=tree[n.left],&u=tree[n.right];
 V v=(u.h+u.l)-(l.h+l.l);
 int a1=n.left,a2=n.right;
 if(dot(r.d,v)<0)std::swap(a1,a2);
 trace(r,h,a1);trace(r,h,a2);
}
double depth(V p,V d,double limit){
 Hit h{limit,-1,{}};trace(Ray(p,d),h);return h.t;
}
V albedo(const Obj&o,V p,V n){
 V col=o.color;
 double grit=noise(int(p.x*1100),int(p.y*1100),int(p.z*1100))-.5;
 switch(o.mat){
  case flooring:{
   double a=p.x*1.35,b=p.y*1.35;
   if(min(abs(fract(a)-.5),abs(fract(b)-.5))<.0028)return col*.68;
   double f=noise(int(std::floor(a+.5)),int(std::floor(b+.5)));
   return col*(.928+.093*f+.075*grit+.025*std::sin(30*a+sin(12*b)));
  }
  case rug:{
   double v=.96+.1*grit+.033*sin(220*p.x)*sin(250*p.y);
   if(o.shape==2){
    V q=p-o.c;
    double radius=std::hypot(q.x,q.y)/o.r.x;
    if(std::abs(radius-.86)<.009||abs(radius-.89)<.012)return rgb(cream);
    if(radius>.67&&radius<.78&&std::sin(45*atan2(q.y,q.x))>0)return col*1.42;
   }
   if(o.r.x>1.6&&abs(p.x)>1.67)return rgb(cream);
   return col*v;
  }
  case stone:return col*(.99+.16*grit+.028*cos(41*p.z+19*sin(2*p.y)+p.x));
  case wood:{
   V d=o.r;
   int k=d.x>d.y?0:1;if(d.z>d[k])k=2;
   const double t=p[k]*4,u=p[(k+1)%3]*85+p[(k+2)%3]*111;
   return col*(.96+.065*std::sin(u+.68*std::sin(t))+.08*grit+.045*std::cos(2.33*u+.8*std::sin(2*t)));
  }
  case leaf:return col*(1+.10*grit+.17*n.z);
  case plaster:return col*(1+.062*grit);
  default:return col;
 }
}
V shade(const Ray&r,int samples,int ix,int iy){
 Hit h={100,-1,{}};trace(r,h);
 if(h.id<0)return {1.64,1.86,1.95};
 const auto&o=world[h.id];
 V n=h.n,p=r.p+r.d*h.t,material=albedo(o,p,n);
 if(o.mat==glass)return material*(abs(h.n.z)<.1?1.58:1.73);
 if(o.mat==bulb)return material*2.4;
 V start=p+n*.00035;
 V tangent=unit(cross(n,abs(n.z)<.9?up:V{0,1,0})),bitangent=cross(n,tangent);
 double phi=2*PI*noise(ix,iy,9),oc=0;
 for(int j=0;j<samples;j++){
  double cosTheta=std::sqrt((j+.5)/samples),sinTheta=std::sqrt(1-cosTheta*cosTheta),a=phi+j*2.3999632297;
  V dir=tangent*(sinTheta*std::cos(a))+bitangent*(sinTheta*std::sin(a))+n*cosTheta;
  double t=depth(start,dir,1.48);
  oc+=t/(t+.32)*1.216;
 }
 double ao=oc/samples;
 V c=*std::min_element(origin,origin+5,[&](V a,V b){return dot(p-a,p-a)<dot(p-b,p-b);});
 V ceiling=c+up*4.04-p;
 double side=(1-clamp(abs(n.z)));
 double diffuse=max(0.,dot(n,unit(ceiling)));
 double window=max(0.,dot(n,unit({.7,.2,.64})));
 double occ=.28+.72*ao;
 V warm={1.04,1.,.94};
 V light=(warm*(.385+.055*side+.17*clamp(n.z)+.31*diffuse)+V{.82,.94,1.07}*(.09*window+.035))*occ;
 if(p.z>4.1 && n.z<0)light=light*1.32;
 // Soft local pools of light on the walls and a shaft of late sun through the roof.
 double wall=max(abs(p.x-c.x),abs(p.y-c.y));
 double pool=clamp((wall-1.45)*.86)*clamp(1-abs(p.z-2.5)*.29);
 light=light+warm*(pool*side*.3*ao);
 V sun=unit({-.48,.37,1});
 double ns=max(0.,dot(sun,n));
 if(ns>0 && (o.mat==flooring||o.mat==rug||o.mat==wood||o.mat==plaster||o.mat==stone)){
  double d=(4.11-p.z)/sun.z;V at=p+sun*d-c;
  double f=clamp((1.74-max(abs(at.x),abs(at.y)))*8.);
  if(d>.02 && f>0 && depth(start,sun,d)>=d-.015)
   light=light+V{.52,.42,.24}*(f*ns);
 }
 V half=unit(unit(ceiling)-r.d);
 double shine=std::pow(max(0.,dot(n,half)),o.mat==metal?32:48);
 double reflect=o.mat==metal?.44:o.mat==wood?.054:o.mat==flooring?.14:o.mat==stone?.09:.018;
 V result=material*light+warm*(reflect*shine*occ);
 double distanceFog=clamp(h.t/28)*.044;
 return result*(1-distanceFog)+V{.87,.9,.92}*distanceFog;
}
unsigned char display(double q){
 if(q>.72)q=.72+.28*(1-std::exp(-3.6*(q-.72)));
 return (unsigned char)std::lround(255*std::sqrt(clamp(q)));
}
int main(int argc,char**argv){
 if(argc<4){std::fprintf(stderr,"room 0..4, width 160..4096, AO samples 1..40, optional field of view (perspective preview)\n");return 2;}
 int room=atoi(argv[1]),W=atoi(argv[2]),S=atoi(argv[3]);
 if(room<0||room>=5||W<160||W>4096||W%2||S<1||S>40)return 2;
 make();build(0,int(world.size()));
 // Exterior leaf clusters and window fill panels must stay outside the other rooms.
 for(auto &obj:world)if((obj.mat==glass&&obj.r.z>1)||(obj.mat==leaf&&obj.r.z>.6)){
  for(V c:origin)if(abs(c.x-obj.c.x)<2.999+obj.r.x&&abs(c.y-obj.c.y)<2.999+obj.r.y){
   std::fprintf(stderr,"Window backdrop crosses into a room\n");return 5;
  }
 }
 for(int a=0;a<5;a++)for(int b=0;b<5;b++)if((a==1)!=(b==1)){
  V p=origin[a]+up*1.56,d=origin[b]-origin[a];
  if(depth(p,unit(d),6.01)<6){std::fprintf(stderr,"door blocked %d %d\n",a,b);return 3;}
 }
 std::fprintf(stderr,"%zu objects, %zu BVH nodes, all central door rays clear.\n",world.size(),tree.size());
 int H=W/2;double preview=argc>4?atof(argv[4]):0;
 std::printf("P6\n%d %d\n255\n",W,H);
 std::vector<unsigned char> row(W*3);
 V eye=origin[room]+up*1.56;
 for(int y=0;y<H;y++){
  double v=(.5-(y+.5)/H)*PI;
  for(int x=0;x<W;x++){
   double u=((x+.5)/W-.5)*2*PI;
   V dir{std::sin(u)*cos(v),std::cos(u)*cos(v),sin(v)};
   if(preview>0){
    double a=std::tan(preview*PI/360.);
    V front=room==1?V{0,1,0}:unit(origin[room]),right=cross(front,up);
    dir=unit(front+right*(a*u/PI)+up*(a*v/PI));
   }
   V col=shade(Ray(eye,dir),S,x,y);
   row[x*3]=display(col.x);row[x*3+1]=display(col.y);row[x*3+2]=display(col.z);
  }
  if(std::fwrite(row.data(),1,row.size(),stdout)!=row.size())return 4;
 }
}

// Sweep the complete scene. Separating axes are triangle normals and all
// edge cross products. Nonconvex primitives are conservatively enveloped.
#include <bits/stdc++.h>
using namespace std;
struct V{
 double x,y,z;
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return{y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
void axis(vector<V>&v,V a){
 double n=sqrt(a.dot(a));if(n<1e-12)return;
 a={a.x/n,a.y/n,a.z/n};
 for(auto b:v)if(abs(b.dot(a))>1-1e-12)return;
 v.push_back(a);
}
struct S{
 vector<V> p,n,e;V l{1e6,1e6,1e6},h{-1e6,-1e6,-1e6};int id;
 void read(int a,int b){
  p.resize(a);
  for(auto &v:p){
   cin>>v.x>>v.y>>v.z;
   l={min(l.x,v.x),min(l.y,v.y),min(l.z,v.z)};
   h={max(h.x,v.x),max(h.y,v.y),max(h.z,v.z)};
  }
  while(b--){
   int i,j,k;cin>>i>>j>>k;
   V u=p[i]-p[j],v=p[k]-p[j];
   axis(n,u.cross(v));axis(e,u);axis(e,v);axis(e,u-v);
  }
 }
};
constexpr double eps=.0001;
double depth(const S&a,const S&b){
 double m=1e6;
 auto test=[&](V d){
  double A=1e6,B=-1e6,C=1e6,D=-1e6;
  for(V x:a.p){double t=x.dot(d);A=min(A,t);B=max(B,t);}
  for(V x:b.p){double t=x.dot(d);C=min(C,t);D=max(D,t);}
  m=min({m,B-C,D-A});return m>=-eps;
 };
 for(V d:a.n)if(!test(d))return m;
 for(V d:b.n)if(!test(d))return m;
 for(V x:a.e)for(V y:b.e){
  V d=x.cross(y);double n=sqrt(d.dot(d));
  if(n>1e-9&&!test({d.x/n,d.y/n,d.z/n}))return m;
 }
 return m;
}
// Extrude a moving convex solid through the 11 m vertical interval in the
// camera shot. New faces are spanned by each original edge and the motion.
void travel(const vector<S>& shapes){
 ifstream f("travel.dat"); double run;
 if(!(f>>run))throw runtime_error("missing motion table");
 vector<int>kind(shapes.size());
 vector<int>moving,fixed;
 for(auto &v:shapes){
  if(!(f>>kind[v.id]))throw runtime_error("truncated motion table");
  if(kind[v.id]==1)moving.push_back(v.id);
  if(!kind[v.id]&&v.h.z>=17&&v.l.z<=37&&v.l.x<=-30&&v.h.y>=30)fixed.push_back(v.id);
 }
 ofstream out("travel-pairs.tsv");
 for(auto i:moving){
  S v=shapes[i];V direction{run,-run,1};
  for(auto e:v.e)axis(v.n,e.cross(direction));
  axis(v.e,direction);
  v.p.clear();
  for(double z:{-7.15,3.85})for(auto p:shapes[i].p)
   v.p.push_back({p.x+run*z,p.y-run*z,p.z+z});
  for(auto j:fixed){
   const S &b=shapes[j];
   if(b.h.x<v.l.x-run*7.15||b.l.x>v.h.x+run*3.85||
      b.h.y<v.l.y-run*3.85||b.l.y>v.h.y+run*7.15||
      b.h.z<v.l.z-7.15||b.l.z>v.h.z+3.85)continue;
   double d=depth(v,b);
   if(d>eps)out<<i<<'\t'<<j<<'\t'<<d<<'\n';
  }
 }
}
int main(){
 if(!freopen("shapes.dat","r",stdin))return 1;ios::sync_with_stdio(false);cin.tie(nullptr);
 vector<S>s;int a,b;while(cin>>a>>b){S v;v.id=s.size();v.read(a,b);s.push_back(move(v));}
 travel(s);
 sort(s.begin(),s.end(),[](auto&a,auto&b){return a.l.z<b.l.z;});
 ofstream out("pairs.tsv");long candidates=0,hits=0;
 vector<const S*>active;
 for(auto&v:s){
  int k=0;
  for(auto p:active){
   if(p->h.z<v.l.z-eps)continue;
   active[k++]=p;
   if(p->l.x>v.h.x+eps||v.l.x>p->h.x+eps||p->l.y>v.h.y+eps||v.l.y>p->h.y+eps)continue;
   ++candidates;double d=depth(*p,v);
   if(d>=-eps){out<<p->id<<'\t'<<v.id<<'\t'<<d<<'\n';++hits;}
  }
  active.resize(k);active.push_back(&v);
 }
 cout<<s.size()<<" primitives, "<<candidates<<" box candidates, "<<hits<<" contacts\n";
}

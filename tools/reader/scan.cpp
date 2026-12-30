// 印刷譜の1ページ(PGM) -> 五線・小節線・音符の玉。出力は1行1件のテキスト
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstring>
using namespace std; typedef vector<int> VI; static double OUT=1.09;
int W,H; vector<unsigned char> I,J; vector<unsigned char> F2; static inline int a2(int x,int y){return x>=0&&y>=0&&x<W&&y<H?F2[y*W+x]:0;} static inline int at(int x,int y){return x>=0&&y>=0&&x<W&&y<H?J[y*W+x]:0;}
static double PY(int p,double sp){double q=p<0?p*OUT:p>8?8+(p-8)*OUT:p;return 4*sp-q*sp/2;}
struct St{double t,sp;vector<float> dy;}; // t: 一番上の線, dy: 列ごとのずれ
int main(int c,char**v){ if(c>2)OUT=atof(v[2]);
  FILE*f=fopen(v[1],"rb"); int m; if(!f||fscanf(f,"P5 %d %d %d",&W,&H,&m)!=3) return 1; fgetc(f); I.resize(W*H); if(fread(I.data(),1,W*H,f)!=size_t(W*H)) return 1; fclose(f);
  int NS=c>3?atoi(v[3]):0;for(auto&p:I)p=p<(NS?175:140); double best=-1,sh=0;
  auto proj=[&](double s,VI&r){r.assign(H,0);for(int x=0;x<W;x+=3){int d=int(lround(s*(x-W/2)));for(int y=0;y<H;y++){int q=y+d;if(q>=0&&q<H)r[y]+=I[q*W+x];}}};
  for(double s=-.02;s<=.0201;s+=.0005){VI r;proj(s,r);double e=0;for(int y=1;y<H;y++){double d=r[y]-r[y-1];e+=d*d;}if(e>best){best=e;sh=s;}}
  J.assign(W*H,0);for(int x=0;x<W;x++){int d=int(lround(sh*(x-W/2)));for(int y=0;y<H;y++){int q=y+d;if(q>=0&&q<H)J[y*W+x]=I[q*W+x];}}
  VI r(H,0);for(int y=0;y<H;y++)for(int x=0;x<W;x++)r[y]+=J[y*W+x];
  // 五線: 間隔 sp のくし形で探す
  double SP=0,bs=-1;for(double sp=8;sp<30;sp+=.1){double s=0;for(int y=0;y+int(4*sp)<H;y++){int k=W;for(int j=0;j<5;j++){int q=int(lround(y+j*sp));int a=max(r[q],max(q?r[q-1]:0,q+1<H?r[q+1]:0));k=min(k,a);}if(k>W*.35)s+=k;}if(s>bs){bs=s;SP=sp;}}
  if(NS)SP=13.6;vector<St> S;{vector<pair<double,pair<double,double>>> C;for(double sp=SP*.94;sp<=SP*1.06;sp+=.1)for(int y=1;y+int(4*sp)+1<H;y++){double k=1e9,t=0;for(int j=0;j<5;j++){int q=int(lround(y+j*sp));double a=max(r[q],max(r[q-1],r[q+1]));k=min(k,a);t+=r[q];}if(NS){double g=0;for(int j=0;j<4;j++){int q=int(lround(y+(j+.5)*sp));g+=r[q];}g+=r[max(0,int(lround(y-.5*sp)))]+r[min(H-1,int(lround(y+4.5*sp)))];C.push_back({k*2+t/5-g/8,{double(y),sp}});}else if(k>W*.22)C.push_back({k*2+t/5,{double(y),sp}});}
   sort(C.rbegin(),C.rend());for(auto&q:C){bool ok=true;if(NS&&int(S.size())>=NS)break;for(auto&s:S)if(fabs(s.t-q.second.first)<5.2*SP)ok=false;if(ok){S.push_back({q.second.first,q.second.second,{}});if(NS)fprintf(stderr,"%.0f:%.0f ",q.second.first,q.first);}}sort(S.begin(),S.end(),[](const St&a,const St&b){return a.t<b.t;});}
  F2=J;{ // 小さな白い穴（白い玉の中）を塗りつぶす
    vector<char> seen(W*H,0);VI q;const int lim=int(.62*SP*SP);for(int i=0;i<W*H;i++)if(!J[i]&&!seen[i]){q.clear();q.push_back(i);seen[i]=1;int x0=W,x1=0,y0=H,y1=0;for(size_t k=0;k<q.size();k++){int x=q[k]%W,y=q[k]/W;x0=min(x0,x);x1=max(x1,x);y0=min(y0,y);y1=max(y1,y);const int nb[4][2]={{1,0},{-1,0},{0,1},{0,-1}};for(auto&d:nb){int X=x+d[0],Y=y+d[1];if(X<0||Y<0||X>=W||Y>=H)continue;int j=Y*W+X;if(!J[j]&&!seen[j]){seen[j]=1;q.push_back(j);}}}
      if(int(q.size())<=lim&&x1-x0<1.3*SP&&y1-y0<.95*SP)for(int j:q)F2[j]=1;}}
  const int B=int(3*SP);
  for(auto&s:S){int n=W/B+1;vector<double> o(n,0);double p=0;int mid=n/2;vector<int> ord;for(int i=mid;i<n;i++)ord.push_back(i);for(int i=mid-1;i>=0;i--)ord.push_back(i);
    for(int i:ord){if(i==mid-1)p=o[mid];double b=-1,bd=p;for(double d=p-.18*SP;d<=p+.18*SP+.01;d+=.5){double e=0;for(int j=0;j<5;j++){int y=int(lround(s.t+j*s.sp+d));for(int x=i*B;x<min(W,(i+1)*B);x++)e+=at(x,y);}e-=fabs(d-p)*.6;if(e>b){b=e;bd=d;}}if(b>B*1.8)p=bd;o[i]=p;}
    s.dy.resize(W);for(int x=0;x<W;x++){double u=double(x)/B-.5;int a=max(0,min(n-1,int(floor(u))));int b=min(n-1,a+1);double w=min(1.,max(0.,u-a));s.dy[x]=o[a]*(1-w)+o[b]*w;}}
  printf("page %d %d sp %.2f shear %.4f staves %d\n",W,H,SP,sh,int(S.size()));
  // 小節線: 五線を上から下まで貫く黒い列
  for(size_t k=0;k<S.size();k++){auto&s=S[k];int a=W,b=0;for(int x=0;x<W;x++){int q=0;for(int j=0;j<5;j++){int y=int(lround(s.t+s.dy[x]+j*s.sp));q+=at(x,y)|at(x,y-1)|at(x,y+1);}if(q>=4){a=min(a,x);b=max(b,x);}}
    printf("staff %zu %.1f %.2f %d %d\n",k,s.t,s.sp,a,b);
    vector<char> col(W,0);for(int x=1;x<W-1;x++){int y0=int(lround(s.t+s.dy[x])),y1=int(lround(s.t+s.dy[x]+4*s.sp)),n=0;for(int y=y0;y<=y1;y++)n+=at(x,y)|at(x-1,y)|at(x+1,y);col[x]=n>=.96*(y1-y0+1);}
    printf("cols");for(int x=0;x<W;){if(!col[x]){x++;continue;}int e=x;while(e<W&&col[e])e++;printf(" %d-%d",x,e-1);x=e;}puts("");
    // 玉: 塗りつぶし（だ円の中が黒い）と、白玉（ふちが黒く中が白い）
    const double sp=s.sp;struct Hd{double x;int p;double sc;int t;};vector<Hd> L;
    for(int p=-9;p<=17;p++)for(int x=a;x<b;x++){int yb=0;double bsc=0;int bt=0;
      for(int o=-int(.16*sp);o<=int(.16*sp);o++){double yc=s.t+s.dy[x]+PY(p,sp)+o;
        if(!a2(x-int(.3*sp),int(yc))||!a2(x+int(.3*sp),int(yc)))continue;
        int n=0,k1=0;for(int dy=-int(.36*sp);dy<=int(.36*sp);dy++)for(int dx=-int(.52*sp);dx<=int(.52*sp);dx+=2){double u=dx*.94-dy*.34,w=dx*.34+dy*.94;if(u*u/(.27*sp*sp)+w*w/(.125*sp*sp)>1)continue;n++;k1+=a2(x+dx,int(lround(yc+dy)));}
        double sc=double(k1)/n-.0*abs(o);if(sc>bsc){bsc=sc;yb=o;bt=1;}}
      if(bt&&bsc>.93){int w=0,n=0;double yc=s.t+s.dy[x]+PY(p,sp)+yb;for(int dy=-int(.36*sp);dy<=int(.36*sp);dy++)for(int dx=-int(.4*sp);dx<=int(.4*sp);dx++){n++;w+=!at(x+dx,int(lround(yc+dy)));}int N2=0,k2=0;for(int dy=-int(.5*sp);dy<=int(.5*sp);dy++)for(int dx=-int(.7*sp);dx<=int(.7*sp);dx++){double u=dx*.94-dy*.34,q=dx*.34+dy*.94;if(u*u/(.44*sp*sp)+q*q/(.2*sp*sp)>1)continue;N2++;k2+=a2(x+dx,int(lround(yc+dy)));}double big=double(k2)/N2-.012*abs(yb);if(big>.8)L.push_back({double(x),p,big,w>.16*n?2:1});}
}
    vector<Hd> R;for(auto&h:L){if(!R.empty()&&R.back().p==h.p&&h.x-R.back().x<.6*sp){if(h.sc>R.back().sc)R.back()=h;}else R.push_back(h);}
    sort(L.begin(),L.end(),[](const Hd&a,const Hd&b){return a.sc>b.sc;});vector<Hd> K;for(auto&h:L){bool ok=true;for(auto&g:K)if(fabs(g.x-h.x)<.75*sp&&abs(g.p-h.p)<=1){ok=false;break;}if(ok)K.push_back(h);}
    sort(K.begin(),K.end(),[](const Hd&a,const Hd&b){return a.x<b.x;});printf("heads");for(auto&h:K)printf(" %.0f:%d:%d:%.2f",h.x,h.p,h.t,h.sc);puts("");printf("raw");for(auto&h:R)if(h.sc>.84)printf(" %.0f:%d:%.2f",h.x,h.p,h.sc);puts("");}
}

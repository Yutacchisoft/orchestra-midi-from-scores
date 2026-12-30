// 紙の曲がりを伸ばす: 縦の細い帯ごとに横線の並びを隣の帯と比べ、上下のずれを（高さの区画ごとに）打ち消す。 dewarp 入力.pgm 出力.pgm
#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int main(int c,char**v){int W,H,m;FILE*f=fopen(v[1],"rb");if(!f||fscanf(f,"P5 %d %d %d",&W,&H,&m)!=3)return 1;fgetc(f);vector<unsigned char>I(W*H),O(W*H,255);if(fread(I.data(),1,W*H,f)!=size_t(W*H))return 1;fclose(f);
 const int B=60,N=W/B,K=9;vector<vector<double>>P(N,vector<double>(H,0));for(int i=0;i<N;i++)for(int y=0;y<H;y++)for(int x=i*B;x<(i+1)*B;x++)P[i][y]+=I[y*W+x]<140;
 // 太い横棒より細い線を重んじる: 上下の平均を引く
 for(auto&p:P){vector<double>q=p;for(int y=0;y<H;y++){p[y]=min(1.,q[y]/B);}}
 vector<vector<double>>D(N,vector<double>(K,0));int mid=N/2;double bh=double(H)/(K-1);
 auto at=[&](int i,double y){int a=int(floor(y));double w=y-a;if(a<0||a+1>=H)return 0.;return P[i][a]*(1-w)+P[i][a+1]*w;};
 for(int dir=-1;dir<=1;dir+=2){vector<vector<double>>R(K);for(int k=0;k<K;k++){R[k].assign(H,0);for(int y=0;y<H;y++)R[k][y]=P[mid][y];}
  for(int i=mid+dir;i>=0&&i<N;i+=dir){vector<double>d(K),conf(K);for(int k=0;k<K;k++){int y0=max(0,int((k-.75)*bh)),y1=min(H,int((k+.75)*bh));double p=D[i-dir][k],b=-1,bd=p;for(double t=p-3;t<=p+3.01;t+=.25){double e=0;for(int y=y0;y<y1;y++)e+=R[k][y]*at(i,y+t);e*=1-.01*fabs(t-p);if(e>b){b=e;bd=t;}}d[k]=bd;}
   for(int k=0;k<K;k++){double a=d[max(0,k-1)],b=d[k],e=d[min(K-1,k+1)];double md=max(min(a,b),min(max(a,b),e));D[i][k]=md;}
   for(int k=0;k<K;k++)for(int y=0;y<H;y++)R[k][y]=.8*R[k][y]+.2*at(i,y+D[i][k]);}}
 for(int x=0;x<W;x++){double u=double(x)/B-.5;int a=max(0,min(N-1,int(floor(u)))),b=min(N-1,a+1);double w=min(1.,max(0.,u-a));for(int y=0;y<H;y++){double z=y/bh;int k=min(K-2,int(z));double q=z-k;double d=(D[a][k]*(1-q)+D[a][k+1]*q)*(1-w)+(D[b][k]*(1-q)+D[b][k+1]*q)*w;double s=y+d;int t=int(floor(s));double r=s-t;if(t>=0&&t+1<H)O[y*W+x]=(unsigned char)(I[t*W+x]*(1-r)+I[(t+1)*W+x]*r+.5);}}
 f=fopen(v[2],"wb");fprintf(f,"P5\n%d %d\n255\n",W,H);fwrite(O.data(),1,W*H,f);fclose(f);double mx=0;for(auto&q:D)for(double z:q)mx=max(mx,fabs(z));fprintf(stderr,"最大のずれ %.1f\n",mx);}

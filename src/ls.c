// Generic local search: find S ⊆ {1..n}, |S| = v, containing no forbidden support (SAT side only; proves nothing
// when it fails). Input file (from src/export.py): line 1 "n v", then one support per line (numbers, 0 = end).
// usage: ./ls FILE seconds seed [must]     must = 1 forces n ∈ S (sound when v = a(n-1)+1)
// Moves: tabu swap out/in minimising the number of violated supports (support fully inside S).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

int n, v, m, must;
int *sup_start, *sup_len, *sup_el;            // supports
int **inc, *ninc;                              // supports containing each element
int *cnt;                                       // how many elements of each support are in S
int *inS, *tabu;

int viol_if_add(int x){ int d=0; for(int k=0;k<ninc[x];k++){int s=inc[x][k]; if(cnt[s]==sup_len[s]-1) d++;} return d; }
int viol_if_rem(int x){ int d=0; for(int k=0;k<ninc[x];k++){int s=inc[x][k]; if(cnt[s]==sup_len[s]) d++;} return d; }

int main(int argc, char **argv){
  if(argc < 4){ fprintf(stderr,"usage: ls FILE seconds seed [must]\n"); return 2; }
  FILE *f = fopen(argv[1],"r"); double secs = atof(argv[2]); rs ^= (unsigned long long)atoll(argv[3]) * 2654435761ULL + 1;
  must = argc > 4 ? atoi(argv[4]) : 0;
  if(fscanf(f,"%d %d",&n,&v)!=2) return 2;
  int cap = 1<<20, used = 0, mcap = 1<<16; m = 0;
  sup_el = malloc(sizeof(int)*cap); sup_start = malloc(sizeof(int)*mcap); sup_len = malloc(sizeof(int)*mcap);
  int x, cur = 0; sup_start[0] = 0;
  while(fscanf(f,"%d",&x)==1){
    if(x==0){ if(cur){ if(m+1>=mcap){mcap*=2; sup_start=realloc(sup_start,sizeof(int)*mcap); sup_len=realloc(sup_len,sizeof(int)*mcap);}
                       sup_len[m]=cur; m++; sup_start[m]=used; cur=0; } continue; }
    if(used>=cap){cap*=2; sup_el=realloc(sup_el,sizeof(int)*cap);} sup_el[used++]=x; cur++;
  }
  fclose(f);
  ninc = calloc(n+1,sizeof(int)); inc = malloc(sizeof(int*)*(n+1));
  for(int s=0;s<m;s++) for(int k=0;k<sup_len[s];k++) ninc[sup_el[sup_start[s]+k]]++;
  for(int i=1;i<=n;i++){ inc[i]=malloc(sizeof(int)*(ninc[i]+1)); ninc[i]=0; }
  for(int s=0;s<m;s++) for(int k=0;k<sup_len[s];k++){ int e=sup_el[sup_start[s]+k]; inc[e][ninc[e]++]=s; }
  cnt = calloc(m,sizeof(int)); inS = calloc(n+1,sizeof(int)); tabu = calloc(n+1,sizeof(int));
  clock_t t0 = clock(); long long it = 0; int best = 1<<30;
  while((double)(clock()-t0)/CLOCKS_PER_SEC < secs){
    memset(cnt,0,sizeof(int)*m); memset(inS,0,sizeof(int)*(n+1)); memset(tabu,0,sizeof(int)*(n+1));
    int size = 0, viol = 0;
    if(must){ inS[n]=1; size=1; for(int k=0;k<ninc[n];k++) cnt[inc[n][k]]++; }
    while(size < v){ int y = 1 + rnd()%n; if(inS[y]) continue; viol += viol_if_add(y); inS[y]=1; size++;
                     for(int k=0;k<ninc[y];k++) cnt[inc[y][k]]++; }
    for(long long step=0; step<5000000 && viol>0; step++, it++){
      if((step & 4095)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC >= secs) break;
      // best removal (not n if must), then best addition, tabu on recently moved elements
      int br=-1, bd=-1, ba=-1, bad=1<<30;
      for(int y=1;y<=n;y++) if(inS[y] && !(must && y==n) && tabu[y]<=step){ int d=viol_if_rem(y); if(d>bd || (d==bd && rnd()&1)){bd=d;br=y;} }
      if(br<0) break;
      inS[br]=0; for(int k=0;k<ninc[br];k++) cnt[inc[br][k]]--; viol-=bd;
      for(int y=1;y<=n;y++) if(!inS[y] && y!=br && tabu[y]<=step){ int d=viol_if_add(y); if(d<bad || (d==bad && rnd()&1)){bad=d;ba=y;} }
      if(rnd()%100 < 3){ do{ ba = 1 + rnd()%n; } while(inS[ba] || ba==br); bad = viol_if_add(ba); }
      inS[ba]=1; for(int k=0;k<ninc[ba];k++) cnt[inc[ba][k]]++; viol+=bad;
      tabu[br] = step + 3 + rnd()%7; tabu[ba] = step + 1 + rnd()%3;
      if(viol<best) best=viol;
    }
    if(viol==0){
      printf("FOUND n=%d size=%d steps=%lld\n", n, v, it);
      for(int y=1;y<=n;y++) if(inS[y]) printf("%d ", y);
      printf("\n"); return 0;
    }
  }
  printf("NOTFOUND n=%d v=%d best_violations=%d steps=%lld\n", n, v, best, it);
  return 1;
}

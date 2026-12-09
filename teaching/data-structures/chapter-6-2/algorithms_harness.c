/* 教學整合測試：依原pp.7/8/14/22/34/37核心補齊型別、建圖與邊界。
 * 不代表原圖片片段可獨立編譯。拓樸保留count作棧鏈；失敗改回傳。
 * Dijkstra改成n輪並檢查不可達；Floyd對無窮值設防。 */
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
enum { N=9, INF=1000000 };
typedef struct node { int vertex, duration; struct node *link; } node;
typedef node *node_pointer;
typedef struct { int count; node_pointer link; } hdnodes;
typedef struct { int u,v,w; } edge;
static int choose(const int distance[], int n, const short found[]) {
    int min=INT_MAX, minpos=-1;
    for (int i=0;i<n;i++) if(distance[i]<min && !found[i]) {
        min=distance[i];minpos=i;
    }
    return minpos;
}
static void shortestpath(int v, int cost[N][N], int distance[], int n, short found[]) {
    for(int i=0;i<n;i++){found[i]=0;distance[i]=cost[v][i];}
    distance[v]=0;found[v]=1;
    for(int i=0;i<n;i++) {
        int u=choose(distance,n,found);
        if(u<0 || distance[u]>=INF)break;
        found[u]=1;
        for(int w=0;w<n;w++)if(!found[w] && cost[u][w]<INF)
            if(distance[u]+cost[u][w]<distance[w])distance[w]=distance[u]+cost[u][w];
    }
}
static void allcosts(int cost[N][N], int d[N][N], int n) {
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)d[i][j]=cost[i][j];
    for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)
        if(d[i][k]<INF && d[k][j]<INF && d[i][k]+d[k][j]<d[i][j])d[i][j]=d[i][k]+d[k][j];
}
static void initcost(int c[N][N]){for(int i=0;i<N;i++)for(int j=0;j<N;j++)c[i][j]=i==j?0:INF;}
static void build(hdnodes graph[],node nodes[],int n,const edge edges[],int e,int reverse) {
    for(int i=0;i<n;i++){graph[i].count=0;graph[i].link=NULL;}
    for(int i=e-1;i>=0;i--){int u=reverse?edges[i].v:edges[i].u,v=reverse?edges[i].u:edges[i].v;
        nodes[i].vertex=v;nodes[i].duration=edges[i].w;nodes[i].link=graph[u].link;graph[u].link=&nodes[i];graph[v].count++;
    }
}
static int topsort(hdnodes graph[],int n,int out[],int times[],int backward) {
    int top=-1;
    for(int i=0;i<n;i++)if(!graph[i].count){graph[i].count=top;top=i;}
    for(int i=0;i<n;i++) {
        if(top==-1)return 0;
        int j=top;top=graph[top].count;out[i]=j;
        for(node_pointer ptr=graph[j].link;ptr;ptr=ptr->link){
            int k=ptr->vertex;graph[k].count--;
            if(!graph[k].count){graph[k].count=top;top=k;}
            if(times){int candidate=times[j]+(backward?-ptr->duration:ptr->duration);
                if((!backward && times[k]<candidate)||(backward && times[k]>candidate))times[k]=candidate;
            }
        }
    }
    return 1;
}
int main(void) {
    int c[N][N],d[N][N],dist[N];short found[N];initcost(c);
    const int orig[6][6]={{0,50,10,INF,45,INF},{INF,0,15,INF,10,INF},{20,INF,0,15,INF,INF},{INF,20,INF,0,35,INF},{INF,INF,30,INF,0,INF},{INF,INF,INF,3,INF,0}};
    for(int version=0;version<2;version++){
        for(int i=0;i<6;i++)for(int j=0;j<6;j++)c[i][j]=orig[i][j];
        if(version){c[4][2]=INF;c[4][3]=30;}
        allcosts(c,d,6);
        for(int s=0;s<6;s++){shortestpath(s,c,dist,6,found);for(int v=0;v<6;v++)assert(dist[v]==d[s][v]);}
        shortestpath(0,c,dist,6,found);const int expected[]={0,45,10,25,45,INF};
        assert(memcmp(dist,expected,sizeof expected)==0);assert(!found[5]);
    }
    initcost(c);c[0][1]=0;c[1][2]=0;shortestpath(0,c,dist,3,found);assert(dist[2]==0);
    initcost(c);shortestpath(0,c,dist,1,found);assert(dist[0]==0 && found[0]);
    const int sm[3][3]={{0,4,11},{6,0,2},{3,INF,0}},ans[3][3]={{0,4,6},{5,0,2},{3,7,0}};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)c[i][j]=sm[i][j];
    allcosts(c,d,3);for(int i=0;i<3;i++)for(int j=0;j<3;j++)assert(d[i][j]==ans[i][j]);
    initcost(c);c[0][1]=-2;c[1][2]=3;allcosts(c,d,3);assert(d[0][2]==1 && d[2][0]==INF);
    hdnodes g[N];node pool[16];int out[N];
    const edge top[]={{0,1,0},{0,2,0},{0,3,0},{1,4,0},{2,4,0},{2,5,0},{3,5,0},{3,4,0}};
    build(g,pool,6,top,8,0);assert(topsort(g,6,out,NULL,0));const int order[]={0,3,2,5,1,4};assert(memcmp(out,order,sizeof order)==0);
    const edge cycle[]={{0,1,0},{1,0,0}};build(g,pool,2,cycle,2,0);assert(!topsort(g,2,out,NULL,0));
    build(g,pool,3,cycle,0,0);assert(topsort(g,3,out,NULL,0));build(g,pool,0,cycle,0,0);assert(topsort(g,0,out,NULL,0));
    const edge aoe[]={{0,1,6},{0,2,4},{0,3,5},{1,4,1},{2,4,1},{3,5,2},{4,6,9},{4,7,7},{5,7,4},{6,8,2},{7,8,4}};
    int earliest[N]={0},latest[N];build(g,pool,9,aoe,11,0);assert(topsort(g,9,out,earliest,0));
    const int ee[]={0,6,4,5,7,7,16,14,18},ll[]={0,6,6,8,7,10,16,14,18},slack[]={0,2,3,0,2,3,0,0,3,0,0};
    assert(memcmp(earliest,ee,sizeof ee)==0);for(int i=0;i<N;i++)latest[i]=earliest[8];
    build(g,pool,9,aoe,11,1);assert(topsort(g,9,out,latest,1));assert(memcmp(latest,ll,sizeof ll)==0);
    for(int i=0;i<11;i++)assert(latest[aoe[i].v]-aoe[i].w-earliest[aoe[i].u]==slack[i]);
    puts("PASS: both six-vertex variants/all sources; unreachable, zero and single vertex; Floyd/negative DAG; stack topological/cycle/isolated/empty; AOE E/L and 11 slacks");
    return 0;
}

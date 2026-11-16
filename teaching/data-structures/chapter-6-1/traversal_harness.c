/* Teaching integration test: source DFS/BFS bodies plus locally supplied types,
   adjacency construction and linked queue. Not the missing Chapter 4 library. */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#define MAX_VERTICES 50
#define TRUE 1
typedef struct node { int vertex; struct node *link; } Node;
typedef Node *node_pointer;
typedef struct queue_node { int vertex; struct queue_node *link; } QueueNode;
typedef QueueNode *queue_pointer;
static node_pointer graph[MAX_VERTICES];
static Node pool[300];
static int used, n;
static short int visited[MAX_VERTICES];
static void addq(queue_pointer *front, queue_pointer *rear, int v) {
    queue_pointer q = malloc(sizeof *q); assert(q);
    q->vertex=v; q->link=NULL;
    if (!*front) *front=q; else (*rear)->link=q;
    *rear=q;
}
static int deleteq(queue_pointer *front) {
    queue_pointer q=*front; assert(q);
    int v=q->vertex; *front=q->link; free(q); return v;
}
static void dfs(int v) {
    node_pointer w;
    visited[v]=TRUE;
    printf("%5d",v);
    for (w=graph[v];w;w=w->link)
        if (!visited[w->vertex]) dfs(w->vertex);
}
static void bfs(int v) {
    node_pointer w;
    queue_pointer front,rear;
    front=rear=NULL;
    printf("%5d",v);
    visited[v]=TRUE;
    addq(&front,&rear,v);
    while (front) {
        v=deleteq(&front);
        for (w=graph[v];w;w=w->link)
            if (!visited[w->vertex]) {
                printf("%5d",w->vertex);
                addq(&front,&rear,w->vertex);
                visited[w->vertex]=TRUE;
            }
    }
}
static void init(int count) {
    n=count;used=0;
    for(int i=0;i<MAX_VERTICES;i++){graph[i]=NULL;visited[i]=0;}
}
static void clear_visited(void){for(int i=0;i<n;i++)visited[i]=0;}
static void append(int u,int v){
    assert(used<300);Node *x=&pool[used++];x->vertex=v;x->link=NULL;
    Node **slot=&graph[u];while(*slot)slot=&(*slot)->link;*slot=x;
}
static void edge(int u,int v){append(u,v);append(v,u);}
static void connected(void){for(int i=0;i<n;i++)if(!visited[i]){dfs(i);putchar('\n');}}
int main(void){
    init(8);
    const int rows[8][5]={{1,2,-1},{0,3,4,-1},{0,5,6,-1},{1,7,-1},{1,7,-1},{2,7,-1},{2,7,-1},{3,4,5,6,-1}};
    for(int u=0;u<8;u++)for(int j=0;rows[u][j]>=0;j++)append(u,rows[u][j]);
    dfs(0);putchar('\n');clear_visited();bfs(0);putchar('\n');
    for(int i=0;i<8;i++)assert(visited[i]);
    init(1);dfs(0);putchar('\n');clear_visited();bfs(0);putchar('\n');
    init(5);edge(0,1);edge(1,2);edge(2,0);edge(3,4);connected();
    init(0);connected(); /* Empty graph must not call dfs(0). */
    puts("C harness assertions passed");
    return 0;
}

from pathlib import Path
import json,math,itertools,random
U=Path(__file__).resolve().parent
INF=math.inf
matrix=[[0,50,10,INF,45,INF],[INF,0,15,INF,10,INF],[20,INF,0,15,INF,INF],[INF,20,INF,0,35,INF],[INF,INF,30,INF,0,INF],[INF,INF,INF,3,INF,0]]
picture=[r[:] for r in matrix];picture[4][2]=INF;picture[4][3]=30
small=[[0,4,11],[6,0,2],[3,INF,0]]
topo_adj=[[1,2,3],[4],[4,5],[5,4],[],[]]
aoe=[(0,1,6),(0,2,4),(0,3,5),(1,4,1),(2,4,1),(3,5,2),(4,6,9),(4,7,7),(5,7,4),(6,8,2),(7,8,4)]
def dijkstra(c,s):
 n=len(c);d=c[s][:];d[s]=0;found={s};states=[dict(label='初始化並定案來源',chosen=s,distance=d[:],found=sorted(found),changes=[])]
 while len(found)<n:
  candidates=[i for i in range(n) if i not in found]
  u=min(candidates,key=lambda i:(d[i],i))
  if d[u]==INF:break
  found.add(u);changes=[]
  for v in candidates:
   if v not in found and c[u][v]!=INF and d[u]+c[u][v]<d[v]:
    old=d[v];d[v]=d[u]+c[u][v];changes.append(dict(vertex=v,old=old,new=d[v],via=u))
  states.append(dict(label=f'定案 {u}，鬆弛出邊',chosen=u,distance=d[:],found=sorted(found),changes=changes))
 return states
def floyd(c):
 d=[r[:] for r in c];states=[dict(k=-1,distance=[r[:] for r in d],changes=[])]
 for k in range(len(c)):
  changes=[]
  for i in range(len(c)):
   for j in range(len(c)):
    if d[i][k]!=INF and d[k][j]!=INF and d[i][k]+d[k][j]<d[i][j]:
     old=d[i][j];d[i][j]=d[i][k]+d[k][j];changes.append(dict(i=i,j=j,old=old,new=d[i][j]))
  states.append(dict(k=k,distance=[r[:] for r in d],changes=changes))
 return states
def topo(adj):
 n=len(adj);cnt=[0]*n
 for row in adj:
  for v in row:cnt[v]+=1
 stack=[i for i in range(n) if cnt[i]==0];out=[];states=[dict(chosen=None,output=[],stack=stack[::-1],counts=cnt[:])]
 while stack:
  u=stack.pop();out.append(u)
  for v in adj[u]:
   cnt[v]-=1
   if cnt[v]==0:stack.append(v)
  states.append(dict(chosen=u,output=out[:],stack=stack[::-1],counts=cnt[:]))
 return states,len(out)==n
def schedule(n,edges):
 adj=[[] for _ in range(n)];rev=[[] for _ in range(n)]
 for u,v,w in edges:adj[u].append((v,w));rev[v].append((u,w))
 ts,ok=topo([[v for v,w in r] for r in adj]);assert ok
 order=ts[-1]['output'];e=[0]*n;forward=[dict(chosen=None,times=e[:],stack=ts[0]['stack'])]
 for ix,u in enumerate(order):
  for v,w in adj[u]:e[v]=max(e[v],e[u]+w)
  forward.append(dict(chosen=u,times=e[:],stack=ts[ix+1]['stack']))
 rt,ok=topo([[v for v,w in r] for r in rev]);assert ok
 l=[e[-1]]*n;back=[dict(chosen=None,times=l[:],stack=rt[0]['stack'])]
 for ix,u in enumerate(rt[-1]['output']):
  for v,w in rev[u]:l[v]=min(l[v],l[u]-w)
  back.append(dict(chosen=u,times=l[:],stack=rt[ix+1]['stack']))
 activities=[dict(id=i,u=u,v=v,duration=w,early=e[u],late=l[v]-w,slack=l[v]-w-e[u]) for i,(u,v,w) in enumerate(edges)]
 return dict(edges=edges,earliest=e,latest=l,forward=forward,backward=back,activities=activities)
def exhaustive(c,s):
 # Independent simple-path enumeration, for nonnegative examples and DAGs.
 best=[INF]*len(c)
 def walk(u,total,seen):
  best[u]=min(best[u],total)
  for v,w in enumerate(c[u]):
   if v not in seen and w!=INF:walk(v,total+w,seen|{v})
 walk(s,0,{s});return best
checks=[]
for c in [matrix,picture]:
 for s in range(6):assert dijkstra(c,s)[-1]['distance']==exhaustive(c,s)
assert dijkstra(matrix,0)[-1]['distance']==[0,45,10,25,45,INF]
assert [x['chosen'] for x in dijkstra(matrix,0)]==[0,2,3,1,4]
assert dijkstra(matrix,4)[-1]['distance']!=dijkstra(picture,4)[-1]['distance']
checks.append('原六點圖與矩陣分開，六個來源各自與枚舉簡單路徑交叉驗證；同分順序與不可達5')
assert floyd(small)[-1]['distance']==[[0,4,6],[5,0,2],[3,7,0]]
assert [x['distance'][2][1] for x in floyd(small)]==[INF,7,7,7]
negative=[[0,1,INF],[-2,0,1],[INF,INF,0]];assert any(floyd(negative)[-1]['distance'][i][i]<0 for i in range(3))
rng=random.Random(20261125)
for trial in range(120):
 n=5;c=[[0 if i==j else INF for j in range(n)] for i in range(n)]
 for i in range(n):
  for j in range(n):
   if i!=j and rng.random()<.35:c[i][j]=rng.randrange(0,20)
 f=floyd(c)[-1]['distance']
 for s in range(n):assert f[s]==exhaustive(c,s)==dijkstra(c,s)[-1]['distance']
for trial in range(40):
 c=[[0 if i==j else INF for j in range(5)] for i in range(5)]
 for i in range(5):
  for j in range(i+1,5):
   if rng.random()<.5:c[i][j]=rng.randrange(-5,12)
 for s in range(5):assert floyd(c)[-1]['distance'][s]==exhaustive(c,s)
checks.append('Floyd三點所有階段、負環對角警訊、120張非負有向圖及40張含負邊DAG與枚舉交叉核對')
states,ok=topo(topo_adj);assert ok and states[-1]['output']==[0,3,2,5,1,4]
for mask in range(64):
 possible=list(itertools.combinations(range(4),2));adj=[[] for _ in range(4)]
 for bit,(u,v) in enumerate(possible):
  if mask>>bit&1:adj[u].append(v)
 st,ok=topo(adj);assert ok;positions={v:i for i,v in enumerate(st[-1]['output'])}
 assert all(positions[u]<positions[v] for u,r in enumerate(adj) for v in r)
assert not topo([[1],[0]])[1];assert topo([[],[],[]])[1]
checks.append('六點拓樸堆疊完整狀態、64張四點DAG、環與孤立點')
courses=[(1,3),(2,3),(3,8),(3,7),(4,5),(5,6),(6,7),(6,15),(8,9),(7,9),(7,10),(7,12),(7,13),(10,11),(13,14)]
for order in [[1,2,4,5,3,6,8,7,10,13,12,14,15,11,9],[4,5,2,1,6,3,8,15,7,9,10,11,13,12,14]]:
 pos={v:i for i,v in enumerate(order)};assert len(pos)==15 and all(pos[u]<pos[v] for u,v in courses)
sch=schedule(9,aoe);assert sch['earliest']==[0,6,4,5,7,7,16,14,18];assert sch['latest']==[0,6,6,8,7,10,16,14,18]
assert [a['slack'] for a in sch['activities']]==[0,2,3,0,2,3,0,0,3,0,0]
paths=[]
def paths_to(u,vs,ids,total):
 if u==8:paths.append(dict(vertices=vs,activities=ids,total=total));return
 for i,(a,b,w) in enumerate(aoe):
  if a==u:paths_to(b,vs+[b],ids+[i],total+w)
paths_to(0,[0],[],0)
critical=[p for p in paths if p['total']==max(q['total'] for q in paths)]
assert len(critical)==2 and max(p['total'] for p in paths)==18
assert {i for p in critical for i in p['activities']}=={a['id'] for a in sch['activities'] if a['slack']==0}
# Earliest and latest independently derived from enumeration of start-to-finish paths.
for v in range(9):
 prefix=[];suffix=[]
 for p in paths:
  if v in p['vertices']:
   ix=p['vertices'].index(v);weights=[aoe[i][2] for i in p['activities']];prefix.append(sum(weights[:ix]));suffix.append(sum(weights[ix:]))
 assert sch['earliest'][v]==max(prefix) and sch['latest'][v]==18-max(suffix)
checks.append('十五門課兩序合法；AOE每格E/L、十一浮時、所有完整路線與兩條18關鍵路獨立枚舉')
data=dict(dijkstra=dict(matrix=matrix,picture=picture,states=dijkstra(matrix,0),pictureStates=dijkstra(picture,0)),floyd=dict(cost=small,states=floyd(small)),topological=dict(adjacency=topo_adj,states=states),schedule=sch,criticalPaths=critical)
def clean(v):
 if isinstance(v,float) and math.isinf(v):return None
 if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 return v
(U/'model-data.json').write_text(json.dumps(clean(data),ensure_ascii=False,indent=2),encoding='utf-8')
(U/'model-results.json').write_text(json.dumps(dict(date='2026-11-25',checks=checks,passed=True),ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(checks))

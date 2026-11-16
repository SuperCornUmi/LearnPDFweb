"""Reconstruct source graphs and verify traces with independent small-instance oracles."""
from pathlib import Path
from collections import deque
from itertools import combinations
import json
U=Path(__file__).resolve().parent
adj=[[1,2],[0,3,4],[0,5,6],[1,7],[1,7],[2,7],[2,7],[3,4,5,6]]
traversal_edges=[[u,v] for u,row in enumerate(adj) for v in row if u<v]
cut_edges=[[0,1],[1,2],[1,3],[2,4],[3,4],[3,5],[5,6],[5,7],[6,7],[7,8],[7,9]]
weighted=[[0,5,10],[2,3,12],[1,6,14],[1,2,16],[3,6,18],[3,4,22],[4,6,24],[4,5,25],[0,1,28]]
checks=[]
def components(n,edges,removed=None):
 a=[[] for _ in range(n)]
 for u,v,*_ in edges:
  if removed not in (u,v):a[u].append(v);a[v].append(u)
 seen={removed} if removed is not None else set();groups=[]
 for root in range(n):
  if root in seen:continue
  group=[];q=[root];seen.add(root)
  while q:
   u=q.pop();group.append(u)
   for v in a[u]:
    if v not in seen:seen.add(v);q.append(v)
  groups.append(sorted(group))
 return groups
def dfs_steps(a):
 order=[];steps=[dict(visited=[],output=[],frontier=[],tree=[],message='尚未開始；起點0，鄰居依原PDF串列順序。')];seen=set();tree=[]
 def dfs(u,path):
  seen.add(u);order.append(u);path=path+[u]
  steps.append(dict(visited=sorted(seen),output=order[:],frontier=path,tree=tree[:],message=f'發現{u}；遞迴路徑 '+' → '.join(map(str,path))+'。'))
  for v in a[u]:
   if v not in seen:tree.append([u,v]);dfs(v,path)
 if a:dfs(0,[])
 steps.append(dict(visited=sorted(seen),output=order[:],frontier=[],tree=tree[:],message='全部可達點已完成，遞迴回到呼叫端。'))
 return order,steps
def bfs_steps(a):
 if not a:return [],[]
 q=deque([0]);seen={0};order=[0];tree=[];steps=[dict(visited=[0],output=[0],frontier=[0],tree=[],message='先發現0並入隊；此程式於發現時輸出。')]
 while q:
  u=q.popleft();new=[]
  for v in a[u]:
   if v not in seen:seen.add(v);order.append(v);q.append(v);new.append(v);tree.append([u,v])
  steps.append(dict(visited=sorted(seen),output=order[:],frontier=list(q),tree=tree[:],message=f'展開{u}，新增鄰居 '+(','.join(map(str,new)) or '無')+'；隊首在左。'))
 return order,steps
d,ds=dfs_steps(adj);b,bs=bfs_steps(adj)
assert d==[0,1,3,7,4,5,2,6] and b==list(range(8))
assert len(ds[-1]['tree'])==len(bs[-1]['tree'])==7
assert len(components(8,traversal_edges))==1
checks.append('source DFS/BFS sequences, seven discovery edges and FIFO frontier states')
# Matrix/list/compact representation consistency.
g4=[[1,2],[0,3],[0,3],[1,2],[5],[4,6],[5,7],[6]]
starts=[9];flat=[]
for row in g4:flat+=row;starts.append(9+len(flat))
assert starts==[9,11,13,15,17,18,20,22,23]
assert flat==[1,2,0,3,0,3,1,2,5,4,6,5,7,6]
assert components(8,[[u,v] for u,row in enumerate(g4) for v in row if u<v])==[[0,1,2,3],[4,5,6,7]]
matrix=[[0,1,0],[1,0,1],[0,0,0]]
assert [sum(r) for r in matrix]==[1,2,0] and [sum(r[j] for r in matrix) for j in range(3)]==[1,1,1]
checks.append('G3 matrix row/column degrees; G4 compact starts/neighbor values and two connected components')
def articulation(n,edges,root_order=None):
 a=[[] for _ in range(n)]
 for u,v in edges:a[u].append(v);a[v].append(u)
 for row in a:row.sort()
 # Source p.50 starts3, visits4 before1 and 9 before8.
 if root_order=='source':a[3]=[4,1,5];a[7]=[6,5,9,8]
 disc=[-1]*n;low=[0]*n;parent=[-1]*n;clock=0;cuts=set();edge_stack=[];blocks=[]
 def dfs(u):
  nonlocal clock
  disc[u]=low[u]=clock;clock+=1;children=0
  for v in a[u]:
   edge=tuple(sorted((u,v)))
   if disc[v]<0:
    parent[v]=u;children+=1;edge_stack.append(edge);dfs(v);low[u]=min(low[u],low[v])
    if low[v]>=disc[u]:
     if parent[u]>=0 or children>1:cuts.add(u)
     block=[]
     while edge_stack:
      x=edge_stack.pop();block.append(x)
      if x==edge:break
     blocks.append(block)
   elif v!=parent[u] and disc[v]<disc[u]:low[u]=min(low[u],disc[v]);edge_stack.append(edge)
 for u in ([3]+[v for v in range(n) if v!=3] if root_order=='source' else range(n)):
  if disc[u]<0:dfs(u)
 return sorted(cuts),disc,low,blocks
cuts,disc,low,blocks=articulation(10,cut_edges,'source')
assert cuts==[1,3,5,7]
assert disc==[4,3,2,0,1,5,6,7,9,8]
assert low==[4,0,0,0,0,5,5,5,9,8]
assert sorted(sorted(set(sum(([u,v] for u,v in block),[]))) for block in blocks)==sorted([[0,1],[1,2,3,4],[3,5],[5,6,7],[7,8],[7,9]])
assert sum(map(len,blocks))==11
assert cuts==[v for v in range(10) if len(components(10,cut_edges,v))>1]
# Exhaust every simple 4-vertex graph, including disconnected/isolated cases.
all_edges=list(combinations(range(4),2))
for mask in range(1<<len(all_edges)):
 edges=[e for i,e in enumerate(all_edges) if mask>>i&1];base=len(components(4,edges))
 expect=[v for v in range(4) if len(components(4,edges,v))>base]
 assert articulation(4,edges)[0]==expect
checks.append('source articulation dfn/low and six edge blocks; independent deletion oracle on all 64 four-vertex graphs')
class DSU:
 def __init__(self,n):self.p=list(range(n))
 def find(self,x):
  while self.p[x]!=x:self.p[x]=self.p[self.p[x]];x=self.p[x]
  return x
 def join(self,u,v):
  u=self.find(u);v=self.find(v)
  if u==v:return False
  self.p[v]=u;return True
def kruskal(n,edges):
 d=DSU(n);selected=[];trace=[dict(selected=[],cost=0,current=None,message='初始為n棵單點樹；候選依權重排序。')]
 for u,v,w in sorted(edges,key=lambda e:(e[2],e[0],e[1])):
  ok=d.join(u,v)
  if ok:selected.append([u,v,w])
  trace.append(dict(selected=selected[:],cost=sum(e[2] for e in selected),current=[u,v,w],rejected=not ok,message=f'{"接受" if ok else "略過"} {u}–{v}（{w}）：'+('合併不同分量。' if ok else '兩端已連通，加上會成環。')))
  if len(selected)==n-1:break
 return selected,trace
def prim(n,edges):
 seen={0};selected=[];trace=[dict(selected=[],cost=0,current=None,vertices=[0],message='從0出發，只考慮樹到外部的跨邊。')]
 while len(seen)<n:
  cand=[e for e in edges if (e[0] in seen)!=(e[1] in seen)]
  if not cand:break
  e=min(cand,key=lambda e:(e[2],e[0],e[1]));seen.update(e[:2]);selected.append(e)
  trace.append(dict(selected=selected[:],cost=sum(e[2] for e in selected),current=e,vertices=sorted(seen),message=f'選{e[0]}–{e[1]}（{e[2]}），目前樹頂點 '+','.join(map(str,sorted(seen)))+'。'))
 return selected,trace
def sollin(n,edges):
 d=DSU(n);selected=[];trace=[dict(selected=[],cost=0,current=None,message='每個頂點先是一個分量。',components=[[v] for v in range(n)])];rounds=0
 while len(selected)<n-1:
  cheap={}
  for e in sorted(edges,key=lambda e:(e[2],e[0],e[1])):
   u,v,w=e;ru,rv=d.find(u),d.find(v)
   if ru!=rv:
    cheap.setdefault(ru,e);cheap.setdefault(rv,e)
  if not cheap:break
  choices=list({tuple(e) for e in cheap.values()});new=[]
  for e in sorted(choices,key=lambda e:(e[2],e[0],e[1])):
   if d.join(*e[:2]):selected.append(list(e));new.append(list(e))
  rounds+=1
  groups={}
  for v in range(n):groups.setdefault(d.find(v),[]).append(v)
  trace.append(dict(selected=selected[:],cost=sum(e[2] for e in selected),current=None,components=list(groups.values()),choices=[list(e) for e in choices],message=f'第{rounds}輪：去重後新增 '+', '.join(f'{u}–{v}({w})' for u,v,w in new)+f'，剩{len(groups)}個分量。'))
 return selected,trace
k,kt=kruskal(7,weighted);p,pt=prim(7,weighted);s,st=sollin(7,weighted)
for edges in [k,p,s]:assert len(edges)==6 and sum(e[2] for e in edges)==99 and len(components(7,edges))==1
assert [e[2] for e in p]==[10,25,22,12,16,14]
assert [x['current'][2] for x in kt[1:] if x.get('rejected')]==[18,24]
assert len(st)==3 and sorted(st[1]['components'])==[[0,5],[1,6],[2,3,4]]
costs=[sum(e[2] for e in subset) for subset in combinations(weighted,6) if len(components(7,subset))==1]
assert min(costs)==99 and costs.count(99)==1
for fn in [kruskal,prim,sollin]:
 assert len(fn(3,[[0,1,1]])[0])<2
 assert sum(e[2] for e in fn(3,[[0,1,1],[1,2,1],[0,2,1]])[0])==2
checks.append('Kruskal/Prim/Sollin cost99, skip18/24, Prim order and two Sollin rounds; exhaustive 84 six-edge subsets certify unique optimum; disconnected/equal-weight cases')
model=dict(source='CH6-1_2026.pdf',traversal=dict(vertices=8,edges=traversal_edges,adj=adj,dfs=ds,bfs=bs),articulation=dict(vertices=10,edges=cut_edges,cuts=cuts,dfn=disc,low=low,blocks=[list(map(list,x)) for x in blocks]),mst=dict(vertices=7,edges=weighted,kruskal=kt,prim=pt,sollin=st))
(U/'model-data.json').write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf-8')
(U/'model-results.json').write_text(json.dumps(dict(date='2026-11-10',checks=checks,passed=True,scope='Python algorithm models and independent enumeration/deletion checks'),ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(checks))

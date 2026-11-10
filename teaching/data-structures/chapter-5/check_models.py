"""Algorithm models, not compilation of the original dependency-incomplete C."""
from itertools import product
from pathlib import Path
import json,heapq
checks=[]
T=('+',('*',('*',('/',('A',None,None),('B',None,None)),('C',None,None)),('D',None,None)),('E',None,None))
def walk(t,kind):
 if not t:return []
 v,l,r=t;L=walk(l,kind);R=walk(r,kind)
 return [v]+L+R if kind=='pre' else L+[v]+R if kind=='in' else L+R+[v]
assert ' '.join(walk(T,'pre'))=='+ * * / A B C D E'
assert ' '.join(walk(T,'in'))=='A / B * C * D + E'
assert ' '.join(walk(T,'post'))=='A B / C * D * E +'
q=[T];out=[]
while q:
 v,l,r=q.pop(0);out.append(v);q.extend(x for x in [l,r] if x)
assert ' '.join(out)=='+ * E * D / C A B'
checks.append('four traversal sequences match the source expression tree')
def ins(a,x):
 a=[None]+a[:];i=len(a);a.append(x)
 while i>1 and x>a[i//2]:a[i]=a[i//2];i//=2
 a[i]=x;return a[1:]
def pop(a):
 a=[None]+a[:];item=a[1];temp=a.pop();n=len(a)-1;p=1;c=2
 while c<=n:
  if c<n and a[c]<a[c+1]:c+=1
  if temp>=a[c]:break
  a[p]=a[c];p=c;c*=2
 if n:a[p]=temp
 return item,a[1:]
a=[20,15,5,14,10];a=ins(a,2);assert a==[20,15,5,14,10,2]
a=ins(a,21);assert a==[21,15,20,14,10,2,5]
assert pop([20,15,2,14,10])==(20,[15,14,2,10])
for seq in [[],[1],[3,3,1,-4,9],[9,8,7,6,5,4,3,2,1]]:
 a=[]
 for x in seq:
  a=ins(a,x);assert all(a[(i-1)//2]>=a[i] for i in range(1,len(a)))
 result=[]
 while a:x,a=pop(a);result.append(x)
 assert result==sorted(seq,reverse=True)
checks.append('heap insertion/deletion source traces, duplicate/negative/singleton cases and parent invariants')
# Verify copying does not alias nodes, equality is sensitive to shape.
def copy(t):return None if t is None else [t[0],copy(t[1]),copy(t[2])]
def equal(a,b):return a is b if a is None or b is None else a[0]==b[0] and equal(a[1],b[1]) and equal(a[2],b[2])
c=copy(T);assert equal(T,c) and c is not T;c[1][0]='changed';assert not equal(T,c)
assert not equal(('A',('B',None,None),None),('A',None,('B',None,None)))
checks.append('copy independence, null and topology-sensitive equality')
truth=[]
for x1,x2,x3 in product([False,True],repeat=3):
 p=x1 and not x2;q=not x1 and x3;r=not x3;truth.append(dict(x1=x1,x2=x2,x3=x3,value=(p or q) or r))
assert next(x for x in truth if x['x1'] and not x['x2'] and x['x3'])['value']
assert any(x['value'] for x in truth)
checks.append('all eight assignments of the source Boolean expression; fixed evaluation and existential satisfiability separated')
# Full inorder threaded model, header convention and both insertion cases.
class N:
 def __init__(self,v):self.v=v;self.l=self.r=None;self.lt=self.rt=True
def succ(n):
 t=n.r
 if not n.rt:
  while not t.lt:t=t.l
 return t
def pred(n):
 t=n.l
 if not n.lt:
  while not t.rt:t=t.r
 return t
def right(p,c):
 c.r=p.r;c.rt=p.rt;c.l=p;c.lt=True;p.r=c;p.rt=False
 if not c.rt:succ(c).l=c
def threaded(with_subtree):
 h=N('#');b=N('B');c=N('C');b.l=c;b.lt=False
 if with_subtree:
  d=N('D');e=N('E');f=N('F');b.r=d;b.rt=False;d.l=e;d.lt=False;d.r=f;d.rt=False
 def collect(t):
  return (collect(t.l) if not t.lt else [])+[t]+(collect(t.r) if not t.rt else [])
 nodes=collect(b);h.l=b;h.lt=False;h.r=h;h.rt=False
 for i,n in enumerate(nodes):
  if n.lt:n.l=nodes[i-1] if i else h
  if n.rt:n.r=nodes[i+1] if i+1<len(nodes) else h
 right(b,N('X'));nodes=[];n=succ(h)
 while n is not h:
  nodes.append(n.v);assert len(nodes)<20;n=succ(n)
 rev=[];n=pred(h)
 while n is not h:
  rev.append(n.v);assert len(rev)<20;n=pred(n)
 assert rev==nodes[::-1]
 return nodes
assert threaded(False)==['C','B','X']
assert threaded(True)==['C','B','X','E','D','F']
checks.append('threaded successor/predecessor, header sentinel, right insertion with/without old subtree')
class BST:
 def __init__(self,k):self.k=k;self.l=self.r=None
def put(t,k):
 if not t:return BST(k)
 if k<t.k:t.l=put(t.l,k)
 elif k>t.k:t.r=put(t.r,k)
 return t
def find(t,k):
 path=[]
 while t:
  path.append(t.k)
  if t.k==k:return True,path
  t=t.l if k<t.k else t.r
 return False,path
def delete(t,k):
 if not t:return None
 if k<t.k:t.l=delete(t.l,k)
 elif k>t.k:t.r=delete(t.r,k)
 else:
  if not t.l:return t.r
  if not t.r:return t.l
  p=t.l
  while p.r:p=p.r
  t.k=p.k;t.l=delete(t.l,p.k)
 return t
t=None
for k in [44,17,88,32,65,97,28,54,82,29,76,80]:t=put(t,k)
assert find(t,25)==(False,[44,17,32,28]);assert find(t,76)==(True,[44,88,65,82,76])
t=put(t,26);assert find(t,26)==(True,[44,17,32,28,26])
t=None
for k in [40,20,60,10,30,50,70,45,55,52]:t=put(t,k)
t=delete(t,60);assert t.r.k==55 and t.r.l.r.k==52 and not find(t,60)[0]
t=delete(t,10);t=delete(t,55);assert not find(t,10)[0] and not find(t,55)[0]
checks.append('BST source search paths, insert26, delete60 with predecessor55 and child52, leaf/one-child deletion')
runs=[[10,15,16],[9,20,38],[20,20,30],[6,15,25,28],[8,15,50],[9,11,16],[90,95,99],[17,18,20]]
assert list(heapq.merge(*runs))==sorted(sum(runs,[]))
leaves=[r[0] for r in runs];a=[None]*8+leaves
for i in range(7,0,-1):a[i]=min(a[2*i],a[2*i+1])
assert a[1]==6;a[11]=15;path=[];i=11//2
while i:path.append(i);a[i]=min(a[2*i],a[2*i+1]);i//=2
assert path==[5,2,1] and a[1]==8
checks.append('winner initial6, run4 replacement15, exactly three ancestor matches and next8; merge preserves duplicates')
out=dict(date='2026-11-10',scope='Python algorithm models, not native C compilation',checks=checks,truth_table=truth,passed=True)
Path(__file__).with_name('model-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))

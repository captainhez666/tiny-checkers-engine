import json,os,urllib.request as q
E=os.environ["MAKEFUN_ENV_URL"]
A="abcdefgh"
N=[A[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
R=[i//4 for i in range(32)]
G=[(i%4)*2+(i//4)%2 for i in range(32)]
def S(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
T=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  t=S(R[i]+a,G[i]+b)
  if t>=0:T[i].append((a,t))
  m=S(R[i]+a,G[i]+b);l=S(R[i]+2*a,G[i]+2*b)
  if m>=0 and l>=0:J[i].append((a,m,l))
K=[2*(min(G[i],7-G[i])+min(R[i],7-R[i]))for i in range(32)]
M=10000;D=[0];B=30000;Y={};KL={}
def P(s):
 p=[]
 for k in range(0,len(s),2):p.append((int(s[k+1])-1)*4+(ord(s[k])-97)//2)
 c=[]
 for a,b in zip(p,p[1:]):
  if abs(R[a]-R[b])==2:c.append(((R[a]+R[b])//2)*4+((G[a]+G[b])//2)//2)
 return tuple(p),tuple(c)
def C(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p<=2)==(s>0):_c(b,i,p,s,[i],[],o)
 return o
def _c(b,i,p,s,pa,cp,o):
 h=0
 for a,m,l in J[i]:
  if(p%2==0 or(s>0)==(a>0))and b[m]and(b[m]<=2)!=(s>0)and b[l]==0:
   h=1;v=b[m];b[m]=0;b[i]=0;b[l]=p
   if p%2==1 and((s>0 and l>=28)or(s<0 and l<4)):o.append((tuple(pa+[l]),tuple(cp+[m])))
   else:_c(b,l,p,s,pa+[l],cp+[m],o)
   b[m]=v;b[i]=p;b[l]=0
 if not h and len(pa)>1:o.append((tuple(pa),tuple(cp)))
def W(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p<=2)==(s>0):
   for a,t in T[i]:
    if(p%2==0 or(s>0)==(a>0))and b[t]==0:o.append(((i,t),()))
 return o
def V(b,s):
 c=C(b,s);return c or W(b,s)
def O(b,m):
 a,c=m;v=b[a[0]];b[a[0]]=0;r=[b[x]for x in c]
 for x in c:b[x]=0
 l=a[-1];n=v
 if v%2==1 and((v<=2 and l>=28)or(v>2 and l<4)):n=v+1
 b[l]=n;return v,r,n!=v
def U(b,m,t):
 a,c=m;v,r,z=t;b[a[-1]]=0;b[a[0]]=v
 for x,y in zip(c,r):b[x]=y
def L(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+6*R[i]
  elif p==2:t+=175+K[i]
  elif p==3:t-=100+6*(7-R[i])
  elif p==4:t-=175+K[i]
 return t*s
class X(Exception):pass
def Q(b,s,a,z,n,y):
 D[0]+=1
 if D[0]>B:raise X
 if n>=40:return 0
 t=L(b,s)
 if t>=z:return z
 if t>a:a=t
 if y>32:return a
 m=C(b,s)
 if not m:
  if not W(b,s):return -M+y
  return a
 for v in m:
  t=O(b,v);w=-Q(b,-s,-z,-a,0,y+1);U(b,v,t)
  if w>=z:return z
  if w>a:a=w
 return a
def F(b,s,d,a,z,n,y):
 D[0]+=1
 if D[0]>B:raise X
 if n>=40:return 0
 if d<=0:return Q(b,s,a,z,n,y)
 e=Y.get((bytes(b),s))
 if e:
  ed,t,f,w=e
  if ed>=d:
   if f==0:return t
   if f==1 and t>=z:return t
   if f==2 and t<=a:return t
 m=V(b,s)
 if not m:return -M+y
 g=-M;w=None;c=a
 m.sort(key=lambda v:(0 if e and v==e[3] else 1,0 if v in KL.get(y,()) else 1,-len(v[1]),not(v[1]and((s>0 and v[0][-1]>=28)or(s<0 and v[0][-1]<4)))))
 for v in m:
  t=O(b,v);u=-F(b,-s,d-1,-z,-c,0 if v[1]else n+1,y+1);U(b,v,t)
  if u>g:g=u;w=v
  if u>=z:
   if not e or d>=e[0]:Y[(bytes(b),s)]=(d,g,1,w)
   if not w[1]:
    k=KL.setdefault(y,[])
    if w not in k:k.insert(0,w);del k[2:]
   return g
  if u>c:c=u
 if not e or d>=e[0]:Y[(bytes(b),s)]=(d,g,2 if g<=a else 0,w)
 return g
def H(x,y):
 r=q.Request(E+x,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r)as z:return json.load(z)
 except q.HTTPError as e:raise SystemExit(x+": HTTP "+str(e.code))
def Z(b,s,L,n):
 if len(L)==1:return L[0]
 m=[P(x)for x in L];Y.clear();w=m[0];g=-M;D[0]=0
 for d in range(1,13):
  try:
   h=-M;c=-M;v2=m[0]
   for v in m:
    t=O(b,v);u=-F(b,-s,d-1,-M,-c,0 if v[1]else n+1,1);U(b,v,t)
    if u>h:h=u;v2=v
    if u>c:c=u
   w=v2;g=h;m.remove(w);m.insert(0,w)
  except X:break
  if abs(g)>M-100:break
 return "".join(N[x]for x in w[0])
if __name__=="__main__":
 while 1:
  g=H("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=bytearray({".":0,"b":1,"B":2,"w":3,"W":4}[c]for c in f[0]);s=1 if f[1]=="b" else-1
   g=H("/move",{"game":g["game"],"move":Z(b,s,g["legal_moves"],int(f[2]))})
  print("game",g["game"],g["outcome"],g["reason"])
 print("done",g.get("wins"),g.get("draws"),g.get("losses"))

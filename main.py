import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
ST=[[] for _ in range(64)]
JU=[[] for _ in range(64)]
for i in range(64):
 r,f=divmod(i,8)
 for d,df,dr in ((7,-1,1),(9,1,1),(-7,1,-1),(-9,-1,-1)):
  a,b=f+df,r+dr
  if 0<=a<8 and 0<=b<8:ST[i].append((i+d,d))
  a,b=f+2*df,r+2*dr
  if 0<=a<8 and 0<=b<8:JU[i].append((i+2*d,i+d,d))
def cap(b,s,i,p,t):
 o=[]
 ds=(7,9,-7,-9) if abs(p)==2 else (7,9) if s>0 else (-7,-9)
 for u,v,d in JU[i]:
  if d in ds and b[u]==0 and b[v]*s<0:
   c=b[:];c[i]=0;c[v]=0;r=u//8
   if abs(p)==1 and (r==7 if s>0 else r==0):
    c[u]=2*s;o.append(t+(u,))
   else:
    c[u]=p;x=cap(c,s,u,p,t+(u,));o+=x if x else [t+(u,)]
 return o
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=cap(b,s,i,p,(i,))
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   ds=(7,9,-7,-9) if abs(p)==2 else (7,9) if s>0 else (-7,-9)
   for t,d in ST[i]:
    if d in ds and b[t]==0:o.append((i,t))
 return o
def ap(b,s,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(z-a)>9:c[(a+z)//2]=0
 c[m[-1]]=p;r=m[-1]//8
 if abs(p)==1 and (r==7 if s>0 else r==0):c[m[-1]]=2*s
 return c
def ev(b,s):
 v=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r,f=divmod(i,8)
   if p>0:
    v+=100 if p==1 else 300
    if p==1:v+=r*6+(4 if f in (3,4) else 0)+(10 if r==0 else 0)
    else:v+=(7-abs(2*f-7))//2
   else:
    v-=100 if p==-1 else 300
    if p==-1:v-=(7-r)*6+(4 if f in (3,4) else 0)+(10 if r==7 else 0)
    else:v-=(7-abs(2*f-7))//2
 if n<=10:v=v*(20-n)//10
 return v*s
TT={};KI={};HI={};ND=[0];CAP=30000
class A(Exception):pass
def qs(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>CAP:raise A
 ms=gen(b,s)
 if not ms:return -99999+pl
 cs=[m for m in ms if abs(m[1]-m[0])>9]
 if not cs:return ev(b,s)
 for m in cs:
  v=-qs(ap(b,s,m),-s,-be,-a,pl+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>CAP:raise A
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  _,v,f,bm=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return -99999+pl
 ms.sort(key=lambda m:(-len(m),-HI.get((m[0],m[1]),0)))
 o=[]
 if e and e[3] in ms:o.append(e[3])
 o+=[k for k in KI.get(pl,[]) if k in ms and k not in o]
 o+=[m for m in ms if m not in o]
 ms=o
 ao=a;bs=-10**9;bm=None
 for m in ms:
  v=-sr(ap(b,s,m),-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   kl=KI.setdefault(pl,[])
   if bm not in kl:KI[pl]=[bm]+kl[:1]
   HI[(bm[0],bm[1])]=HI.get((bm[0],bm[1]),0)+d*d
   break
 TT[k]=(d,bs,2 if bs<=ao else 1 if bs>=be else 0,bm)
 return bs
def rt(b,s,ms,d):
 a=-10**9;bs=-10**9;bm=ms[0]
 for m in ms:
  v=-sr(ap(b,s,m),-s,d-1,-10**9,-a,1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
 return bm
def st(m):
 return "".join(F[i%8]+str(i//8+1) for i in m)
def ch(b,s,lg):
 if len(lg)==1:return lg[0]
 ms=gen(b,s)
 if len(ms)==1:return st(ms[0])
 best=max(ms,key=len);ND[0]=0
 for d in range(1,10):
  try:best=rt(b,s,ms,d)
  except A:break
 return st(best)
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception as e:return {"status":"refused","error":str(e)}
def parse(t):
 p=t.split();b=[0]*64;mp={'b':1,'B':2,'w':-1,'W':-2}
 for i,c in enumerate(p[0]):
  r=i//4;f=(i%4)*2+(r&1);b[r*8+f]=mp.get(c,0)
 return b,1 if p[1]=='b' else -1
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 TT.clear();KI.clear();HI.clear()
 while g.get("status")=="your_move":
  b,s=parse(g["position"])
  mv=ch(b,s,g["legal_moves"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g.get("game"),g.get("outcome"),file=sys.stderr)

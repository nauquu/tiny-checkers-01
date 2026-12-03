import json,os,sys,urllib.request,urllib.error
def _q(r,f):return r*4+(f-(r&1))//2
NB=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);row=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+dr,f+df;row.append(_q(r2,f2)if 0<=r2<8 and 0<=f2<8 else-1)
 NB.append(row)
NM=["abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)for i in range(32)]
DR={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
def GC(b,s):
 mn=(1,2)if s==1 else(3,4);fo=(3,4)if s==1 else(1,2);out=[]
 def dfs(bd,sq,p,pa,ca):
  for d in DR[p]:
   m=NB[sq][d]
   if m<0 or bd[m]not in fo:continue
   l=NB[m][d]
   if l<0 or bd[l]!=0:continue
   t=bd[m];bd[sq]=0;bd[m]=0;bd[l]=p
   if(p==1 and l>=28)or(p==3 and l<4):out.append((pa+(l,),ca+(m,)))
   else:
    n=len(out);dfs(bd,l,p,pa+(l,),ca+(m,))
    if len(out)==n:out.append((pa+(l,),ca+(m,)))
   bd[sq]=p;bd[m]=t;bd[l]=0
 for sq in range(32):
  if b[sq]in mn:dfs(b,sq,b[sq],(sq,),())
 return out
def GM(b,s):
 c=GC(b,s)
 if c:return c
 mn=(1,2)if s==1 else(3,4);out=[]
 for sq in range(32):
  p=b[sq]
  if p in mn:
   for d in DR[p]:
    t=NB[sq][d]
    if t>=0 and b[t]==0:out.append(((sq,t),()))
 return out
def AP(b,mv):
 pa,ca=mv;p=b[pa[0]];b[pa[0]]=0;tk=[b[c]for c in ca]
 for c in ca:b[c]=0
 e=pa[-1];cr=(p==1 and e>=28)or(p==3 and e<4);b[e]=p+1 if cr else p
 return(tk,p)
def UN(b,mv,sv):
 pa,ca=mv;tk,p=sv;b[pa[-1]]=0;b[pa[0]]=p
 for c,t in zip(ca,tk):b[c]=t
MP=(0,4,8,14,22,32,44,0);ET=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);kc=(6-abs(7-2*f))+(6-abs(7-2*r))
 ET[1][i]=100+MP[r]+(6 if r==0 else 0);ET[2][i]=185+kc
 ET[3][i]=-100-MP[7-r]-(6 if r==7 else 0);ET[4][i]=-185-kc
def EV(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=ET[p][i]
 return s
ND=0;HD=10**9;TT={};KL={};HS={}
class AB(Exception):pass
def NG(b,s,dp,a,be,pl,nc):
 global ND;ND+=1
 if ND>HD:raise AB()
 if nc>=40:return 0
 tm=None
 if dp>=2:
  k=bytes(b)+bytes((s,));e=TT.get(k)
  if e:
   ed,ev,ef,tm=e
   if ed>=dp:
    if ef==0:return ev
    if ef==1 and ev>a:a=ev
    elif ef==2 and ev<be:be=ev
    if a>=be:return ev
 ms=GM(b,s)
 if not ms:return-100000+pl
 if dp<=0:
  if not ms[0][1]:
   e=EV(b);return e if s==1 else-e
  dp=1
 def mk(mv):
  if mv==tm:return(-3,0)
  if mv[1]:
   v=0
   for c in mv[1]:v+=10 if b[c]in(1,3)else 16
   return(-2,-v)
  if mv[0]in KL.get(pl,()):return(-1,0)
  return(0,-HS.get((s,mv[0][0],mv[0][-1]),0))
 ms.sort(key=mk);bst=-10**9;bmv=ms[0];a0=a
 for mv in ms:
  sv=AP(b,mv);sc=-NG(b,1-s,dp-1,-be,-a,pl+1,0 if mv[1]else nc+1);UN(b,mv,sv)
  if sc>bst:bst=sc;bmv=mv
  if bst>a:a=bst
  if a>=be:
   if not mv[1]:
    k=KL.setdefault(pl,[])
    if mv[0]not in k:k.insert(0,mv[0]);del k[2:]
    hk=(s,mv[0][0],mv[0][-1]);HS[hk]=HS.get(hk,0)+dp*dp
   break
 if dp>=2:
  fl=2 if bst<=a0 else(1 if bst>=be else 0)
  if len(TT)>600000:TT.clear()
  TT[bytes(b)+bytes((s,))]=(dp,bst,fl,bmv)
 return bst
def CH(b,s,nc,budget):
 global ND,HD;ND=0;HD=budget*3;ms=GM(b,s)
 if len(ms)==1:return ms[0]
 bmv=ms[0];dp=1
 while dp<=30:
  cb,cs,a=None,-10**9,-10**9
  def mk(mv):
   v=0
   for c in mv[1]:v+=10 if b[c]in(1,3)else 16
   return-v
  od=sorted(ms,key=lambda m:(m!=bmv,mk(m)))
  try:
   for mv in od:
    sv=AP(b,mv);sc=-NG(b,1-s,dp-1,-10**9,-a,1,0 if mv[1]else nc+1);UN(b,mv,sv)
    if sc>cs:cs,cb=sc,mv
    if cs>a:a=cs
    if ND>budget and cb:break
  except AB:pass
  if cb:bmv=cb
  if ND>budget:break
  dp+=1
 return bmv
EU=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def POST(pth,body):
 rq=urllib.request.Request(EU+pth,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(rq)as rs:return json.load(rs)
 except urllib.error.HTTPError as e:sys.exit(f"{pth}: HTTP {e.code}")
VL={".":0,"b":1,"B":2,"w":3,"W":4}
while True:
 g=POST("/game",{})
 if g["status"]=="done":break
 TT.clear();KL.clear();HS.clear()
 while g["status"]=="your_move":
  pt=g["position"].split();b=[VL[c]for c in pt[0]];s=1 if pt[1]=="b"else 0
  mv=CH(b,s,int(pt[2]),14000)
  g=POST("/move",{"game":g["game"],"move":"".join(NM[x]for x in mv[0])})

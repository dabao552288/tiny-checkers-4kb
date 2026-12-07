import os,json,urllib.request as U
F=(1<<64)-1;D=[(9,0x7f7f7f7f7f7f7f7f),(7,0xfefefefefefefefe),(-7,0x7f7f7f7f7f7f7f7f),(-9,0xfefefefefefefefe)]
def S(b,s):return b<<s&F if s>0 else b>>-s
def T(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def C(st,w):
 W,K,B,Q=st;m,k,f=(W,K,B|Q)if w else(B,Q,W|K);e=F^(m|k|f);r=[]
 def R(st,p,path,kg):
  W,K,B,Q=st;f=(B|Q)if w else(W|K);e=F^((W|K|B|Q));fd=0;q=1<<p
  for s,mk in D if kg else D[:2]if w else D[2:]:
   md=S(q&mk,s)
   if md&f:
    ld=S(md&mk,s)
    if ld&e:
     fd=1;li=ld.bit_length()-1
     if w:
      nb,nq=B&~md,Q&~md;nw,nk=(W,K&~q|ld)if kg else(W&~q|ld,K)
     else:
      nw,nk=W&~md,K&~md;nb,nq=(B,Q&~q|ld)if kg else(B&~q|ld,Q)
     if not kg and li//8==(7 if w else 0):
      if w:nw,nk=nw&~ld,nk|ld
      else:nb,nq=nb&~ld,nq|ld
      r.append((path+(li,),(nw,nk,nb,nq)))
     elif not R((nw,nk,nb,nq),li,path+(li,),kg):r.append((path+(li,),(nw,nk,nb,nq)))
  return fd
 for pc,ds,kg in[(m,D[:2]if w else D[2:],0),(k,D,1)]:
  src={li-2*s for s,mk in ds for li in T(S(S(pc&mk,s)&f&mk,s)&e)}
  for i in src:R(st,i,(i,),kg)
 return r
def M(st,w):
 W,K,B,Q=st;c=C(st,w)
 if c:return c
 m,k,f=(W,K,B|Q)if w else(B,Q,W|K);e=F^(m|k|f);r=[]
 for pc,ds,kg in[(m,D[:2]if w else D[2:],0),(k,D,1)]:
  for s,mk in ds:
   for li in T(S(pc&mk,s)&e):
    p=1<<(li-s);t=1<<li;nw,nk,nb,nq=W,K,B,Q
    if w:
     if kg:nk=nk&~p|t
     elif li>=56:nw,nk=nw&~p,nk|t
     else:nw=nw&~p|t
    else:
     if kg:nq=nq&~p|t
     elif li<8:nb,nq=nb&~p,nq|t
     else:nb=nb&~p|t
    r.append(((li-s,li),(nw,nk,nb,nq)))
 return r
def TB(kg):
 return[[sum(170 if kg else 100+y*7+(8 if 2<=x<=5 and 2<=y<=5 else 0)for x in range(8)if b>>x&1)for b in range(256)]for y in range(8)]
MT,KT=TB(0),TB(1)
def E(st):
 W,K,B,Q=st;s=0
 for y in range(8):
  s+=MT[y][W&255]+KT[y][K&255]-MT[7-y][B&255]-KT[y][Q&255];W>>=8;K>>=8;B>>=8;Q>>=8
 return s
N=0;TT={}
def Q(st,w,d,a,b,ply=0):
 global N;N+=1;ms=M(st,w)
 if not ms:return-100000+ply,None
 cap=abs(ms[0][0][1]-ms[0][0][0])>9
 if d<=0 and not cap or d<=-6:
  e=E(st);return(e if w else-e),None
 key=None
 if d>0:
  key=(st,w);h=TT.get(key)
  if h and h[0]>=d and ply:return h[1],h[2]
 if cap:ms.sort(key=lambda m:-len(m[0]))
 best=-10**9;bm=None;a0=a
 for p,ns in ms:
  v=-Q(ns,not w,d-1,-b,-a,ply+1)[0]
  if v>best:best,bm=v,p
  a=max(a,best)
  if a>=b:break
 if key and a0<best<b:TT[key]=(d,best,bm)
 return best,bm
def choose(st,w):
 global N,TT;TT={};best=None;d=4
 while 1:
  N=0;m=Q(st,w,d,-10**9,10**9)[1]
  if m:best=m
  if N>3000 or d>=16:return best
  d+=1
def nt(p):return''.join('abcdefgh'[i%8]+str(i//8+1)for i in p)
base=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
def req(path,data):
 r=U.Request(base+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 with U.urlopen(r,timeout=30)as x:return json.load(x)
if not base:print(nt(choose((0x55aa55,0,0xaa55aa0000000000,0),1)))
else:
 g=req('/game',{})
 while g.get('status')!='done':
  while g.get('status')=='your_move':
   legal=g['legal_moves']
   if len(legal)==1:mv=legal[0]
   else:
    pos=g['position'].split();st=[0,0,0,0]
    for i,ch in enumerate(pos[0]):
     r=i//4;f=(i%4)*2+r%2
     if ch in'bBwW':st['bBwW'.index(ch)]|=1<<(r*8+f)
    mv=nt(choose(tuple(st),pos[1]=='b'))
    if mv not in legal:mv=legal[0]
   g=req('/move',{'game':g['game'],'move':mv})
  g=req('/game',{})

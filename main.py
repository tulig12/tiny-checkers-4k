import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
A=(1<<64)-1
FA=0x0101010101010101
FH=0x8080808080808080
R1=255
R8=0xFF00000000000000
D=((7,A&~FA&~R8),(9,A&~FH&~R8),(-7,A&~FH&~R1),(-9,A&~FA&~R1))
V=(0xFFFFFFFF00000000,0xFFFFFFFF)
TT={};H=[0]*4096
N=0;BUD=20000
class X(Exception):pass
def bc(x):return x.bit_count()
def sh(x,d):return (x<<d)&A if d>0 else x>>-d
def jm(P,O,s,pk,bl,fr,pa,cp,out):
 f=0
 for d,m in D:
  if not pk and (d>0)!=bl:continue
  if s&m:
   v=sh(s,d)
   if v&O and v&m:
    l=sh(v,d)
    if not l&(P|O):
     f=1;c2=cp|v
     if not pk and l&(R8 if bl else R1):out.append((fr,l,c2,pa+[l],1))
     else:jm(P^s|l,O^v,l,pk,bl,fr,pa+[l],c2,out)
 if not f and cp:out.append((fr,s,cp,pa,0))
def gc(P,O,K,bl):
 cp=[];p=P
 while p:
  s=p&-p;p^=s;jm(P,O,s,s&K,bl,s,[s],0,cp)
 return cp
def qm(P,O,K,bl):
 oc=P|O;out=[];p=P
 while p:
  s=p&-p;p^=s;pk=s&K
  for d,m in D:
   if not pk and (d>0)!=bl:continue
   if s&m:
    l=sh(s,d)
    if not l&oc:out.append((s,l,0,[s,l],1 if not pk and l&(R8 if bl else R1) else 0))
 return out
def gen(P,O,K,bl):
 c=gc(P,O,K,bl)
 return (c,1) if c else (qm(P,O,K,bl),0)
def hm(P,O,K,bl):
 oc=P|O
 for d,m in D:
  q=P&K
  if (d>0)==bl:q|=P&~K
  v=(q&m)<<d if d>0 else (q&m)>>-d
  if v&A&~oc:return 1
 return 0
def ev(P,O,K,bl):
 pm=P&~K;om=O&~K;pk=P&K;ok=O&K
 s=100*(bc(pm)-bc(om))+175*(bc(pk)-bc(ok))
 a,c=(V[0],V[1]) if bl else (V[1],V[0])
 return s+4*(bc(pm&a)-bc(om&c))
def cv(m,K):return -(bc(m[2]&K)*175+bc(m[2]&~K)*100)
def mk(P,O,K,m):return P^m[0]|m[1],O^m[2],(K&~(m[0]|m[2]))|(m[1] if m[4] or m[0]&K else 0)
def ix(m):return (m[0].bit_length()-1)*64+m[1].bit_length()-1
def qs(P,O,K,bl,al,be,ply):
 global N
 N+=1
 if N>BUD:raise X
 st=ev(P,O,K,bl)
 if st>=be:return be
 if st>al:al=st
 if ply>40:return al
 ms=gc(P,O,K,bl)
 if not ms:
  if not hm(P,O,K,bl):return -9999+ply
  return al
 ms.sort(key=lambda m:cv(m,K))
 for m in ms:
  P2,O2,K2=mk(P,O,K,m)
  v=-qs(O2,P2,K2,not bl,-be,-al,ply+1)
  if v>=be:return be
  if v>al:al=v
 return al
def ab(P,O,K,bl,dep,al,be,ply):
 global N
 N+=1
 if N>BUD:raise X
 key=(P,O,K,bl);e=TT.get(key)
 if e and e[0]>=dep and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 if dep<=0:return qs(P,O,K,bl,al,be,ply)
 ms,cap=gen(P,O,K,bl)
 if not ms:return -9999+ply
 if cap:ms.sort(key=lambda m:cv(m,K))
 else:ms.sort(key=lambda m:-H[ix(m)])
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 a0=al;bs=-10**9;bm=ms[0]
 for m in ms:
  P2,O2,K2=mk(P,O,K,m)
  v=-ab(O2,P2,K2,not bl,dep-1,-be,-al,ply+1)
  if v>bs:bs=v;bm=m
  if bs>al:al=bs
  if al>=be:
   if not cap:q=ix(m);H[q]+=dep*dep
   break
 TT[key]=(dep,bs,1 if bs>=be else (2 if bs<=a0 else 0),bm)
 return bs
def mv2s(m):return ''.join(chr(97+(x.bit_length()-1)%8)+str((x.bit_length()-1)//8+1) for x in m[3])
def choose(b,w,k,bl,lm):
 global N
 if len(TT)>400000:TT.clear()
 P,O=(b,w) if bl else (w,b)
 ms,cap=gen(P,O,k,bl)
 if not ms:return lm[0] if lm else ''
 if len(ms)==1:return mv2s(ms[0])
 if cap:ms.sort(key=lambda m:cv(m,k))
 best=ms[0];N=0
 for dep in range(1,16):
  try:
   bs=-10**9;bm=best;al=-10**9
   for m in ms:
    P2,O2,K2=mk(P,O,k,m)
    v=-ab(O2,P2,K2,not bl,dep-1,-10**9,-al,1)
    if v>bs:bs=v;bm=m
    if bs>al:al=bs
   best=bm;ms.remove(bm);ms.insert(0,bm)
  except X:break
 return mv2s(best)
def post(p,d):
 try:
  return json.load(u.urlopen(u.Request(U+p,data=json.dumps(d).encode())))
 except Exception:return None
def parse(t):
 t=t.split();b=w=k=0
 for i,ch in enumerate(t[0]):
  if ch!='.':
   q=2*i+((i//4)&1);x=1<<q
   if ch in 'bB':b|=x
   else:w|=x
   if ch.isupper():k|=x
 return b,w,k,t[1]=='b'
if __name__=='__main__':
 while 1:
  g=post('/game',{}) or post('/game',{})
  if not g:break
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,w,k,bl=parse(g['position']);lm=g.get('legal_moves') or []
   try:mv=choose(b,w,k,bl,lm)
   except Exception:mv=lm[0] if lm else ''
   if not mv:break
   r=post('/move',{'game':g['game'],'move':mv})
   if r is None and lm:r=post('/move',{'game':g['game'],'move':lm[0]})
   if r is None:break
   g=r

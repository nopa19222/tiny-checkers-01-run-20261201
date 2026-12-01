import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
# Papan 64 kotak (hanya kotak gelap dipakai); hitam +1, putih -1, raja 2/-2.
# Langkah diagonal: -9,-7 (putih maju) / +7,+9 (hitam maju).
D=(-9,-7,7,9)
def ok(s,d):
 f=s&7;r=s>>3
 return (f>0 and r>0) if d==-9 else (f<7 and r>0) if d==-7 else (f>0 and r<7) if d==7 else (f<7 and r<7)
def ds(p):return D if p*p==4 else D[2:] if p>0 else D[:2]
def jm(b,s,p,pa,ou):
 a=0
 for d in ds(p):
  m=s+d
  if ok(s,d) and ok(m,d) and b[m] and b[m]*p<0 and not b[s+2*d]:
   a=1;q=b[m];b[m]=0;b[s]=0;b[s+2*d]=p
   if(p==1 and s+2*d>55)or(p==-1 and s+2*d<8):ou.append(pa+[s+2*d])
   else:jm(b,s+2*d,p,pa+[s+2*d],ou)
   b[s+2*d]=0;b[s]=p;b[m]=q
 if not a and len(pa)>1:ou.append(pa)
def gm(b,s):
 c=[]
 for i,v in enumerate(b):
  if v*s>0:
   j=[];jm(b,i,v,[i],j);c+=j
 if c:return c
 o=[]
 for i,v in enumerate(b):
  if v*s>0:
   for d in ds(v):
    if ok(i,d) and not b[i+d]:o.append([i,i+d])
 return o
def ap(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(c-a)>9:n[(a+c)//2]=0
 n[m[-1]]=p
 if p==1 and m[-1]>55:n[m[-1]]=2
 if p==-1 and m[-1]<8:n[m[-1]]=-2
 return n
def ev(b,s):
 t=0
 for i,v in enumerate(b):
  if v==1:t+=100+7*(i>>3)
  elif v==-1:t-=100+7*(7-(i>>3))
  elif v==2:t+=180
  elif v==-2:t-=180
 return t*s
TT={};N=[0];CAP=10000
class A(Exception):pass
def qs(b,s,al,be,pl):
 v=ev(b,s)
 if v>=be:return be
 if v>al:al=v
 for m in gm(b,s):
  if abs(m[1]-m[0])>9:
   v=-qs(ap(b,m,s),-s,-be,-al,pl+1)
   if v>=be:return be
   if v>al:al=v
 return al
def ng(b,s,dp,al,be,pl):
 N[0]+=1
 if N[0]>CAP:raise A
 if dp==0:return qs(b,s,al,be,pl)
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 mv=gm(b,s)
 if not mv:return -99999+pl
 bm=None
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 mv.sort(key=lambda m:(-sum(1 for a,c in zip(m,m[1:]) if abs(c-a)>9),-abs(b[(m[0]+m[1])//2]) if abs(m[1]-m[0])>9 else 0))
 bs=-10**9;ao=al
 for m in mv:
  v=-ng(ap(b,m,s),-s,dp-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:break
 TT[k]=(dp,bs,2 if bs<=ao else 1 if bs>=be else 0,bm)
 return bs
def sq(n):return chr(97+n%8)+str(n//8+1)
def nm(m):return ''.join(sq(x) for x in m)
def ps(p):
 b=[0]*64
 for j,ch in enumerate(p[:32]):
  r=j//4;f=2*(j%4)+(r&1);i=r*8+f
  b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 return b
def mv(b,s,lg):
 if len(lg)==1:return lg[0]
 N[0]=0;TT.clear();be=lg[0]
 try:
  for dp in range(1,10):
   bs=-10**9;cb=be
   for m in lg:
    q=[]
    for x in range(0,len(m),2):q.append(8*(int(m[x+1])-1)+(ord(m[x])-97))
    v=-ng(ap(b,q,s),-s,dp-1,-10**9,10**9,1)
    if v>bs:bs=v;cb=m
   be=cb
 except A:pass
 return be
def call(o,d):
 q=urllib.request.Request(U+o,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(urllib.request.urlopen(q).read())
def main():
 while 1:
  g=call('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   p=g['position'];b=ps(p);s=1 if p[33]=='b' else -1
   m=mv(b,s,g['legal_moves'])
   g=call('/move',{'game':g['game'],'move':m})
if __name__=='__main__':main()

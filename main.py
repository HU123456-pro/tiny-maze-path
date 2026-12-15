import os,glob
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=glob.glob(i+'/*.in')[0]
L=open(f).read().splitlines()
t=int(L[0]);p=1;ans=[]
for _ in range(t):
 r,c=map(int,L[p].split());p+=1
 g=L[p:p+r];p+=r
 s=''.join(g);a=s.index('S');b=s.index('E')
 seen=bytearray(r*c);seen[a]=1
 q=[a];d=0;found=-1;head=0
 while head<len(q):
  nxt=[]
  for x in q[head:]:
   if x==b:found=d
   y,z=divmod(x,c)
   for v,w in((y-1,z),(y+1,z),(y,z-1),(y,z+1)):
    if 0<=v<r and 0<=w<c:
     k=v*c+w
     if not seen[k] and s[k]!='#':seen[k]=1;nxt.append(k)
  if found>=0 or not nxt:break
  head=len(q);q+=nxt;d+=1
 ans.append(str(found))
os.makedirs(o,exist_ok=True)
open(o+'/'+os.path.basename(f)[:-3]+'.out','w').write('\n'.join(ans)+'\n')

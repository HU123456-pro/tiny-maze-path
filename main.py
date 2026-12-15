import os
p='/input/'+os.listdir('/input')[0]
a=open(p).read().split();i=1;o=[]
for _ in[0]*int(a[0]):
 r,c=map(int,a[i:i+2]);i+=2;w=c+1;g='#'*w+'#'.join(a[i:i+r])+'#'*w;i+=r
 d={g.find('S'):0};q=[*d]
 for u in q:
  for v in(u-1,u+1,u-w,u+w):
   if g[v]!='#'and v not in d:d[v]=d[u]+1;q+=v,
 o+=str(d.get(g.find('E'),-1)),
open('/output/'+p[7:-2]+'out','w').write('\n'.join(o))

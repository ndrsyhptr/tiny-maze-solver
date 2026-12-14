import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0]
t=iter(open(i+'/'+n).read().split());N=next
f=open(o+'/'+n[:-2]+'out','w')
for _ in' '*int(N(t)):
 r,c=int(N(t)),int(N(t))+2;g='#'+'##'.join(N(t)for _ in' '*r)+'#'*c;d={g.find('S'):0};q=[*d]
 for p in q:
  for x in p-1,p+1,p-c,p+c:
   if g[x]>'#'and x not in d:d[x]=d[p]+1;q+=x,
 f.write(f"{d.get(g.find('E'),-1)}\n")

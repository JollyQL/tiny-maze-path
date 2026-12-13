from glob import*
i,=glob('/input/*');t=open(i).read().split();o=[];p=1
while t[p:]:
 r,c=map(int,t[p:p+2]);p+=2;w=c+1;g='#'*w+'#'.join(t[p:p+r])+'#'*w;p+=r
 f=g.index;d={f('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if y not in d and g[y]!='#':d[y]=d[x]+1;q+=y,
 o+=d.get(f('E'),-1),
print(*o,sep='\n',file=open('/output/'+i[7:-2]+'out','w'))

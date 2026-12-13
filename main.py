from glob import*
f,=glob('/input/*')
a=iter(open(f).read().split()[1:])
o=''
for r in a:
 R,C=int(r),int(next(a))+1
 g=list('#'*C+'#'.join(next(a)for _ in range(R))+'#'*C)
 s={g.index('S')};e=g.index('E');d=0
 while s and e not in s:
  d+=1;s={q for p in s for q in(p+1,p-1,p+C,p-C)if g[q]!='#'if[g.__setitem__(q,'#')]}
 o+=f'{d*(e in s)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)

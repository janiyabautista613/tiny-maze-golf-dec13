import os
i,o=os.getenv('MAKEFUN_INPUT_DIR','/input'),os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];h,t=open(o+'/'+f[:-2]+'out','w'),iter(open(i+'/'+f).read().split())
for r in[0]*int(next(t)):
 r,w=int(next(t)),int(next(t))+1;g='#'.join(map(next,[t]*r))+'#'*w;e,v=g.index('E'),{g.index('S')};q,d=v,0
 while q and e not in v:d+=1;q={x+d for x in q for d in(-1,1,-w,w)if g[x+d]in'.SE'}-v;v|=q
 print(d*(e in v)or-1,file=h)

import sys,re,json
p=sys.argv[1]; R=json.loads(open(sys.argv[2]).read())
out=[]
for l in open(p,encoding='utf-8').read().split('\n'):
  m=re.match(r'^(M\d#\d+) = ',l)
  if m and m.group(1) in R: l=m.group(1)+' = '+R[m.group(1)]
  out.append(l)
open(p,'w',encoding='utf-8').write('\n'.join(out))

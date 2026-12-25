import sys,re
sys.path.insert(0,'/home/claude/vampir_src/repo_ref/tools')
import fit
ch=sys.argv[1]; seen={}
box=None
for line in open(f'/tmp/p_{ch}.txt',encoding='utf-8'):
    if line.startswith('##'):
        box=line; continue
    m=re.match(r'\s+(M\d#\d+) = (.*)$',line.rstrip('\n'))
    if m:
        t=m.group(2); w=fit.width(t.replace('{PLAYER_NAME}','Christop'))
        if fit.wrap(t,240)>1 and m.group(1) not in seen: seen[m.group(1)]=(w,t)
for k,(w,t) in seen.items(): print(f'{k} = {t}')
print(len(seen),file=sys.stderr)

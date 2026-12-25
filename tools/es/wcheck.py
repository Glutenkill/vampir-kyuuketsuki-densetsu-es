import sys,re
sys.path.insert(0,'/home/claude/vampir_src/repo_ref/tools'); import fit
for l in open(sys.argv[1],encoding='utf-8'):
    m=re.match(r'^(M\d#\d+) = (.*)$',l.rstrip('\n'))
    if m:
        t=m.group(2).replace('{PLAYER_NAME}','Christop')
        if fit.wrap(t,240)>1: print('LONG',fit.width(t),l.strip())

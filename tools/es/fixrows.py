import json,glob,sys,re
B='/home/claude/vampir_src/repo_ref/work/translation/es/done/'
fx={}
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    m=re.match(r'^\s*(M\d#\d+) = (.*)$',line)
    if m: fx[m.group(1)]=m.group(2)
n=0
for p in glob.glob(B+'*.es.json'):
    d=json.load(open(p,encoding='utf-8')); ch=False
    for r in d:
        if r['id'] in fx:
            old=r['es']; new=fx[r['id']]
            # keep leading/trailing spaces of old
            if old.startswith(' ') and not new.startswith(' '): new=' '+new
            if old.endswith(' ') and not new.endswith(' '): new=new+' '
            r['es']=new; ch=True; n+=1
    if ch: json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('fixed',n,'of',len(fx))

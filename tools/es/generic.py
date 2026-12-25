import json,glob,os,re
def load(f): return json.load(open(f,encoding='utf-8'))
def save(f,d): json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# 3) generic rules
n=0
for f in glob.glob('es/done/*.es.json'):
    nm=os.path.basename(f)[:-8]; en=load(f'en/done/{nm}.en.json'); d=load(f); ch=False
    for a,r in zip(en,d):
        A,B=a['en'],r['es']; B0=B
        if A and set(A)<=set('!?') : B=A
        elif A[:1] in '!?,' and len(B)>1 and B[0] in '¡¿' and B[1] in '!?,': B=B[1:]
        if B and A.endswith(' ') and not B.endswith(' '): B=B+' '
        if B and A.startswith(' ') and not B.startswith(' ') and re.match(r'[\wÁÉÍÓÚÑáéíóúñ¿¡]',B): B=' '+B
        if B!=B0: r['es']=B; ch=True; n+=1
    if ch: save(f,d)
print('generic fixes',n)

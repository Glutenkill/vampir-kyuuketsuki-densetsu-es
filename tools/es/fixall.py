import json,glob,os,re
def L(k,p='M1_C_M1_STC'): return f'es/done/{p}_{k}.es.json'
def load(f): return json.load(open(f,encoding='utf-8'))
def save(f,d): json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# 1) realign shifted blocks: (block, index to split, first part, inserted)
for k,i,a,b in [('054',25,'la fábrica que está','al oeste de Calstatt.'),
                ('062',34,'La ropa suele coserla la señora de la casa,','¿verdad? Hilar, tejer...'),
                ('064',8,'no puede decir','¡algo así de repente!'),
                ('065',33,'Soy la criada de la familia Stanberg,','Luisa.'),
                ('067',24,'Si no llega temprano, todo se agotará,','¿sabe?')]:
    f=L(k); d=load(f); assert d[-1]['es']=='',k
    texts=[r['es'] for r in d][:-1]
    texts[i]=a; texts.insert(i+1,b)
    for r,t in zip(d,texts): r['es']=t
    save(f,d)
# 2) specific fixes
spec={('M1_C_M1_STC','076'):{27:'Dirijo la perfumería de la calle Sur del Alster',28:'.'},
      ('M1_C_M1_STC','079'):{27:',',28:'hablar con usted es lo que me mantiene'},
      ('M1_C_M1_STC','022'):{8:', ahora que lo miro, usted tiene'},
      ('M1_C_M1_STC','010'):{60:', joven amo.'},
      ('M1_C_M1_STC','002'):{24:'!'},('M1_C_M1_STC','003'):{76:'?'},
      ('M0_C_M0_STC','003'):{37:'!'},('M0_C_M0_STC','033'):{58:'  '}}
for (p,k),m in spec.items():
    f=L(k,p); d=load(f)
    for i,t in m.items(): d[i]['es']=t
    save(f,d)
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

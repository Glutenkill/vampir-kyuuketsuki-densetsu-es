import json,glob
es={}
for p in glob.glob('work/translation/es/done/*.es.json')+glob.glob('work/translation/es/extra/*.es.json'):
    for r in json.load(open(p,encoding='utf8')): es[r['id']]=r['es']
n=0
for p in glob.glob('work/translation/en/rows/*.json'):
    if p.endswith('.en.json'): continue
    rows=json.load(open(p,encoding='utf8')); ch=False
    for r in rows:
        if r['id'] in es: r['en']=es[r['id']]; r['done']=True; ch=True; n+=1
    if ch: json.dump(rows,open(p,'w',encoding='utf8'),ensure_ascii=False)
print('es rows applied',n)
# variants: translate English variant texts in rows
V=json.load(open('work/translation/es/variants.json',encoding='utf8')); nv=0
for p in glob.glob('work/translation/en/rows/*.json'):
    rows=json.load(open(p,encoding='utf8')); ch=False
    for r in rows:
        for v in r.get('variants') or []:
            src=v.get('en_orig',v.get('en'))
            if src in V: v['en_orig']=src; v['en']=V[src]; ch=True; nv+=1
    if ch: json.dump(rows,open(p,'w',encoding='utf8'),ensure_ascii=False)
print('variants applied',nv)

import json,glob,re,os
iss={}
def add(k,m): iss.setdefault(k,[]).append(m)
for p in sorted(glob.glob('es/done/*.es.json')):
    n=os.path.basename(p)[:-8]; en=json.load(open(f'en/done/{n}.en.json',encoding='utf-8')); es=json.load(open(p,encoding='utf-8'))
    if len(en)!=len(es): add('filas',f'{n} {len(en)}/{len(es)}'); continue
    for i,(a,b) in enumerate(zip(en,es)):
        A,B=a['en'],b['es']
        if a['id']!=b['id']: add('id',f'{n}:{i}')
        if (A=='')!=(B==''): add('vacio',f'{n}:{i} {A!r}|{B!r}')
        if A.startswith('<')!=B.startswith('<') or A.endswith('>')!=B.endswith('>'): add('<>',f'{n}:{i} {A!r}|{B!r}')
        if re.findall(r'\{[^}]*\}|\[[^\]]*\]|\\\w',A)!=re.findall(r'\{[^}]*\}|\[[^\]]*\]|\\\w',B): add('codigos',f'{n}:{i} {A!r}|{B!r}')
        if A[:1] in ',.!?' and B[:1]!=A[:1]: add('inicio',f'{n}:{i} {A!r}|{B!r}')
        if A[:1]==' '!=B[:1] or A[-1:]==' '!=B[-1:]: add('espacio',f'{n}:{i} {A!r}|{B!r}')
        if len(A)>12 and A==B and re.search('[a-z]{3}',A): add('sin_traducir',f'{n}:{i} {A!r}')
        if B.count('¿')>B.count('?') : add('¿?',f'{n}:{i} {B!r}')
        if B.count('¡')>B.count('!') : add('¡!',f'{n}:{i} {B!r}')
        if re.search(r'\b(the|you|and|what|with)\b',B): add('ingles',f'{n}:{i} {B!r}')
for k,v in iss.items():
    print('==',k,len(v))
    for x in v[:40]: print('  ',x)

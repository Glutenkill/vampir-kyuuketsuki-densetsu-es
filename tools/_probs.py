import sys,os,json
sys.argv=[sys.argv[0]]+sys.argv[1:]
import importlib.util
spec=importlib.util.spec_from_file_location('c',os.path.join(os.path.dirname(__file__),'_check_es.py')); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
import talk, fit
ch=sys.argv[1]
en,var=c.translations(ch)
seen=set(); bad={}
for m in talk.messages(ch,len(en)):
    bx,miss=c.boxes(m,en,var)
    if miss: continue
    jb,_=c.boxes(m,c.JP,{})
    for b,jl in zip(bx,jb):
        page=len(jl)>3
        n=sum(fit.wrap(l,264 if page else 240) for l in b)
        if n>(12 if page else 3):
            key=json.dumps(b)
            if key in seen: continue
            seen.add(key)
            ids=[p for p in m['parts'] if isinstance(p,int)]
            print('##',n,'|',' / '.join(b))
            for k in sorted(set(ids)):
                if en.get(k) and any(en[k] in l for l in b): print('   %s#%d = %s'%(ch,k,en[k]))

import cv2,numpy as np,os,sys
sys.path.insert(0,'/tmp/vtool')
import title,roles
SRC='/tmp/vid/frames/OP.STR[0][%04d].png'; OUT='/tmp/vid/new'; os.makedirs(OUT,exist_ok=True)
done=[]
# title
PM=title.logo_mask(cv2.imread(SRC%130)); idx=PM>0
def sat(f): return float((f[:,:,2].astype(int)-f[:,:,1].astype(int))[idx].mean())
pk=sat(cv2.imread(SRC%130)); base=sat(cv2.imread(SRC%100))
for i in range(100,192):
    f=cv2.imread(SRC%i); a=(sat(f)-base)/(pk-base)
    if a<0.04: continue
    a=min(1.0,a)
    cv2.imwrite(f'{OUT}/{i:04d}.png',title.compose(f,a,PM)); done.append(i)
R=[(186,247,220,'Productor'),(284,362,320,'Ayudante de dirección'),(383,462,430,'Programador principal'),
   (478,559,520,'Diseñador gráfico principal'),(634,718,670,'Diseñador de sonido principal')]
for s,e,p,tx in R:
    pf=cv2.imread(SRC%p); box=roles.role_box(pf); ps=roles.strength(pf,box)
    for i in range(s-6,e+7):
        f=cv2.imread(SRC%i); st=roles.strength(f,box)
        a=min(1.0,st/ps)
        if a<0.3: continue
        if os.path.exists(f'{OUT}/{i:04d}.png'): f=cv2.imread(f'{OUT}/{i:04d}.png')
        cv2.imwrite(f'{OUT}/{i:04d}.png',roles.process(f,box,a,tx,(235,235,235),13)); done.append(i)
print(len(set(done)))
x=['<?xml version="1.0"?>','<str-replace version="0.3">']
for i in sorted(set(done)): x.append(f'<replace frame="{i}">{OUT}/{i:04d}.png</replace>')
x.append('</str-replace>'); open('/tmp/vid/replace.xml','w').write('\n'.join(x))

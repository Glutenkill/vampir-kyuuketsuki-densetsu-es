import numpy as np,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1280,720,30
FB='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
FS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
PIR='/tmp/fonts/Pirata.ttf'
C='/home/claude/vampir-kyuuketsuki-densetsu-es/capturas/'
def fit(im):
    im=im.convert('RGB'); s=H/im.height; im=im.resize((int(im.width*s),H),Image.LANCZOS)
    bg=Image.new('RGB',(W,H)); bg.paste(im,((W-im.width)//2,0)); return bg
def caption(img,text,sub=None,a=1.0):
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle([0,0,W,130],fill=(0,0,0,int(170*a)))
    f=ImageFont.truetype(FB,44); bb=d.textbbox((0,0),text,font=f)
    d.text(((W-bb[2])//2,12),text,font=f,fill=(240,215,160,int(255*a)))
    if sub:
        f2=ImageFont.truetype(FS,26); bb=d.textbbox((0,0),sub,font=f2)
        d.text(((W-bb[2])//2,70),sub,font=f2,fill=(230,230,230,int(255*a)))
    return Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB')
def kb(img,t,dur,z0=1.0,z1=1.08):
    z=z0+(z1-z0)*t/dur; w,h=int(W/z),int(H/z); x=(W-w)//2; y=(H-h)//2
    return img.crop((x,y,x+w,y+h)).resize((W,H),Image.BILINEAR)
out=cv2.VideoWriter('/tmp/yt/v.mp4',cv2.VideoWriter_fourcc(*'mp4v'),FPS,(W,H))
def put(im): out.write(cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR))
# seg1: intro video title frames (15fps source) 4.5s
fr=[f'/tmp/vid/new/{i:04d}.png' for i in range(104,182) if os.path.exists(f'/tmp/vid/new/{i:04d}.png')]
n=int(4.5*FPS)
for k in range(n):
    src=fr[min(len(fr)-1,k*len(fr)//n)]; im=fit(Image.open(src))
    a=min(1,k/15); im=Image.blend(Image.new('RGB',(W,H)),im,a)
    put(caption(im,'Traducción al castellano','PlayStation · Artdink 1999',min(1,max(0,(k-20)/15))))
shots=[('01-portada.png','Pantalla de título en castellano','Con la firma de Glutenkill'),
('02-intro.png','Toda la historia traducida','Intro, escenas y finales'),
('06-ragash.png','Más de 22.000 líneas de diálogo','Medoekia, Calstatt y Londres'),
('07-historia.png','Textos ajustados a cada caja','Con tildes, ñ, ¿ y ¡'),
('10-medoekia.png','Aldeanos, misiones y lugares','Todo en español de España'),
('13-pausa.png','Menús y pantallas de estado','Gráficos redibujados'),
('14-opciones.png','Opciones y tarjeta de memoria','Todo en castellano'),
('16-intro-titulo.png','Vídeo de la intro retocado','Título y créditos en español')]
dur=2.6
for f,t,s in shots:
    base=fit(Image.open(C+f))
    for k in range(int(dur*FPS)):
        im=kb(base,k,dur*FPS)
        a=min(1,k/8); put(caption(im,t,s,a))
# end card
end=int(4.0*FPS)
for k in range(end):
    im=Image.new('RGB',(W,H),(8,4,10)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(PIR,140); bb=d.textbbox((0,0),'Vampir',font=f); d.text(((W-bb[2])//2,150),'Vampir',font=f,fill=(240,140,50))
    for y,(tx,fn,sz,col) in enumerate([('Kyuuketsuki Densetsu · Traducción al castellano',FB,40,(230,210,170)),('Traducción: Glutenkill',FS,32,(255,255,255)),('Parche gratuito en GitHub: Glutenkill/vampir-kyuuketsuki-densetsu-es',FS,24,(190,190,190))]):
        ff=ImageFont.truetype(fn,sz); bb=d.textbbox((0,0),tx,font=ff); d.text(((W-bb[2])//2,360+y*60),tx,font=ff,fill=col)
    a=min(1,k/12, (end-k)/12); put(Image.blend(Image.new('RGB',(W,H)),im,max(0,a)))
out.release()

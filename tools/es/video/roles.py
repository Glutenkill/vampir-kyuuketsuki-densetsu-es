import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
def th(g): return g.astype(int)-cv2.medianBlur(g,11).astype(int)
def role_box(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); t=th(g)
    y0,y1=98,110
    cols=np.where((t[y0:y1+1,60:260]>35).sum(0)>0)[0]
    return y0,y1,60+cols[0],60+cols[-1]
def strength(f,box):
    y0,y1,x0,x1=box
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); t=th(g)[y0-1:y1+2,x0-2:x1+3]
    v=np.sort(t.ravel())[-40:]; return max(0,v.mean())
def process(f,box,alpha,text,col,font_px):
    y0,y1,x0,x1=box
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); t=th(g)
    m=np.zeros(g.shape,np.uint8)
    sub=(t[y0-2:y1+3,x0-3:x1+4]>12).astype(np.uint8)*255
    m[y0-2:y1+3,x0-3:x1+4]=sub
    m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=1)
    o=cv2.inpaint(f,m,4,cv2.INPAINT_TELEA).astype(float)
    big=4;H,W=f.shape[:2]
    F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',font_px*big)
    a=Image.new('L',(W*big,H*big),0);d=ImageDraw.Draw(a)
    bb=d.textbbox((0,0),text,font=F); cx=160
    cb=d.textbbox((0,0),'H',font=F)
    d.text((cx*big-(bb[2]-bb[0])/2-bb[0], y1*big-cb[3]-big),text,font=F,fill=255)
    A=np.asarray(a.resize((W,H),Image.LANCZOS))/255.
    A=cv2.GaussianBlur(A,(0,0),0.5)[...,None]*alpha
    o=o*(1-A)+np.array(col)*A
    return np.clip(o,0,255).astype(np.uint8)

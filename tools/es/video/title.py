import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
def logo_mask(f):
    b,g,r=[f[:,:,i].astype(int) for i in range(3)]
    m=((r>70)&(r>g*1.5)&(r>b*1.5)).astype(np.uint8)*255
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>=6: keep[lab==i]=255
    return keep
W,H=320,240
def render_logo():
    big=4
    fv=ImageFont.truetype('/tmp/fonts/Pirata.ttf',74*big)
    fs=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',15*big)
    a=Image.new('L',(W*big,H*big),0);d=ImageDraw.Draw(a)
    t='Vampir';bb=d.textbbox((0,0),t,font=fv);x=(W*big-(bb[2]-bb[0]))//2-bb[0];y=62*big-bb[1]
    d.text((x,y),t,font=fv,fill=255)
    s=Image.new('L',(W*big,H*big),0);ds=ImageDraw.Draw(s)
    t2='La leyenda del vampiro';bb=ds.textbbox((0,0),t2,font=fs);ds.text(((W*big-(bb[2]-bb[0]))//2-bb[0],152*big-bb[1]),t2,font=fs,fill=255)
    a=a.resize((W,H),Image.LANCZOS);s=s.resize((W,H),Image.LANCZOS)
    A=np.asarray(a)/255.;S=np.asarray(s)/255.
    grad=np.zeros((H,W,3))
    for yy in range(H):
        p=min(1,max(0,(yy-62)/90))
        c=np.array([140,236,255])*(1-p)+np.array([25,50,215])*p if p<0.5 else np.array([50,140,250])*(1-(p-.5)*2)+np.array([15,15,150])*((p-.5)*2)
        grad[yy]=c
    out=cv2.dilate(np.maximum(A,S),np.ones((3,3)),iterations=2)
    return A,S,grad,out
A,S,G,O=render_logo()
def compose(f,alpha,peak_mask):
    m=logo_mask(f)
    if peak_mask is not None: m=np.maximum(m,peak_mask)
    d=cv2.dilate(m,np.ones((5,5),np.uint8),iterations=3)
    g=cv2.inpaint(f,d,6,cv2.INPAINT_TELEA).astype(float)
    k=min(1.0,alpha*2.5); g=f.astype(float)*(1-k)+g*k
    # soft dark band
    yy,xx=np.mgrid[0:H,0:W]
    band=np.exp(-(((yy-115)/60.)**2+((xx-160)/150.)**4))
    g*=1-0.45*alpha*band[...,None]
    o=O[...,None]*alpha; g=g*(1-o*0.85)+np.array([10,5,30])*o*0.85
    a=A[...,None]*alpha; g=g*(1-a)+G*a
    s=S[...,None]*alpha; g=g*(1-s)+np.array([60,60,230])*s
    return np.clip(g,0,255).astype(np.uint8)

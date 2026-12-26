"""Puts the finished pictures on one white board. No photos on this one."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/tmp/plants/GongpodTree2/'; W=1848; g=8
I=lambda s:cv2.imread(D+'r_%s.png'%s)
def row(names):
    n=len(names); w=(W-g*(n-1))//n; ims=[cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_CUBIC if w>a.shape[1] else cv2.INTER_AREA) for a in map(I,names)]; h=min(a.shape[0] for a in ims); r=np.full((h,W,3),255,np.uint8)
    for k,a in enumerate(ims): r[:,k*(w+g):k*(w+g)+w]=a[:h]
    return r,w
rows=[(['hero'],['AWAKE']),(['asleep','awake'],['ASLEEP','AWAKE']),(['hit1','hit2','hit3'],['WHAT IT DOES','','']),(['throat','gong'],['CLOSE UP',''])]
P=[row(r[0]) for r in rows]; H=sum(p[0].shape[0] for p in P)+g*(len(P)-1); B=np.full((H,W,3),255,np.uint8); y=0; T=[]
for (r,w),(n,l) in zip(P,rows):
    B[y:y+len(r)]=r; T+=[(k*(w+g),y,t) for k,t in enumerate(l) if t]; y+=len(r)+g
im=Image.fromarray(B[...,::-1]); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',22)
for x,y,t in T: d.rectangle((x,y,x+d.textlength(t,font=f)+20,y+36),fill='white'); d.text((x+10,y+5),t,font=f,fill=(20,20,20))
im.save(D+'gongpodtree_fantasy.png'); print(im.size)

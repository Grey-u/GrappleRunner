"""Lays the real photos (left) beside our clay model (right). Photos are for comparing only."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/tmp/plants/GongpodTree/'; R=D+'ref/'; W,H=900,600
def fit(a,box=None,W=W,H=H):
    if box: x0,y0,x1,y1=box; a=a[y0:y1,x0:x1]
    h,w=a.shape[:2]; s=max(W/w,H/h); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); y=(a.shape[0]-H)//2; x=(a.shape[1]-W)//2; return a[y:y+H,x:x+W]
ph=lambda n,b=None,**k: fit(cv2.imread(R+n+'.jpg'),b,**k); md=lambda v: cv2.imread(D+'r_%s.png'%v)
up=cv2.rotate(cv2.imread(R+'podreal.jpg')[385:715,0:1305],cv2.ROTATE_90_CLOCKWISE)                  # the real pod, turned to hang like ours
pod=np.hstack([fit(up,None,W=200),np.full((H,8,3),255,np.uint8),ph('gong_a',(215,50,1100,780),W=692)])
rows=[('WHOLE TREE',ph('whole2',(500,130,1290,657)),md('whole')),('BARE WOOD',ph('whole2',(30,130,660,550)),md('bare')),('TRUNK BASE',ph('base',(346,340,960,750)),md('base')),('BRANCH FORK',ph('fork',(100,60,1305,863)),md('fork')),('POD PAIR',pod,md('pod'))]
g=16; B=np.full((90+len(rows)*(H+g)+70,W*2+g*3,3),255,np.uint8)
for i,(n,a,b) in enumerate(rows): y=90+i*(H+g); B[y:y+H,g:g+W]=a; B[y:y+H,2*g+W:2*g+2*W]=b
im=Image.fromarray(B[...,::-1]); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',s)
d.text((g,22),'REAL TREES, REAL POD, REAL GONG',font=F(34),fill=0); d.text((2*g+W,22),'STAGE 2: CLAY GONGPOD TREE',font=F(34),fill=0)
for i,(n,_,_) in enumerate(rows): y=90+i*(H+g); d.rectangle((g,y,g+d.textlength(n,font=F(24))+20,y+40),fill='white'); d.text((g+10,y+6),n,font=F(24),fill=0)
d.text((g,B.shape[0]-52),'16.9 m tall, crown 23.6 x 19.2 m, 10 pod pairs about 1 m tall each. Photos: Wikimedia Commons, reference only.',font=F(22),fill=(60,60,60))
im.save(D+'gongpodtree_stage2.png'); print(im.size)

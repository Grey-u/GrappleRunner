# squash.py - packs pictures the way the Quest's graphics chip likes them (ASTC, 8x8 blocks): 16 times smaller in memory, so it can read them much faster.
# File: 'GTX1', width, height, how many sizes, block size, then the average colour of the smallest size (the game uses it to check that the picture arrived right), then the data.
# It also writes a .webp at half size, for browsers that can't read ASTC.       Run: python3 squash.py <file.npy> <name> [block]
import sys, struct, numpy as np, cv2, time
from astc_encoder import ASTCConfig, ASTCContext, ASTCImage, ASTCProfile, ASTCSwizzle, ASTCType
def squash(a,name,block=8,out='/home/claude/web/site/a/',normal=False,small=2,q=86,lossy_alpha=True,speed=60):
    t=time.time(); h,w=a.shape[:2]; cfg=ASTCConfig(ASTCProfile.LDR,block,block,1,speed); ctx=ASTCContext(cfg,2); sw=ASTCSwizzle.from_str('RGBA'); lv=[]; x=a.astype(np.float32)
    while True:
        im=ASTCImage(ASTCType.U8,x.shape[1],x.shape[0]); im.data=np.clip(x+.5,0,255).astype(np.uint8).tobytes(); lv.append(ctx.compress(im,sw)); last=x
        if min(x.shape[:2])<=4: break
        x=cv2.resize(x,(x.shape[1]//2,x.shape[0]//2),interpolation=cv2.INTER_AREA)
        if normal: n=x[...,:3]/127.5-1; n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-5; x[...,:3]=(n+1)*127.5
    av=last.reshape(-1,4).mean(0); f=open(out+name+'.gtx','wb'); f.write(b'GTX1'+struct.pack('<HHBBH4B',w,h,len(lv),block,0,*[int(v) for v in av])); [f.write(struct.pack('<I',len(b))+b) for b in lv]; size=f.tell(); f.close()
    s=cv2.resize(a,(w//small,h//small),interpolation=cv2.INTER_AREA); from PIL import Image; Image.fromarray(s).save(out+name+'.webp',quality=q,method=4,exact=True,alpha_quality=80)
    import os; print(f'{name}: {w}x{h}, {len(lv)} sizes, {size//1024} KB for the Quest, {os.path.getsize(out+name+".webp")//1024} KB otherwise, {time.time()-t:.0f} s',flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: squash(np.load(f'/home/claude/web/out3/{n}.npy'),n,normal=n.endswith('_n'))

import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a confident Danish chemical plant engineer, face in sharp focus looking straight at the camera, slight knowing smile, "
                "safety glasses pushed up, dark green work jacket, face and shoulders filling the right half of the frame, blurred solar panels and steel methanol tanks glowing at dusk behind, "
                "dramatic bright rim light, empty space on the left",seed=63)
except Exception as e: print('aiface failed',e)
print('AI PORTRAIT' if im is not None else 'FALLBACK GRAPHIC')
if im is not None:
    img=im.resize((W,H),Image.LANCZOS).convert('RGBA')
    arr=np.array(img)
    shift=360  # force the subject rightward so it can't land under the left-side text, regardless of how the model framed it
    shifted=np.empty_like(arr)
    shifted[:,shift:,:]=arr[:,:W-shift,:]
    shifted[:,:shift,:]=arr[:,:1,:]
    sh=shifted.astype(np.float32); g=np.clip(1-np.arange(W)/(W*.55),0,1)[None,:,None]
    sh[...,:3]*=(1-.6*g); img=Image.fromarray(sh.astype(np.uint8))
else:
    yy,xx=np.mgrid[0:H,0:W]; t=yy/H
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([10,30,14])[None,None]*(1-t[...,None])+np.array([8,18,40])[None,None]*t[...,None]
    bg[int(H*.66):]=(10,34,30)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple storage tank + sun panel silhouette, stands in for the AI portrait
    cx,cy=1480,760
    d.rounded_rectangle([cx-170,cy-360,cx+170,cy+180],radius=40,fill=(60,130,110),outline=(220,235,225),width=8)
    d.ellipse([cx-170,cy-400,cx+170,cy-320],fill=(70,150,125),outline=(220,235,225),width=8)
    for k in range(4):
        y0=cy-280+k*110; d.line([cx-170,y0,cx+170,y0],fill=(220,235,225),width=5)
    px,py=1140,900
    for r in range(3):
        d.polygon([(px+r*140,py),(px+120+r*140,py),(px+100+r*140,py-70),(px+20+r*140,py-70)],fill=(40,70,160),outline=(210,220,255),width=4)
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,290,'25 GREEN',130,(120,210,255))
text(60,420,'SHIPS.',150,(255,255,255))
text(60,610,'LESS GREEN',110,(255,214,0))
text(60,730,'FUEL?!',150,(255,80,90))
# flag
fl=Image.new('RGB',(300,204),(200,16,46)); fd=ImageDraw.Draw(fl); fd.rectangle([90,0,126,204],fill='white'); fd.rectangle([0,84,300,120],fill='white')
fa=np.array(fl); out=np.zeros((204+70,300,4),np.uint8)
for x in range(300):
    dy=int(math.sin(x/34)*(9+x*.06)+26); out[dy:dy+204,x,:3]=fa[:,x]; out[dy:dy+204,x,3]=255
fo=Image.fromarray(out); fo=fo.resize((int(fo.width*.7),int(fo.height*.7)),Image.LANCZOS); img.alpha_composite(fo,(1660,60)); ImageDraw.Draw(img).rectangle([1650,52,1657,230],fill=(215,201,168))
# starburst (placed clear of the shifted subject and of the left-side text stack)
sx,sy=1760,820
pts=[(sx+(165 if i%2==0 else 128)*math.cos(i*math.pi/14),sy+(165 if i%2==0 else 128)*math.sin(i*math.pi/14)) for i in range(28)]
d=ImageDraw.Draw(img); d.polygon(pts,fill=(255,214,0),outline=(0,0,0),width=8)
d.text((sx,sy-34),'42,000t',font=Fn(56),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'A YEAR',font=Fn(36),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail greenfuel.jpg',quality=93)

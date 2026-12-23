import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of an alert, intense Danish counter-drone radar operator, face in sharp focus looking straight at the camera, tense alarmed expression, headset on, dark tactical jacket, "
                "face and shoulders filling the right half of the frame, green radar glow and blurred command-center screens with glowing radar blips behind, "
                "dramatic bright rim light, empty space on the left",seed=47)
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
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([6,22,16])[None,None]*(1-t[...,None])+np.array([4,12,10])[None,None]*t[...,None]
    bg[int(H*.62):]=(4,14,12)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple radar dish silhouette on a mast, stands in for the AI portrait
    cx,cy=1480,560
    d.ellipse([cx-230,cy-120,cx+230,cy+140],outline=(120,200,160),width=14)
    d.pieslice([cx-230,cy-120,cx+230,cy+140],200,340,fill=(60,110,90))
    d.rectangle([cx-14,cy+10,cx+14,cy+420],fill=(90,100,110))
    d.ellipse([cx-60,cy+400,cx+60,cy+460],fill=(70,78,88))
    for rr in (90,160,230):
        d.ellipse([cx-rr,cy-rr+10,cx+rr,cy+rr+10],outline=(90,200,150),width=4)
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,280,'DRONES',210,(255,214,0))
text(60,480,'SHUT IT DOWN.',120,(255,255,255))
text(60,640,"DENMARK'S FIX:",80,(255,80,90))
text(60,780,'DRONE SHIELD',120,(120,190,255))
# flag
fl=Image.new('RGB',(300,204),(200,16,46)); fd=ImageDraw.Draw(fl); fd.rectangle([90,0,126,204],fill='white'); fd.rectangle([0,84,300,120],fill='white')
fa=np.array(fl); out=np.zeros((204+70,300,4),np.uint8)
for x in range(300):
    dy=int(math.sin(x/34)*(9+x*.06)+26); out[dy:dy+204,x,:3]=fa[:,x]; out[dy:dy+204,x,3]=255
fo=Image.fromarray(out); fo=fo.resize((int(fo.width*.7),int(fo.height*.7)),Image.LANCZOS); img.alpha_composite(fo,(1660,60)); ImageDraw.Draw(img).rectangle([1650,52,1657,230],fill=(215,201,168))
# starburst (placed clear of the shifted subject and of the left-side text stack)
sx,sy=1760,800
pts=[(sx+(165 if i%2==0 else 128)*math.cos(i*math.pi/14),sy+(165 if i%2==0 else 128)*math.sin(i*math.pi/14)) for i in range(28)]
d=ImageDraw.Draw(img); d.polygon(pts,fill=(255,214,0),outline=(0,0,0),width=8)
d.text((sx,sy-34),'4 HRS',font=Fn(66),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'SHUTDOWN',font=Fn(32),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail droneshield.jpg',quality=93)

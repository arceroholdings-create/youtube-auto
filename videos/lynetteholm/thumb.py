import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a determined focused Danish civil engineer, early 40s, face in sharp focus looking straight at the camera, "
                "hard hat pushed back on forehead, orange high-vis jacket, face and shoulders filling the right half of the frame, blurred construction cranes and "
                "grey harbor water glowing behind, dramatic bright rim light, empty space on the left",seed=142)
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
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([18,28,40])[None,None]*(1-t[...,None])+np.array([8,16,30])[None,None]*t[...,None]
    bg[int(H*.62):]=(12,30,46)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple water + crane silhouette, stands in for the AI portrait
    for x in range(0,W,6):
        dy=math.sin(x/70+1.3)*14
        d.line([(x,int(H*.64+dy)),(x+6,int(H*.64+math.sin((x+6)/70+1.3)*14))],fill=(30,70,110),width=10)
    cx,cy=1500,980
    d.rectangle([cx-16,cy-420,cx+16,cy],fill=(235,180,30),outline=(255,255,255),width=4)
    d.line([cx,cy-420,cx+260,cy-420],fill=(235,180,30),width=26)
    d.line([cx+260,cy-420,cx+260,cy-300],fill=(200,210,220),width=10)
    d.polygon([(cx+246,cy-300),(cx+274,cy-300),(cx+288,cy-250),(cx+232,cy-250)],fill=(200,210,220),outline=(255,255,255),width=4)
    d.line([cx-120,cy-420,cx-40,cy-520],fill=(235,180,30),width=18)
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,290,'BUILDING',100,(255,255,255))
text(60,420,'AN ISLAND.',140,(120,210,255))
text(60,610,'WILL IT PAY',110,(255,214,0))
text(60,730,'FOR ITSELF?',110,(255,80,90))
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
d.text((sx,sy-34),'35,000',font=Fn(50),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'PEOPLE BY 2070',font=Fn(28),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail lynetteholm.jpg',quality=93)

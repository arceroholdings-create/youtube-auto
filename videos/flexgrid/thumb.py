import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a shocked amazed grid engineer, face in sharp focus looking straight at the camera, mouth open, "
                "orange hi-vis jacket and white hard hat, face and shoulders filling the right half of the frame, blurred rows of large grid-scale battery containers and wind turbines behind, "
                "dramatic bright rim light, empty space on the left",seed=27)
except Exception as e: print('aiface failed',e)
print('AI PORTRAIT' if im is not None else 'FALLBACK GRAPHIC')
if im is not None:
    img=im.resize((W,H),Image.LANCZOS).convert('RGBA')
    # shift the generated portrait rightward: the model often places the face closer to
    # center than the prompt asked for, which lets the flag/starburst clip into it. Keep only
    # the left 55% of the frame and rescale it to full width, so remaining content (the
    # face) is magnified and pushed well clear of the left text block and the flag/starburst.
    cw=img.crop((0,0,int(W*0.55),H)); img=cw.resize((W,H),Image.LANCZOS)
    sh=np.array(img).astype(np.float32); g=np.clip(1-np.arange(W)/(W*.5),0,1)[None,:,None]
    sh[...,:3]*=(1-.6*g); img=Image.fromarray(sh.astype(np.uint8))
else:
    yy,xx=np.mgrid[0:H,0:W]; t=yy/H
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([10,30,20])[None,None]*(1-t[...,None])+np.array([10,24,48])[None,None]*t[...,None]
    bg[int(H*.68):]=(14,40,76)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    for k,(cx,sc) in enumerate([(1280,1.0),(1560,1.2)]):
        bw,bh=int(180*sc),int(420*sc); bx,by=cx-bw//2,int(H*.78)-bh
        d.rounded_rectangle([bx,by,bx+bw,by+bh],radius=int(18*sc),fill=(40,70,60),outline=(120,220,160),width=int(6*sc))
        fh=int(bh*.55)
        d.rounded_rectangle([bx+14,by+bh-fh-14,bx+bw-14,by+bh-14],radius=int(10*sc),fill=(95,211,141))
    for k,(cx,sc) in enumerate([(1790,.8)]):
        base=int(H*.78); hh=int(420*sc); d.polygon([(cx-7*sc,base),(cx+7*sc,base),(cx+3*sc,base-hh),(cx-3*sc,base-hh)],fill=(235,238,245))
        for a in (0,120,240):
            an=math.radians(a+25*k); d.line([(cx,base-hh),(cx+260*sc*math.sin(an),base-hh-260*sc*math.cos(an))],fill=(235,238,245),width=int(9*sc))
        d.ellipse([cx-12*sc,base-hh-12*sc,cx+12*sc,base-hh+12*sc],fill=(235,238,245))
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,330,'184%',300,(255,214,0))
text(60,560,'WIND.',240,(255,255,255))
text(60,740,'PRICES UP',120,(255,80,90))
text(60,870,'ANYWAY?',120,(120,220,160))
# flag
fl=Image.new('RGB',(300,204),(200,16,46)); fd=ImageDraw.Draw(fl); fd.rectangle([90,0,126,204],fill='white'); fd.rectangle([0,84,300,120],fill='white')
fa=np.array(fl); out=np.zeros((204+70,300,4),np.uint8)
for x in range(300):
    dy=int(math.sin(x/34)*(9+x*.06)+26); out[dy:dy+204,x,:3]=fa[:,x]; out[dy:dy+204,x,3]=255
fo=Image.fromarray(out); fo=fo.resize((int(fo.width*.7),int(fo.height*.7)),Image.LANCZOS); img.alpha_composite(fo,(1120,830)); ImageDraw.Draw(img).rectangle([1110,822,1117,990],fill=(215,201,168))
# starburst
sx,sy=1010,330
pts=[(sx+(165 if i%2==0 else 128)*math.cos(i*math.pi/14),sy+(165 if i%2==0 else 128)*math.sin(i*math.pi/14)) for i in range(28)]
d=ImageDraw.Draw(img); d.polygon(pts,fill=(255,214,0),outline=(0,0,0),width=8)
d.text((sx,sy-34),'+286',font=Fn(74),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'MW BATTERY',font=Fn(38),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail flexgrid.jpg',quality=93)

import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic upper-body portrait of a shocked amazed Danish farmer, entire head fully in frame with headroom above the hair, "
                "both eyes wide open and clearly visible, full face from forehead to chin in sharp focus looking straight at the camera, mouth open, "
                "weathered green work jacket, head and shoulders centered in the right half of the frame, blurred autonomous seeding robot and green crop field behind, "
                "dramatic bright rim light, empty space on the left",seed=7)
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
    bg[int(H*.68):]=(22,50,34)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple field-robot silhouette: boxy chassis on four wheels, a solar panel and an antenna
    rx,ry,rw,rh=1280,int(H*.60),420,160
    d.rounded_rectangle([rx,ry,rx+rw,ry+rh],radius=22,fill=(235,238,245),outline=(20,30,20),width=6)
    d.rounded_rectangle([rx+24,ry-34,rx+rw-24,ry+10],radius=10,fill=(70,150,235),outline=(20,30,20),width=5)
    for wx in (rx+50,rx+rw-50):
        d.ellipse([wx-46,ry+rh-30,wx+46,ry+rh+62],fill=(30,30,34),outline=(10,10,10),width=6)
    d.line([(rx+rw-70,ry-34),(rx+rw-70,ry-130)],fill=(235,238,245),width=8)
    d.ellipse([rx+rw-82,ry-152,rx+rw-58,ry-128],fill=(255,214,0))
    # a row of small seedlings trailing behind the robot
    for i in range(7):
        sxp=rx-60-i*70; syb=ry+rh+40
        d.line([(sxp,syb),(sxp,syb-46)],fill=(95,211,141),width=8)
        d.ellipse([sxp-22,syb-70,sxp+22,syb-34],fill=(95,211,141))
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,330,'500+',300,(255,214,0))
text(60,560,'ROBOTS.',220,(255,255,255))
text(60,740,'ONE FIRM',115,(120,220,160))
text(60,870,'WENT BUST.',115,(255,80,90))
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
d.text((sx,sy-34),'$17M',font=Fn(74),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'RAISED. BUST.',font=Fn(34),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail fieldbots.jpg',quality=93)

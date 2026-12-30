import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a shocked male utility engineer in an orange hi-vis jacket and white hard hat, standing knee-deep in floodwater "
                "inside a large concrete storm tunnel, headlamp beam cutting through the dark, face in sharp focus looking straight at the camera, mouth open in surprise, "
                "face and shoulders filling the right half of the frame, blurred flooded tunnel and rushing water behind, dramatic blue-green rim light, empty space on the left",seed=23)
except Exception as e: print('aiface failed',e)
print('AI PORTRAIT' if im is not None else 'FALLBACK GRAPHIC')
if im is not None:
    img=im.resize((W,H),Image.LANCZOS).convert('RGBA')
    sh=np.array(img).astype(np.float32); g=np.clip(1-np.arange(W)/(W*.55),0,1)[None,:,None]
    sh[...,:3]*=(1-.6*g); img=Image.fromarray(sh.astype(np.uint8))
else:
    yy,xx=np.mgrid[0:H,0:W]; t=yy/H
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([60,30,10])[None,None]*(1-t[...,None])+np.array([10,24,48])[None,None]*t[...,None]
    bg[int(H*.68):]=(14,40,76)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple storm-cloud-over-city silhouette, stands in for the AI portrait
    cloud_cx,cloud_cy=1480,330
    for dx,dy,r in [(-180,20,130),(-70,-40,160),(70,-30,170),(190,10,130),(0,60,180)]:
        d.ellipse([cloud_cx+dx-r,cloud_cy+dy-r,cloud_cx+dx+r,cloud_cy+dy+r],fill=(70,80,96))
    rnd=random.Random(5)
    for i in range(14):
        rx=cloud_cx-260+rnd.random()*560; ry0=cloud_cy+150+rnd.random()*60
        d.line([(rx,ry0),(rx-26,ry0+170)],fill=(120,180,235),width=7)
    base=int(H*.68)
    for k,cx in enumerate([1220,1420,1640,1830]):
        bw=90+(k*37)%60; bh=240+(k*61)%220
        d.rectangle([cx-bw/2,base-bh,cx+bw/2,base],fill=(30,42,58))
        for wy in range(int(bh//44)):
            for wx in range(max(1,int(bw//34))):
                d.rectangle([cx-bw/2+10+wx*34,base-bh+12+wy*44,cx-bw/2+28+wx*34,base-bh+32+wy*44],fill=(90,120,150))
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,330,'FLOOD',230,(255,80,90))
text(60,560,'ONCE.',230,(255,255,255))
text(60,760,'NEVER',140,(255,214,0))
text(60,900,'AGAIN?',140,(120,190,255))
# flag
fl=Image.new('RGB',(300,204),(200,16,46)); fd=ImageDraw.Draw(fl); fd.rectangle([90,0,126,204],fill='white'); fd.rectangle([0,84,300,120],fill='white')
fa=np.array(fl); out=np.zeros((204+70,300,4),np.uint8)
for x in range(300):
    dy=int(math.sin(x/34)*(9+x*.06)+26); out[dy:dy+204,x,:3]=fa[:,x]; out[dy:dy+204,x,3]=255
fo=Image.fromarray(out); fo=fo.resize((int(fo.width*.7),int(fo.height*.7)),Image.LANCZOS); img.alpha_composite(fo,(1000,790)); ImageDraw.Draw(img).rectangle([990,782,997,960],fill=(215,201,168))
# starburst
sx,sy=1010,330
pts=[(sx+(165 if i%2==0 else 128)*math.cos(i*math.pi/14),sy+(165 if i%2==0 else 128)*math.sin(i*math.pi/14)) for i in range(28)]
d=ImageDraw.Draw(img); d.polygon(pts,fill=(255,214,0),outline=(0,0,0),width=8)
d.text((sx,sy-34),'11BN',font=Fn(80),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'KR PLAN',font=Fn(44),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail cloudburst.jpg',quality=93)

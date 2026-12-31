import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a shocked middle-aged businessman in a dark suit with a loosened navy tie, standing on a ship deck with offshore wind turbines visible in the hazy background, "
                "a huge red falling stock-chart line glowing beside him, mouth open in surprise, eyebrows raised, face in sharp focus looking straight at the camera, "
                "face and shoulders filling the right half of the frame, blurred grey ocean and turbines behind, dramatic stormy blue-grey rim light, empty space on the left",seed=41)
except Exception as e: print('aiface failed',e)
print('AI PORTRAIT' if im is not None else 'FALLBACK GRAPHIC')
if im is not None:
    img=im.resize((W,H),Image.LANCZOS).convert('RGBA')
    # shift the generated portrait rightward: the model often places the face closer to
    # center than the prompt asked for, which lets text/starburst clip into it. Keep only
    # the left 55% of the frame and rescale it to full width, so remaining content (the
    # face) is magnified and pushed well clear of the left text block and the starburst.
    cw=img.crop((0,0,int(W*0.55),H)); img=cw.resize((W,H),Image.LANCZOS)
    sh=np.array(img).astype(np.float32); g=np.clip(1-np.arange(W)/(W*.5),0,1)[None,:,None]
    sh[...,:3]*=(1-.6*g); img=Image.fromarray(sh.astype(np.uint8))
else:
    yy,xx=np.mgrid[0:H,0:W]; t=yy/H
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([10,16,30])[None,None]*(1-t[...,None])+np.array([8,22,40])[None,None]*t[...,None]
    bg[int(H*.7):]=(10,26,46)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple turbine silhouettes + falling stock line, stand in for the AI portrait
    base=int(H*.86)
    for k,cx in enumerate([1280,1480,1700,1860]):
        hgt=300+(k*53)%140; hw=10
        d.rectangle([cx-hw,base-hgt,cx+hw,base],fill=(26,38,56))
        d.ellipse([cx-16,base-hgt-16,cx+16,base-hgt+16],fill=(30,44,64))
        for b in range(3):
            ang=b*2.094+k*0.4
            bx,by=cx+math.cos(ang)*95,base-hgt+math.sin(ang)*95
            d.line([(cx,base-hgt),(bx,by)],fill=(34,50,72),width=14)
    rnd=random.Random(7)
    pts=[(1120,260)]
    for i in range(1,16):
        x=1120+i*46; y=pts[-1][1]+rnd.uniform(14,48)
        pts.append((x,min(y,860)))
    d.line(pts,fill=(255,70,90),width=10,joint='curve')
    for i in range(0,len(pts),3): d.ellipse([pts[i][0]-6,pts[i][1]-6,pts[i][0]+6,pts[i][1]+6],fill=(255,70,90))
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,330,'CRISIS',230,(255,80,90))
text(60,560,'AT SEA.',230,(255,255,255))
text(60,760,'CAN IT',140,(255,214,0))
text(60,900,'RECOVER?',140,(120,190,255))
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
d.text((sx,sy-34),'-83%',font=Fn(80),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'STOCK FALL',font=Fn(40),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail orsted.jpg',quality=93)

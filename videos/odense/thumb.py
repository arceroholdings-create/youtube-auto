import sys, math, random
sys.path.insert(0,'../../youtube'); sys.path.insert(0,'/root/rm/../../youtube')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
im=None
try:
    from aiface import portrait
    im=portrait("photorealistic close-up portrait of a shocked amazed Danish robotics engineer, early 40s, face in sharp focus looking straight at the camera, mouth open in surprise, "
                "safety glasses pushed up on forehead, dark grey work jacket, face and shoulders filling the right half of the frame, blurred orange robot arm and factory floor glowing behind, "
                "dramatic bright rim light, empty space on the left",seed=77)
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
    bg=np.zeros((H,W,3),np.float32); bg[...]=np.array([20,24,36])[None,None]*(1-t[...,None])+np.array([10,14,28])[None,None]*t[...,None]
    bg[int(H*.66):]=(16,20,32)
    img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(img)
    # simple robot-arm silhouette, stands in for the AI portrait
    bx,by=1480,940
    d.ellipse([bx-90,by-40,bx+90,by+40],fill=(235,140,30),outline=(255,255,255),width=8)
    j1=(bx-10,by-30)
    d.line([bx,by,j1[0],j1[1]-260],fill=(235,140,30),width=70)
    d.ellipse([j1[0]-55,j1[1]-260-55,j1[0]+55,j1[1]-260+55],fill=(235,140,30),outline=(255,255,255),width=8)
    j2=(j1[0]+230,j1[1]-380)
    d.line([j1[0],j1[1]-260,j2[0],j2[1]],fill=(235,140,30),width=58)
    d.ellipse([j2[0]-42,j2[1]-42,j2[0]+42,j2[1]+42],fill=(235,140,30),outline=(255,255,255),width=8)
    gx,gy=j2[0]+170,j2[1]-60
    d.line([j2[0],j2[1],gx,gy],fill=(200,210,220),width=30)
    d.polygon([(gx-14,gy-60),(gx+14,gy-60),(gx+30,gy+6),(gx-30,gy+6)],fill=(200,210,220),outline=(255,255,255),width=6)
d=ImageDraw.Draw(img)
def text(x,y,s,sz,fill,sw=12):
    lay=Image.new('RGBA',(W,H)); ImageDraw.Draw(lay).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,290,'THEY BUILT',100,(255,255,255))
text(60,420,'THE ROBOT.',140,(120,210,255))
text(60,610,'NOW CHINA',110,(255,214,0))
text(60,730,'UNDERCUTS IT',110,(255,80,90))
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
d.text((sx,sy-34),'100,000',font=Fn(52),fill=(200,16,46),anchor='mm'); d.text((sx,sy+44),'COBOTS SOLD',font=Fn(32),fill=(10,10,10),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail odense.jpg',quality=93)

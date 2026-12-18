import numpy as np, cv2, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
yy,xx=np.mgrid[0:H,0:W]
bg=np.zeros((H,W,3),np.float32); bg[:]=(10,8,24)
bg+= (np.clip(1-(((xx-1350)/1100)**2+((yy-540)/800)**2),0,1)[...,None])*np.array([30,18,50])
rng=random.Random(3)
for _ in range(260): x,y=rng.randrange(W),rng.randrange(H); cv2.circle(bg,(x,y),rng.choice([1,1,2]),(220,220,255),-1)
# Jupiter
cx,cy,r=1400,470,330
d=np.sqrt((xx-cx)**2+(yy-cy)**2)
m=(d<r)
bands=np.sin((yy-cy)/r*14+np.sin((xx-cx)/90)*.6)*.5+.5
col=np.array([210,160,105])[None,None,:]*(0.65+.35*bands[...,None])+np.array([40,10,-10])*(np.sin((yy-cy)/r*5)[...,None]*.5)
shade=np.clip(1.15-((xx-cx+90)**2+(yy-cy+70)**2)**.5/(r*1.45),.15,1)[...,None]
j=col*shade
bg=np.where(m[...,None],j,bg)
glow=cv2.GaussianBlur(m.astype(np.float32),(0,0),40)[...,None]*np.array([90,50,20]); bg=np.clip(bg+glow*(1-m[...,None]),0,255)
cv2.circle(bg,(1030,740),34,(255,242,196),-1)  # Io
img=Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
# light beam from Io to the left
lay=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(lay)
ld.polygon([(1030,740),(0,610),(0,830)],fill=(255,226,120,170)); lay=lay.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(lay)
Fn=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
def text(x,y,s,sz,fill,sw=12):
    sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).text((x,y+10),s,font=Fn(sz),fill=(0,0,0,255),stroke_width=sw+8,stroke_fill=(0,0,0,255),anchor='ls')
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(img).text((x,y),s,font=Fn(sz),fill=fill,stroke_width=sw,stroke_fill=(0,0,0),anchor='ls')
text(60,300,'A DANE',270,(255,214,0))
text(60,500,'TIMED LIGHT',150,(255,255,255))
text(60,660,'USING A MOON',118,(120,190,255))
# flag
fl=Image.new('RGB',(330,224),(200,16,46)); fd=ImageDraw.Draw(fl); fd.rectangle([100,0,140,224],fill='white'); fd.rectangle([0,92,330,132],fill='white')
fa=np.array(fl); out=np.zeros((224+80,330,4),np.uint8)
for x in range(330):
    dy=int(math.sin(x/36)*(10+x*.07)+30); out[dy:dy+224,x,:3]=fa[:,x]; out[dy:dy+224,x,3]=255
img.alpha_composite(Image.fromarray(out),(110,740)); ImageDraw.Draw(img).rectangle([98,730,108,1010],fill=(215,201,168))
# starburst
sx,sy=640,880
pts=[(sx+(150 if i%2==0 else 118)*math.cos(i*math.pi/14),sy+(150 if i%2==0 else 118)*math.sin(i*math.pi/14)) for i in range(28)]
d=ImageDraw.Draw(img); d.polygon(pts,fill=(255,214,0),outline=(0,0,0),width=8)
d.text((sx,sy-38),'THE YEAR',font=Fn(40),fill=(10,10,10),anchor='mm'); d.text((sx,sy+22),'1676',font=Fn(92),fill=(200,16,46),anchor='mm')
d.rectangle([0,0,W-1,H-1],outline=(255,214,0),width=22)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('Thumbnail Romer.jpg',quality=93)

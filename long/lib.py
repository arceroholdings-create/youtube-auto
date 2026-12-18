import numpy as np, cv2, math, random, cairocffi as C
W,H=1920,1080
I='/root/real/pk/package/example/'
day=cv2.imread(I+'img/earth-blue-marble.jpg'); TH,TW=day.shape[:2]
night=cv2.resize(cv2.imread(I+'img/earth-night.jpg'),(TW,TH))
water=cv2.resize(cv2.imread(I+'img/earth-water.png',0),(TW,TH))
cl=cv2.imread(I+'clouds/clouds.png',-1); cl=cv2.resize(cl,(TW,TH)); clouds=cl[:,:,3] if cl.shape[2]==4 else cl[:,:,0]
stars=cv2.resize(cv2.imread(I+'img/night-sky.png'),(2112,1188))
def rgb(h): return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:],16)/255)
CREAM='f3ecdd';OCHRE='f0a848';BLUE='63b3e8';RED='e06a4e';INK='0b121c';GREEN='7fb069';GREY='93a3ad'
class F:
    def __init__(s,a):
        s.a=a; s.s=C.ImageSurface(C.FORMAT_ARGB32,W,H,data=memoryview(a).cast('B'),stride=W*4); s.c=C.Context(s.s)
    def col(s,h,al=1): s.c.set_source_rgba(*rgb(h),al)
    def rect(s,x,y,w,h,col,al=1): s.col(col,al); s.c.rectangle(x,y,w,h); s.c.fill()
    def circ(s,x,y,r,col,al=1,lw=0):
        s.c.new_path(); s.c.arc(x,y,max(r,0.1),0,2*math.pi); s.col(col,al)
        if lw: s.c.set_line_width(lw); s.c.stroke()
        else: s.c.fill()
    def ell(s,x,y,rx,ry,col,al=1,rot=0,lw=0):
        c=s.c; c.new_path(); c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.arc(0,0,1,0,2*math.pi); c.restore(); s.col(col,al)
        if lw: c.set_line_width(lw); c.stroke()
        else: c.fill()
    def line(s,pts,col,lw=4,al=1,dash=None):
        c=s.c; c.set_dash(dash or []); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); s.col(col,al); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke(); c.set_dash([])
    def poly(s,pts,col,al=1):
        c=s.c; c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); s.col(col,al); c.fill()
    def text(s,t,x,y,size=48,col=CREAM,al=1,anchor='m',bold=False,shadow=True):
        if shadow and size>=36 and y>925: y=915
        c=s.c; c.select_font_face('Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(size)
        w=c.text_extents(t)[4]; x-=w/2 if anchor=='m' else (w if anchor=='r' else 0)
        if shadow: c.set_source_rgba(0,0,0,.55*al); c.move_to(x+3,y+3); c.show_text(t)
        s.col(col,al); c.move_to(x,y); c.show_text(t); c.new_path()
    def grad(s,top,bot,y0=0,y1=H):
        g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*rgb(top)); g.add_color_stop_rgb(1,*rgb(bot)); s.c.set_source(g); s.c.rectangle(0,y0,W,y1-y0); s.c.fill()
def canvas(): a=np.zeros((H,W,4),np.uint8); a[:,:,3]=255; return a
def space(a,t):
    dx=int(t*6)%190; dy=int(t*2)%100; a[:,:,:3]=stars[dy:dy+H,dx:dx+W]
def vec(lat,lon):
    a,o=math.radians(lat),math.radians(lon); return np.array([math.cos(a)*math.sin(o),math.sin(a),math.cos(a)*math.cos(o)],np.float32)
def basis(vlat,vlon,roll=0):
    f=vec(vlat,vlon); o=math.radians(vlon); rt=np.array([math.cos(o),0,-math.sin(o)],np.float32); up=np.cross(f,rt)
    r=math.radians(roll); return rt*math.cos(r)-up*math.sin(r), up*math.cos(r)+rt*math.sin(r), f
def sphere(a,cx,cy,R,B,sun,tex=None,glowc=(230,160,70),spin=0,earth=True):
    """sun: unit vector in body coords"""
    x0,x1=max(0,int(cx-R*1.1)),min(W,int(cx+R*1.1)+1); y0,y1=max(0,int(cy-R*1.1)),min(H,int(cy+R*1.1)+1)
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid((np.arange(x0,x1,dtype=np.float32)-np.float32(cx))/np.float32(R),(np.float32(cy)-np.arange(y0,y1,dtype=np.float32))/np.float32(R))
    r2=X*X+Y*Y; Z=np.sqrt(np.clip(1-r2,0,1)); rt,up,f=B
    nx,ny,nz=[X*rt[i]+Y*up[i]+Z*f[i] for i in range(3)]
    t=day if tex is None else tex; th,tw=t.shape[:2]
    u=(((np.arctan2(nx,nz)/(2*np.pi)+.5+spin/360)%1)*(tw-1)).astype(np.float32); v=((.5-np.arcsin(np.clip(ny,-1,1))/np.pi)*(th-1)).astype(np.float32)
    rm=lambda im,uu=u: cv2.remap(im,uu,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    D=rm(t).astype(np.float32); mu=nx*sun[0]+ny*sun[1]+nz*sun[2]
    k=np.clip((mu+.12)/.3,0,1)[...,None]; lit=D*(.3+.9*np.clip(mu,0,1))[...,None]
    if earth and tex is None:
        w=rm(water).astype(np.float32)/255; c=rm(clouds,(u+spin*3)%(TW-1)).astype(np.float32)/255*.85
        hz=np.clip(2*mu*(nx*f[0]+ny*f[1]+nz*f[2])-float(np.dot(sun,f)),0,1); lit+=(hz**40*w*110)[...,None]
        lit=lit*(1-c[...,None])+(c*255*(.15+.85*np.clip(mu,0,1)))[...,None]
        dark=rm(night).astype(np.float32)*np.array([.55,.85,1.15],np.float32)*(1-c[...,None]*.7)+D*.06
    else: dark=D*.1
    out=lit*k+dark*(1-k)+((1-Z)**2.5*np.clip(mu+.35,0,1))[...,None]*np.array(glowc,np.float32)
    roi=a[y0:y1,x0:x1,:3]; sub=roi.astype(np.float32); rr=np.sqrt(r2)
    sx,sy=float(np.dot(sun,rt)),float(np.dot(sun,up))
    gl=(np.exp(-np.clip(rr-1,0,None)*40)*np.clip(X*sx+Y*sy+.6,0,1)*(rr>1))[...,None]
    sub+=gl*np.array(glowc,np.float32)*.8
    al=np.clip((1-rr)*R+.5,0,1)[...,None]
    roi[:]=np.clip(out*al+sub*(1-al),0,255).astype(np.uint8)
def marker(F_,cx,cy,R,B,lat,lon,label=None,t=0):
    p=vec(lat,lon); rt,up,f=B
    if p@f>.15:
        x,y=cx+R*(p@rt),cy-R*(p@up); F_.circ(x,y,14+4*math.sin(t*4),OCHRE,1,4); F_.circ(x,y,4,OCHRE)
        if label: F_.text(label,x+28,y+10,32,anchor='l')
def noise_tex(seed,cols,bands=False,amp=1.0,h=512):
    rng=np.random.default_rng(seed); w=h*2; acc=np.zeros((h,w),np.float32); tot=0
    for o,weight in [(8,1),(16,.6),(32,.4),(64,.25),(128,.15)]:
        n=rng.random((o if not bands else o, (o*2) if not bands else 3)).astype(np.float32)
        n=np.concatenate([n,n[:,:1]],1); acc+=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)*weight; tot+=weight
    acc/=tot; acc=np.clip((acc-.5)*amp*1.8+.5,0,1)
    cols=np.array([[int(c[4:],16),int(c[2:4],16),int(c[0:2],16)] for c in cols],np.float32)
    xs=np.linspace(0,1,len(cols))
    return np.stack([np.interp(acc,xs,cols[:,i]) for i in range(3)],2).astype(np.uint8)
def sun_glow(a,cx,cy,r):
    x0,x1=max(0,int(cx-r*5)),min(W,int(cx+r*5)); y0,y1=max(0,int(cy-r*5)),min(H,int(cy+r*5))
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid(np.arange(x0,x1,2,dtype=np.float32)-cx,np.arange(y0,y1,2,dtype=np.float32)-cy)
    d=np.sqrt(X*X+Y*Y)/r
    g=np.where(d<1,1.0,np.exp(-(d-1)*1.6)*.85).astype(np.float32)
    g=cv2.resize(g,(x1-x0,y1-y0))[...,None]
    core=cv2.resize(np.clip(1.2-d,0,1).astype(np.float32),(x1-x0,y1-y0))[...,None]
    col=np.array([60,170,255],np.float32)+core*np.array([180,75,0],np.float32)
    roi=a[y0:y1,x0:x1,:3]; roi[:]=np.clip(roi*(1-g)+col*g,0,255).astype(np.uint8)

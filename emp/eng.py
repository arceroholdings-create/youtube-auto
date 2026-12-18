import sys; sys.path.insert(0,'/root/long')
import numpy as np, cv2, math, json, random
from shapely.geometry import shape, Polygon, MultiPolygon, box
from shapely.ops import unary_union
import lib
from lib import F, W, H, rgb, CREAM, OCHRE, BLUE, RED, INK, GREY
def hx(h,al=1): r,g,b=rgb(h); return (int(b*255),int(g*255),int(r*255),255)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def seg(t,s,d=.5): return min(1,max(0,(t-s)/d))
def back(x): x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
SEA0,SEA1,LAND='07121f','12304d','2c3b4b'
# ---------- map data ----------
D={}
for r in ('50m','10m'):
    D[r]={}
    for f in json.load(open(f'/root/emp/c{r}.json'))['features']:
        D[r][f['properties']['name']]=shape(f['geometry'])
def polys(g): return list(g.geoms) if isinstance(g,MultiPolygon) else [g]
def clip(g,poly): return g.intersection(Polygon(poly))
R={}
for r in ('50m','10m'):
    d=D[r]; sw=d['Sweden']; no=d['Norway']; de=d['Germany']; dk=d['Denmark']; uk=d['United Kingdom']
    R[r]={
     'SCANIA':clip(sw,[(10,55),(10,57.4),(12.6,57.5),(13.0,57.2),(13.4,56.9),(13.6,56.5),(14.5,56.45),(16.0,56.45),(16.7,56.4),(16.7,55.0)]),
     'BOHUSLAN':clip(sw,[(10,57.6),(12.4,57.6),(12.1,58.2),(12.3,58.8),(11.8,59.3),(10,59.3)]),
     'TRONDELAG':clip(no,[(8,62.4),(14.5,62.3),(14.5,65.4),(8,65.6)]),
     'ENGLAND':clip(uk,[(-6,49.5),(2,49.5),(2,56.0),(-2.0,56.0),(-3.1,55.0),(-3.1,54.0),(-3.1,53.35),(-2.9,52.9),(-3.2,52.3),(-3.0,51.8),(-2.65,51.55),(-3.1,51.4),(-6,51.4)]),
     'SH':clip(de,[(7.5,53.4),(10.0,53.35),(10.7,53.3),(11.3,53.4),(11.3,54.95),(7.5,55.0)]),
     'NSLES':unary_union([clip(dk,[(8,54.7),(10.25,54.7),(10.25,55.45),(8,55.45)]).intersection(box(8,54.7,9.95,55.45)),
                          clip(dk,[(9.8,54.85),(10.3,54.85),(10.3,55.15),(9.8,55.15)])]),
    }
def ring_list(g): return [np.array(p.exterior.coords,np.float64) for p in polys(g) if not p.is_empty]
LA=math.radians
def proj(lon,lat,v):
    lon0,lat0,wkm=v; s=W*6371/wkm
    l=np.radians(np.asarray(lon,np.float64)-lon0); p=np.radians(np.asarray(lat,np.float64)); p0=math.radians(lat0)
    k=np.sqrt(2/np.maximum(1e-9,1+math.sin(p0)*np.sin(p)+math.cos(p0)*np.cos(p)*np.cos(l)))
    x=k*np.cos(p)*np.sin(l); y=k*(math.cos(p0)*np.sin(p)-math.sin(p0)*np.cos(p)*np.cos(l))
    return W/2+s*x, H*.47-s*y
def lerpv(a,b,u):
    u=ease(u); return (a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u, math.exp(math.log(a[2])+(math.log(b[2])-math.log(a[2]))*u))
# precompute rings with bboxes
RING={}
def rings_for(res):
    if res in RING: return RING[res]
    out=[]
    for name,g in D[res].items():
        for p in polys(g):
            if p.is_empty: continue
            c=np.array(p.exterior.coords); out.append((name,c,c[:,0].min(),c[:,0].max(),c[:,1].min(),c[:,1].max()))
    RING[res]=out; return out
RREG={}
def reg_rings(res,key):
    k=(res,key)
    if k not in RREG:
        out=[]
        for p in polys(R[res][key]):
            if p.is_empty: continue
            c=np.array(p.exterior.coords); out.append((c,c[:,0].min(),c[:,0].max(),c[:,1].min(),c[:,1].max()))
        RREG[k]=out
    return RREG[k]
def visible(v,b):
    # cheap: project bbox corners
    x,y=proj([b[0],b[1],b[1],b[0]],[b[2],b[2],b[3],b[3]],v)
    return not (x.max()<-50 or x.min()>W+50 or y.max()<-50 or y.min()>H+50)
def drawpoly(img,c,v,col,step,border=None,al=1.0,lw=1):
    x,y=proj(c[::step,0],c[::step,1],v)
    pts=np.stack([x,y],1)
    if not np.isfinite(pts).all() or len(pts)<3: return
    if abs(pts).max()>40000: return
    p=np.round(pts*16).astype(np.int32)
    if al<1:
        o=img.copy(); cv2.fillPoly(o,[p],col,cv2.LINE_AA,4); cv2.addWeighted(o,al,img,1-al,0,img)
    else: cv2.fillPoly(img,[p],col,cv2.LINE_AA,4)
    if border: cv2.polylines(img,[p],True,border,lw,cv2.LINE_AA,4)
SEAC=None
def sea(a,v,ice=False,t=0):
    global SEAC
    g=np.linspace(0,1,H)[:,None,None]
    col=(np.array(rgb(SEA0))*(1-g)+np.array(rgb(SEA1))*g)*255
    a[:,:,:3]=np.repeat(col[:,:,::-1],W,1).astype(np.uint8)
    if ice:
        if SEAC is None:
            r=np.random.default_rng(4); n=cv2.resize(r.random((54,96)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
            n2=cv2.resize(r.random((220,390)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); SEAC=(n*.6+n2*.4)
        base=np.array([205,222,235],np.float32)*(0.72+.35*SEAC[...,None])
        a[:,:,:3]=base[:,:,::-1].astype(np.uint8)
def land(a,v,P,t):
    wkm=v[2]; res='50m' if wkm>2200 else '10m'; step=1 if wkm<700 else (2 if wkm<1500 else 3)
    if res=='50m': step=1
    fills=P.get('fills',{}); lc=hx(P.get('land',LAND)); bc=hx('5c7288') if not P.get('ice') else hx('3b5a74')
    dkcol=hx('c8102e')
    for name,c,x0,x1,y0,y1 in rings_for(res):
        if not visible(v,(x0,x1,y0,y1)): continue
        col=lc; al=1.0
        if name=='Denmark' and not P.get('nodk'): col=dkcol
        if name in fills:
            hc,dl=fills[name][:2]; al=ease((t-dl)/.7); col=hx(hc)
            if al<1:
                drawpoly(a,c,v,lc,step,bc); 
            if al>0: drawpoly(a,c,v,col,step,bc,al)
            continue
        drawpoly(a,c,v,col,step,bc)
    for key,(hc,dl) in {k:vv for k,vv in fills.items() if k in R['50m']}.items():
        al=ease((t-dl)/.7)
        if al<=0: continue
        for c,x0,x1,y0,y1 in reg_rings(res,key):
            if visible(v,(x0,x1,y0,y1)): drawpoly(a,c,v,hx(hc),1,hx('ffffff'),al,2)
def mk_path(pts,v):
    x,y=proj([p[0] for p in pts],[p[1] for p in pts],v); return list(zip(x,y))
def along(P,f):
    n=len(P)-1; f=min(max(f,0),1)*n; i=min(int(f),n-1); q=f-i
    return (P[i][0]+(P[i+1][0]-P[i][0])*q, P[i][1]+(P[i+1][1]-P[i][1])*q), i
def mapscene(a,fr,t,u,d,P):
    v=lerpv(P['v0'],P.get('v1',P['v0']),u)
    sea(a,v,P.get('ice',False),t); land(a,v,P,t); fr.s.mark_dirty()
    c=fr.c
    for pts,col,dl,du in P.get('arrows',[]):
        f=ease((t-dl)/du)
        if f<=0: continue
        # sample the geographic path densely so it follows the projection
        lo=np.interp(np.linspace(0,len(pts)-1,60),range(len(pts)),[p[0] for p in pts]); la=np.interp(np.linspace(0,len(pts)-1,60),range(len(pts)),[p[1] for p in pts])
        x,y=proj(lo,la,v); L=list(zip(x,y)); k=max(2,int(60*f)); L=L[:k]
        fr.line(L,'000000',14,.5); fr.line(L,col,9)
        if k>3:
            (x1,y1),(x2,y2)=L[-3],L[-1]; an=math.atan2(y2-y1,x2-x1)
            fr.poly([(x2+30*math.cos(an),y2+30*math.sin(an)),(x2+26*math.cos(an+2.5),y2+26*math.sin(an+2.5)),(x2+26*math.cos(an-2.5),y2+26*math.sin(an-2.5))],col)
    for pts,col,dl,du,n in P.get('dots',[]):
        f=(t-dl)/du
        if f<0 or f>1.25: continue
        x,y=proj([p[0] for p in pts],[p[1] for p in pts],v); Pp=list(zip(x,y))
        for k in range(n):
            ff=f-k*.02
            if ff<0 or ff>1: continue
            (px,py),_=along(Pp,ease(ff)); fr.circ(px,py,7,col); fr.circ(px,py,11,col,.25)
    for lon,lat,col,dl,lab in P.get('marks',[]):
        al=seg(t,dl,.4)
        if al<=0: continue
        x,y=proj(lon,lat,v); x=float(x); y=float(y); r=10+8*math.sin((t-dl)*5)**2
        fr.circ(x,y,r*2.2,col,.22*al); fr.circ(x,y,9,col,al); fr.circ(x,y,9,'ffffff',al,3)
        if lab: fr.text(lab,x,y-30,40,CREAM,al,bold=True)
    for lab,lon,lat,sz,dl in P.get('labels',[]):
        al=seg(t,dl,.5)
        if al>0:
            x,y=proj(lon,lat,v); fr.text(lab,float(x),float(y)+6*(1-al),sz,CREAM,al,bold=True)
    for t0,lon,lat in P.get('flash',[]):
        q=t-t0
        if 0<=q<.35:
            x,y=proj(lon,lat,v); fr.circ(float(x),float(y),40*q/.35+8,'ffd27a',1-q/.35); fr.circ(float(x),float(y),14,'ffffff',1-q/.35)
    if 'year' in P:
        al=seg(t,P.get('ydl',0),.4); y=P['year']
        fr.text(y,110,205,150,'ffffff',.9*al,anchor='l',bold=True,shadow=True)
    if 'tag' in P:
        al=seg(t,.1,.4); fr.text(P['tag'],960,90,54,OCHRE,al,bold=True)
# ---------- card scenes ----------
def bgcard(a,fr,t,top='0a1424',bot='142b4a',acc='c8102e'):
    a[:,:,:3]=0; fr.grad(top,bot)
    for k in range(6):
        x=(k*377+t*(18+k*5))%2300-200; y=140+k*150; fr.rect(x,y,210,10,acc,.2); fr.rect(x+100,y-95,10,210,acc,.2)
def slam(a,fr,t,u,d,P):
    bgcard(a,fr,t,acc=P.get('acc','c8102e'))
    rows=P['rows']; y=P.get('y',470)-len(rows)*60
    for i,(txt,sz,col) in enumerate(rows):
        dl=i*P.get('gap',.9); s=back(seg(t,dl,.35)); al=min(1,seg(t,dl,.15))
        if al<=0: continue
        c=fr.c; c.save(); c.translate(960,y+i*sz*1.2); c.scale(.6+.4*s,.6+.4*s); c.translate(-960,-(y+i*sz*1.2)); fr.text(txt,960,y+i*sz*1.2,sz,col,al,bold=True,shadow=False); c.restore()
    if 'sub' in P: fr.text(P['sub'],960,P.get('suby',850),46,GREY,seg(t,len(rows)*P.get('gap',.9),.5))
def num(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0b1626','1b2f2a' if P.get('gold') else '142b4a',acc='f0a848')
    x=ease(t/P.get('dur',3.5)); v=P['to']*x
    s=P['fmt'].format(v)
    fr.text(P['top'],960,250,60,CREAM,seg(t,0,.4),bold=True)
    fr.text(s,960,560,P.get('size',210),P.get('col','f0a848'),1,bold=True)
    fr.text(P['bot'],960,720,56,CREAM,seg(t,1.0,.5))
    if P.get('gold'):
        r=random.Random(3)
        for k in range(40):
            x0=r.randint(100,1820); sp=r.uniform(150,420); y0=(t*sp+r.randint(0,1200))%1300-150; w=r.randint(28,46)
            fr.ell(x0,y0,w,w*.28,'f0a848',.95); fr.ell(x0,y0-4,w*.8,w*.2,'ffd27a',.95)
def squares(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    gs=640; gx,gy=960+120,500-gs/2+40   # Greenland square
    fr.rect(gx-gs/2,gy,gs,gs,'3f6b8a',seg(t,0,.8)); fr.text('Greenland',gx,gy-24,58,CREAM,seg(t,0,.8),bold=True)
    ds=gs*math.sqrt(43000/2166000)    # side for Denmark's area
    n=int(ease((t-1.2)/4.8)*50)
    cols=int(gs//ds); 
    for k in range(n):
        r_,c_=divmod(k,7); x=gx-gs/2+c_*ds*1.0+4; y=gy+r_*ds*1.0+4
        fr.rect(x,y,ds*.9,ds*.9,'c8102e',.95)
    fr.text(f'{n} × Denmark',330,430,86,'ff6a7d',1,bold=True,anchor='m')
    fr.rect(240,462,180,8,'c8102e',seg(t,1,.4))
    fr.text('fits inside it',330,545,52,CREAM,seg(t,5,.5))
def timeline(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    ev=P['ev']; y=520; fr.rect(140,y-4,1640,8,'5c7288',.9)
    for i,(yr,lab,col) in enumerate(ev):
        x=200+i*(1520/(len(ev)-1)); al=seg(t,.4+i*P.get('gap',1.0),.4)
        if al<=0: continue
        s=back(seg(t,.4+i*P.get('gap',1.0),.4)); up=(i%2==0)
        fr.circ(x,y,22*s,col,al); fr.circ(x,y,22*s,'ffffff',al,4)
        fr.line([(x,y),(x,y-(120 if up else -120)*s)],col,5,al)
        ty=y-170 if up else y+210
        fr.text(yr,x,ty,70,col,al,bold=True); fr.text(lab,x,ty+(54 if up else 54),38,CREAM,al)
def flagscene(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','142b4a')
    w,h=700,470; x0,y0=610,90
    for x in range(0,w,5):
        dy=math.sin(x/90-t*5)*28*(x/w)**.8; xx=x0+x
        fr.rect(xx,y0+dy,6,h,'ffffff' if 280<=x<400 else 'c8102e'); fr.rect(xx,y0+dy+h*.42,6,h*.16,'ffffff')
        if 280<=x<400: fr.rect(xx,y0+dy+h*.42,6,h*.16,'ffffff')
    fr.rect(x0-16,y0-30,16,540,'d7c9a8')
    fr.text(P['t1'],960,y0+h+120,84,CREAM,seg(t,.3,.5),bold=True); 
    if 't2' in P: fr.text(P['t2'],960,y0+h+190,48,OCHRE,seg(t,1.2,.5))
V={'map':mapscene,'slam':slam,'num':num,'squares':squares,'timeline':timeline,'flag':flagscene}

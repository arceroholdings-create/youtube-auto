import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import eng
from eng import *
import math
def bars(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    fr.text(P['top'],960,170,54,CREAM,seg(t,0,.4),bold=True)
    items=P['items']; mx=P.get('max') or max(v for _,v,_ in items); y=300
    for i,(lab,v,col) in enumerate(items):
        k=ease((t-.5-i*.6)/1.2)
        fr.text(lab,300,y+i*150+62,40,CREAM,min(1,k*3))
        w=1050*(v/mx)*k; fr.rect(540,y+i*150,w,90,col,.95)
        if k>0: fr.text(P.get('fmt','{:,.1f}').format(v*k)+' '+P.get('unit',''),540+w+20+130,y+i*150+62,46,col,min(1,k*3),bold=True)
    if 'bot' in P: fr.text(P['bot'],960,900,40,GREY,seg(t,1.5,.5))
def flow(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    fr.text(P['top'],960,160,50,CREAM,seg(t,0,.4),bold=True)
    steps=P['steps']; n=len(steps); x0,x1=250,1670; y=560; gap=P.get('gap',.9)
    for i,(lab,col) in enumerate(steps):
        x=x0+(x1-x0)*i/(n-1)
        al=seg(t,.3+i*gap,.4)
        if i>0:
            xp=x0+(x1-x0)*(i-1)/(n-1)
            al2=seg(t,.1+i*gap,.3)
            if al2>0: fr.line([(xp+145,y),(x-145,y)],'5c7288',6,al2)
            if al2>0.6: fr.poly([(x-145,y),(x-165,y-16),(x-165,y+16)],'5c7288',al2)
        if al<=0: continue
        fr.rect(x-145,y-72,290,144,col,.95*al)
        fr.text(lab,x,y+14,32,'0a1424',al,bold=True)
    if 'bot' in P: fr.text(P['bot'],960,870,38,GREY,seg(t,.3+n*gap,.5))
def trend(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc=P.get('acc','5c7288'))
    fr.text(P['top'],960,150,52,CREAM,seg(t,0,.4),bold=True)
    pts=P['pts']; x0,x1=320,1640; y0,y1=780,320
    vals=[v for _,v,_,_ in pts]; vmin,vmax=min(vals)*.85,max(vals)*1.08
    def X(i): return x0+(x1-x0)*i/max(1,len(pts)-1)
    def Y(v): return y0-(y0-y1)*(v-vmin)/max(1e-9,vmax-vmin)
    fr.line([(x0,y0),(x1,y0)],'5c7288',3,.6)
    k=ease((t-.2)/P.get('dur',2.6)); n=max(2,int(1+k*(len(pts)-1)))
    seg_pts=[(X(i),Y(pts[i][1])) for i in range(n)]
    fr.line(seg_pts,P.get('col','5fd38d'),7,.95)
    for i in range(n):
        lx,ly=X(i),Y(pts[i][1]); lab,val,valtext,dl=pts[i]
        al=seg(t,dl,.4)
        fr.circ(lx,ly,11,P.get('col','5fd38d'),al); fr.circ(lx,ly,11,'ffffff',al,3)
        fr.text(lab,lx,ly-64,30,CREAM,al,bold=True)
        fr.text(valtext,lx,ly-30,36,P.get('col','5fd38d'),al,bold=True)
    if 'bot' in P: fr.text(P['bot'],960,915,36,GREY,seg(t,P.get('botdl',len(pts)*.5+.6),.5))
eng.V.update(bars=bars,flow=flow,trend=trend)

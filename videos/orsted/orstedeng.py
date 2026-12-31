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
    if 'bot' in P: fr.text(P['bot'],960,870,36,GREY,seg(t,1.5,.5))
def stockline(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    fr.text(P.get('top','SHARE PRICE'),960,160,50,CREAM,seg(t,0,.4),bold=True)
    x0,x1,yb,yt=220,1760,840,320
    pts=P['pts']; n=len(pts); dur=P.get('dur',6.0)
    prog=ease(t/max(.1,dur)); k=prog*(n-1)
    line_pts=[]
    for i in range(n):
        if i>k+0.001: break
        fx,fy,lab,col=pts[i]
        x=x0+(x1-x0)*fx; y=yb-(yb-yt)*fy
        line_pts.append((x,y))
    if len(line_pts)>1: fr.line(line_pts,'ffd23f',7)
    for i,(fx,fy,lab,col) in enumerate(pts):
        if i>k: continue
        x=x0+(x1-x0)*fx; y=yb-(yb-yt)*fy
        al=seg(t,(i/(n-1))*dur*0.88,.3)
        fr.circ(x,y,13,col,al); fr.circ(x,y,13,'ffffff',al,3)
        if lab:
            ly=y-40 if fy<0.78 else y+58
            for j,l in enumerate(lab.split('\n')):
                fr.text(l,x,ly+j*34,28,CREAM,al,bold=True)
    fr.rect(x0-10,yt-20,6,yb-yt+40,'5c7288',.8); fr.rect(x0-10,yb+14,x1-x0+20,6,'5c7288',.8)
    if 'bot' in P: fr.text(P['bot'],960,920,32,GREY,seg(t,dur*0.95,.5))
eng.V.update(bars=bars,stockline=stockline)

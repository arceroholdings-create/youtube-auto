import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import math, random
import eng
from eng import *
def layers(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='2a4f86')
    fr.text(P['top'],960,150,54,CREAM,seg(t,0,.4),bold=True)
    x0,x1=160,1760
    bands=P['bands']
    ytop=240
    k=ease((t-.3)/1.0)
    bot=ytop
    for label,h,col in bands:
        hh=h*k
        fr.rect(x0,bot,x1-x0,hh,col,.92)
        if hh>36: fr.text(label,x0+40,bot+hh/2+16,32,CREAM,min(1,k*2),anchor='l')
        bot+=h
    depth=P.get('depth')
    if depth:
        fr.text(depth,960,bot+70,46,P.get('depth_col','ffd23f'),seg(t,1.2,.5),bold=True)
    nb=P.get('bubbles',0)
    if nb:
        bk=ease((t-1.0)/1.4)
        for i in range(nb):
            bx=x0+140+i*((x1-x0-280)/max(1,nb-1)) if nb>1 else (x0+x1)/2
            by=140+bk*(ytop-140+bands[0][1]*.8)
            r=16+5*math.sin(t*3+i)
            fr.circ(bx,by,r,'bfe8ff',min(1,bk*2)*.9)
    if 'bot' in P: fr.text(P['bot'],960,1000,36,GREY,seg(t,1.6,.5))
eng.V.update(layers=layers)
def radar(a,fr,t,u,d,P):
    bgcard(a,fr,t,'02140a','06281a',acc='2ecc71')
    fr.text(P['top'],960,150,54,CREAM,seg(t,0,.4),bold=True)
    cx,cy,R=960,640,360
    k=ease((t-0)/.6)
    for rr in (R*.33,R*.66,R):
        fr.circ(cx,cy,rr*k,'1f6b43',min(1,k*2),lw=3)
    speed=P.get('speed',1.2)
    ang=(t*speed)%(2*math.pi)
    ex,ey=cx+R*k*math.cos(ang-math.pi/2),cy+R*k*math.sin(ang-math.pi/2)
    fr.line([(cx,cy),(ex,ey)],'5fffb0',6,.9*k)
    fr.circ(ex,ey,14,'baffd9',.9*k)
    for af,dfp,dl,lab in P.get('blips',[]):
        al=seg(t,dl,.3)
        if al<=0: continue
        a2=af*2*math.pi-math.pi/2
        bx,by=cx+R*dfp*math.cos(a2),cy+R*dfp*math.sin(a2)
        puls=.6+.4*math.sin((t-dl)*6)
        fr.circ(bx,by,10*puls,P.get('col','ff6a7d'),al)
        if lab: fr.text(lab,bx,by-26,34,CREAM,al,bold=True)
    if 'bot' in P: fr.text(P['bot'],960,1030,38,GREY,seg(t,P.get('botdl',1.2),.5))
eng.V.update(radar=radar)

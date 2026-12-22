import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import eng
from eng import *
def bars(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    fr.text(P['top'],960,170,58,CREAM,seg(t,0,.4),bold=True)
    items=P['items']; mx=P.get('max') or max(v for _,v,_ in items); y=300
    for i,(lab,v,col) in enumerate(items):
        k=ease((t-.5-i*.6)/1.2)
        fr.text(lab,300,y+i*150+62,40,CREAM,min(1,k*3))
        w=1050*(v/mx)*k; fr.rect(540,y+i*150,w,90,col,.95)
        if k>0: fr.text(P.get('fmt','{:,.1f}').format(v*k)+' '+P.get('unit',''),540+w+20+130,y+i*150+62,46,col,min(1,k*3),bold=True)
    if 'bot' in P: fr.text(P['bot'],960,900,40,GREY,seg(t,1.5,.5))
eng.V.update(bars=bars)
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

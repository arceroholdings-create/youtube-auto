import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import eng
from eng import *
import math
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
def cfd(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    x0,x1,yb,yt=200,1720,820,300; strike=P.get('strike',.5)
    sy=yb-(yb-yt)*strike
    fr.text(P.get('top','HOW A CONTRACT FOR DIFFERENCE WORKS'),960,170,56,CREAM,seg(t,0,.4),bold=True)
    n=int(180*ease(t/max(.1,P.get('dur',8))))
    pts=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/180; p=strike+.28*math.sin(i/180*math.pi*3.2)+.1*math.sin(i/180*math.pi*9)
        pts.append((x,yb-(yb-yt)*p,p))
    for i in range(len(pts)-1):
        x,y,p=pts[i]; col='ff6a7d' if p<strike else '5fd38d'
        fr.rect(x,min(y,sy),(x1-x0)/180+1,abs(y-sy),col,.35)
    fr.line([(x0,sy),(x1,sy)],'ffd23f',6)
    fr.text('STRIKE PRICE',x0+120,sy-24,34,'ffd23f',1,bold=True)
    if len(pts)>1: fr.line([(p[0],p[1]) for p in pts],'4aa3ff',7)
    fr.text('market price',x1-120,yt-30,34,'4aa3ff',seg(t,.3,.4))
    fr.rect(x0-10,yt-20,6,yb-yt+40,'5c7288',.8); fr.rect(x0-10,yb+14,x1-x0+20,6,'5c7288',.8)
    fr.text('time',x1,yb+66,34,GREY,1)
    fr.rect(300,880,40,40,'ff6a7d',.6); fr.text('market below: the state tops up',360,912,34,CREAM,seg(t,2,.5),anchor='l')
    fr.rect(1010,880,40,40,'5fd38d',.6); fr.text('market above: the owner pays back',1070,912,34,CREAM,seg(t,3,.5),anchor='l')
eng.V.update(bars=bars,cfd=cfd)

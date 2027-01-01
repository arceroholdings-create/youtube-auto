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
def price(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    x0,x1,yb,yt=200,1720,820,300; zero=P.get('zero',.5)
    sy=yb-(yb-yt)*zero
    fr.text(P.get('top','WHEN WIND OUTRUNS DEMAND'),960,170,56,CREAM,seg(t,0,.4),bold=True)
    n=int(180*ease(t/max(.1,P.get('dur',8))))
    pts=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/180; p=zero+P.get('amp',.3)*math.sin(i/180*math.pi*P.get('freq',2.4))
        pts.append((x,yb-(yb-yt)*p,p))
    for i in range(len(pts)-1):
        x,y,p=pts[i]; col='ff6a7d' if p<zero else '5fd38d'
        fr.rect(x,min(y,sy),(x1-x0)/180+1,abs(y-sy),col,.35)
    fr.line([(x0,sy),(x1,sy)],'ffd23f',6)
    fr.text('ZERO',x0+80,sy-24,34,'ffd23f',1,bold=True)
    if len(pts)>1: fr.line([(p[0],p[1]) for p in pts],'4aa3ff',7)
    fr.text('spot price',x1-140,yt-30,34,'4aa3ff',seg(t,.3,.4))
    fr.rect(x0-10,yt-20,6,yb-yt+40,'5c7288',.8); fr.rect(x0-10,yb+14,x1-x0+20,6,'5c7288',.8)
    fr.text('time',x1,yb+66,34,GREY,1)
    if P.get('labels',True):
        fr.rect(300,880,40,40,'ff6a7d',.6); fr.text('too much wind and sun: price falls below zero',360,912,34,CREAM,seg(t,2,.5),anchor='l')
        fr.rect(1010,880,40,40,'5fd38d',.6); fr.text('low wind, low sun: price climbs fast',1070,912,34,CREAM,seg(t,3,.5),anchor='l')
def batt(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    dur=P.get('dur',6); x=ease(t/dur); mode=P.get('mode','charge')
    fr.text(P.get('top','HOW A GRID BATTERY MAKES MONEY'),960,170,56,CREAM,seg(t,0,.4),bold=True)
    bx,by,bw,bh=760,360,400,560
    fr.rect(bx+bw*.36,by-34,bw*.28,34,'2a2a2a',1)
    fr.rect(bx,by,bw,bh,'13221f',1)
    lvl0,lvl1=P.get('lvl0',.2),P.get('lvl1',.85); lvl=lvl0+(lvl1-lvl0)*x
    fh=max(0,bh*lvl-16)
    col='5fd38d' if mode=='charge' else 'ffd23f'
    if fh>0: fr.rect(bx+14,by+bh-8-fh,bw-28,fh,col,.92)
    fr.line([(bx,by),(bx+bw,by),(bx+bw,by+bh),(bx,by+bh),(bx,by)],'ffffff',6)
    fr.text(f'{int(lvl*100)}%',bx+bw/2,by+bh/2+26,84,'ffffff',1,bold=True,anchor='m')
    wig=(math.sin(t*3)+1)/2
    if mode=='charge':
        fr.text('PRICE BELOW ZERO',bx-60,by+140,42,'ff6a7d',seg(t,.3,.4),anchor='r')
        fr.text('BATTERY BUYS CHEAP POWER',bx-60,by+190,32,GREY,seg(t,.3,.4),anchor='r')
        ax=bx-340+70*wig
        fr.poly([(ax,by+bh/2-34),(ax+100,by+bh/2),(ax,by+bh/2+34)],'5fd38d')
    else:
        fr.text('PRICE CLIMBS',bx+bw+60,by+140,42,'5fd38d',seg(t,.3,.4),anchor='l')
        fr.text('BATTERY SELLS BACK TO THE GRID',bx+bw+60,by+190,32,GREY,seg(t,.3,.4),anchor='l')
        ax=bx+bw+240+70*wig
        fr.poly([(ax,by+bh/2-34),(ax+100,by+bh/2),(ax,by+bh/2+34)],'ffd23f')
    if 'bot' in P: fr.text(P['bot'],960,960,40,GREY,seg(t,2.0,.5))
eng.V.update(bars=bars,price=price,batt=batt)

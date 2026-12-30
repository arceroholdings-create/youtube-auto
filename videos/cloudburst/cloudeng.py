import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import eng
from eng import *
import math, random
def bars(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc='5c7288')
    fr.text(P['top'],960,170,54,CREAM,seg(t,0,.4),bold=True)
    items=P['items']; mx=P.get('max') or max(v for _,v,_ in items); y=300
    for i,(lab,v,col) in enumerate(items):
        k=ease((t-.5-i*.6)/1.2)
        fr.text(lab,300,y+i*150+62,40,CREAM,min(1,k*3))
        w=1050*(v/mx)*k; fr.rect(540,y+i*150,w,90,col,.95)
        if k>0: fr.text(P.get('fmt','{:,.1f}').format(v*k)+' '+P.get('unit',''),540+w+20+130,y+i*150+62,46,col,min(1,k*3),bold=True)
    if 'bot' in P: fr.text(P['bot'],960,870,38,GREY,seg(t,1.5,.5))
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
        fr.text(lab,x,y+14,30,'0a1424',al,bold=True)
    if 'bot' in P: fr.text(P['bot'],960,870,36,GREY,seg(t,.3+n*gap,.5))
def tunnel(a,fr,t,u,d,P):
    bgcard(a,fr,t,'071826','0f2436',acc='3a6a8a')
    fr.text(P.get('top',''),960,150,48,CREAM,seg(t,0,.4),bold=True)
    street_y=320
    rnd=random.Random(3)
    xs=[200+i*155 for i in range(10)]
    for i,bx in enumerate(xs):
        bw=70+(i*23)%55; bh=50+(i*41)%130
        fr.rect(bx,street_y-bh,bw,bh,'16293a',.9)
        for wy in range(int(bh//34)):
            fr.rect(bx+14,street_y-bh+10+wy*34,bw-28,14,'2a4256',.7)
    fr.rect(140,street_y,1640,10,'5c7288',.95)
    stage=P.get('stage','calm')
    if stage=='storm':
        rr=random.Random(9)
        for i in range(70):
            rx=160+rr.random()*1600
            ph=(t*2.6+i*0.37)%1.0
            ry=10+ph*(street_y-10)
            fr.line([(rx,ry),(rx-10,ry+34)],'7fb8ff',3,.55)
    shaft_x=960; tun_y=640
    fr.rect(shaft_x-14,street_y+10,28,tun_y-street_y-10,'234257',.9)
    tx0,tx1=240,1680
    fr.rect(tx0,tun_y,tx1-tx0,90,'0a1b28',1.0)
    fr.circ(tx0,tun_y+45,45,'0a1b28',1.0)
    fr.circ(tx1,tun_y+45,45,'0a1b28',1.0)
    level=P.get('level',.15)
    if stage=='storm': level=min(.95,.12+u*.8)
    elif stage=='drain': level=max(.08,.9*(1-u))
    wl=84*level
    fr.rect(tx0+8,tun_y+88-wl,tx1-tx0-16,wl,'2f7fc1',.85)
    fr.text(P.get('depth','20+ METERS UNDERGROUND'),960,tun_y+150,32,GREY,seg(t,.3,.4))
    hbx=1740
    fr.rect(hbx,tun_y-50,170,220,'123049',1.0)
    for i in range(4):
        fr.line([(hbx,tun_y+5+i*22),(hbx+170,tun_y+5+i*22)],'1f4a6e',4,.5)
    fr.text('HARBOUR',hbx+85,tun_y+192,24,GREY,1)
    if stage=='drain':
        al=seg(t,.2,.4)
        fr.poly([(tx1-5,tun_y+30),(tx1+55,tun_y+10),(tx1+55,tun_y+55)],'ffd23f',al)
    if 'bot' in P: fr.text(P['bot'],960,870,34,GREY,seg(t,1.2,.5))
eng.V.update(bars=bars,flow=flow,tunnel=tunnel)

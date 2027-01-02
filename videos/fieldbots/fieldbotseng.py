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
eng.V.update(bars=bars)

import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import math, random
import eng
from eng import *
def stock(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc=P.get('acc','2a4f86'))
    fr.text(P['top'],960,150,52,CREAM,seg(t,0,.4),bold=True)
    pts=P['pts']; x0,x1=260,1680; y0,y1=780,300
    vals=[v for _,v,_,_ in pts]; vmin,vmax=min(vals),max(vals)
    def X(i): return x0+(x1-x0)*i/max(1,len(pts)-1)
    def Y(v): return y0-(y0-y1)*(v-vmin)/max(1e-9,vmax-vmin)
    fr.line([(x0,y0),(x1,y0)],'5c7288',3,.6)
    k=ease((t-.2)/P.get('dur',2.6)); n=max(2,int(1+k*(len(pts)-1)))
    seg_pts=[(X(i),Y(pts[i][1])) for i in range(n)]
    fr.line(seg_pts,P.get('col','5fd38d'),7,.95)
    for i in range(n):
        lx,ly=X(i),Y(pts[i][1]); lab,val,valtext,dl=pts[i]
        al=seg(t,dl,.4)
        fr.circ(lx,ly,11,P.get('col','5fd38d'),al)
        fr.circ(lx,ly,11,'ffffff',al,3)
        above=i%2==0
        fr.text(lab,lx,ly-34 if above else ly+52,28,CREAM,al,bold=True)
        fr.text(valtext,lx,ly-64 if above else ly+82,34,P.get('col','5fd38d'),al,bold=True)
    if 'bot' in P: fr.text(P['bot'],960,915,36,GREY,seg(t,P.get('botdl',len(pts)*.5+.6),.5))
eng.V.update(stock=stock)
def bars(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1424','10213a',acc=P.get('acc','5c7288'))
    fr.text(P['top'],960,150,52,CREAM,seg(t,0,.4),bold=True)
    items=P['items']; maxv=P.get('maxv',max(v for _,v,_,_,_ in items))
    x0=420; bw=1140; y=300; gap=P.get('gap',150)
    for i,(lab,val,valtext,col,dl) in enumerate(items):
        yy=y+i*gap; k=ease((t-dl)/.8); w=bw*val/maxv*k; al=seg(t,dl,.3)
        fr.rect(x0,yy,max(w,2),72,col,.92*al if al<1 else .92)
        fr.text(lab,x0-28,yy+50,36,CREAM,al,anchor='r',bold=True)
        fr.text(valtext,x0+w+26,yy+50,38,col,seg(t,dl+.5,.3),bold=True,anchor='l')
    if 'bot' in P: fr.text(P['bot'],960,y+len(items)*gap+60,34,GREY,seg(t,P.get('botdl',len(items)*.3+1.2),.5))
eng.V.update(bars=bars)

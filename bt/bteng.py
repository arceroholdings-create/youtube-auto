import sys; sys.path.insert(0,'/root/emp')
import eng
from eng import *
import math, random
def pth(c,pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
def rune_h(fr,x,y,s,col,lw,al=1):
    fr.line([(x,y-s),(x,y+s)],col,lw,al); fr.line([(x-.7*s,y-.45*s),(x+.7*s,y+.45*s)],col,lw,al); fr.line([(x-.7*s,y+.45*s),(x+.7*s,y-.45*s)],col,lw,al)
def rune_b(fr,x,y,s,col,lw,al=1):
    fr.line([(x,y-s),(x,y+s)],col,lw,al); fr.line([(x,y-s),(x+.7*s,y-.45*s),(x,y),(x+.7*s,y+.45*s),(x,y+s)],col,lw,al)
def logo(fr,x,y,s,col='ffffff',lw=14,al=1):
    fr.line([(x-.7*s,y-.45*s),(x+.7*s,y+.45*s),(x,y+s),(x,y-s),(x+.7*s,y-.45*s),(x-.7*s,y+.45*s)],col,lw,al)
def fort(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0b1a12','16301f',acc='3f8f5a'); c=fr.c
    cx,cy,R=P.get('cx',620),P.get('cy',540),P.get('R',380)
    k=ease(t/2.2)
    fr.circ(cx,cy,R-14,'1d3a26',.9*k)
    c.new_path(); c.arc(cx,cy,R,-math.pi/2,-math.pi/2+2*math.pi*max(k,.001)); fr.col('9a7a45',1); c.set_line_width(30); c.stroke()
    ra=seg(t,2.0,.6)
    if ra>0:
        fr.line([(cx-R,cy),(cx+R,cy)],'b99a63',18,ra*.9); fr.line([(cx,cy-R),(cx,cy+R)],'b99a63',18,ra*.9)
        for gx,gy in [(cx-R,cy),(cx+R,cy),(cx,cy-R),(cx,cy+R)]: fr.circ(gx,gy,20,'ffd23f',ra)
    L,Wd=R*.30,R*.08; s=L/2; n=0
    for qx,qy in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        ox,oy=cx+qx*R*.45,cy+qy*R*.45
        for hx,hy,hor in [(0,-s,1),(0,s,1),(-s,0,0),(s,0,0)]:
            sc=back(seg(t,3.0+n*.16,.4)); n+=1
            if sc<=0: continue
            w,h=(L,Wd) if hor else (Wd,L); w*=sc; h*=sc
            fr.rect(ox+hx-w/2,oy+hy-h/2,w,h,'7a5530'); fr.rect(ox+hx-w/2,oy+hy-h/2,w,max(3,h*.15) if hor else w*.15,'c79a5b') if sc>.5 else None
    fr.text(P['title'],1390,300,76,CREAM,seg(t,.4,.5),bold=True)
    for i,(txt,col) in enumerate(P.get('lines',[])):
        fr.text(txt,1390,400+i*80,44,col,seg(t,P.get('ldl',2.5)+i*P.get('lgap',1.0),.5))
def rune(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1020','101c3a',acc='2b7bff')
    s=P.get('s',230); sl=ease((t-3.0)/1.6); x1=640+(960-640)*sl; x2=1280+(960-1280)*sl
    a1=seg(t,.3,.6); a2=seg(t,1.4,.6)
    if t>=4.8:
        bk=seg(t,4.8,.5); fr.col('2b7bff',bk); c=fr.c; r=170; xx,yy=960-r,500-r; c.new_path()
        c.arc(xx+r*2-60,yy+60,60,-math.pi/2,0); c.arc(xx+r*2-60,yy+r*2-60,60,0,math.pi/2); c.arc(xx+60,yy+r*2-60,60,math.pi/2,math.pi); c.arc(xx+60,yy+60,60,math.pi,1.5*math.pi); c.close_path(); c.fill()
    if t<3.0 or t<4.8:
        col='ffffff'
    else: col='ffffff'
    if t<4.8 or True:
        if a1>0: rune_h(fr,x1,500,s*(.5 if t>=4.8 else 1),col,16 if t<4.8 else 9,a1)
        if a2>0: rune_b(fr,x2,500,s*(.5 if t>=4.8 else 1),col,16 if t<4.8 else 9,a2)
    if t<3.0:
        fr.text('H',640,840,110,'ffd23f',a1,bold=True); fr.text('B',1280,840,110,'ffd23f',a2,bold=True)
        fr.text('HAGALL',640,920,44,GREY,a1); fr.text('BJARKAN',1280,920,44,GREY,a2)
    fr.text(P.get('t1','HARALD BLÅTAND'),960,150,70,CREAM,seg(t,5.4,.5),bold=True); fr.text(P.get('t2','H + B = BLUETOOTH'),960,930,64,'ffd23f',seg(t,5.8,.5),bold=True)
def stone(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0c0d10','1a1b20',acc='6b6258'); c=fr.c
    pts=[(690,70),(1180,50),(1250,170),(1290,470),(1240,800),(1285,1010),(660,1020),(690,780),(620,500),(660,250)]
    fr.col('5b5348'); pth(c,pts); c.close_path(); c.fill(); fr.col('776d5e',.55); pth(c,[(p[0]+10,p[1]+8) for p in pts]); c.close_path(); c.set_line_width(5); c.stroke()
    r=random.Random(5)
    for _ in range(420): x=r.randint(640,1260); y=r.randint(90,1000); fr.rect(x,y,r.randint(2,6),r.randint(2,4),'3f3a32' if r.random()<.6 else '8a7f6c',.45)
    fr.text(P['hdr'],960,50,40,GREY,seg(t,0,.5)) if False else None
    fr.text(P['hdr'],300,540,44,'c9b98f',seg(t,0,.6),bold=True,anchor='m') if False else None
    sz=P.get('size',40); ls=P['lines']; y0=540-len(ls)*sz*.6
    for i,l in enumerate(ls):
        dl=.6+i*P.get('gap',1.3); p=seg(t,dl,P.get('gap',1.3)*.9); n=int(len(l)*p)
        if n<=0: continue
        fr.text(l[:n],960+3,y0+i*sz*1.3+3,sz,'8f8470',1,bold=True,shadow=False); fr.text(l[:n],960,y0+i*sz*1.3,sz,'1c1914',1,bold=True,shadow=False)
    fr.text(P['hdr'],960,1060,40,'c9b98f',seg(t,0,.6),bold=True) if False else None
    fr.text(P['hdr'],330,300,52,'ffd23f',seg(t,0,.6),bold=True,anchor='m'); fr.text(P.get('sub',''),330,370,40,CREAM,seg(t,.5,.6),anchor='m')
def net(a,fr,t,u,d,P):
    bgcard(a,fr,t,'0a1020','101c3a',acc='2b7bff'); cx,cy=960,520
    N=[('PHONE',0),('HEADPHONES',1),('CAR',2),('WATCH',3),('SPEAKER',4),('LAPTOP',5)]
    for name,i in N:
        ang=-math.pi/2+i*2*math.pi/6; x=cx+520*math.cos(ang)*1.05; y=cy+300*math.sin(ang)*1.05; dl=.5+i*.55; al=seg(t,dl,.4); s=back(seg(t,dl,.4))
        if al<=0: continue
        fr.line([(cx,cy),(x,y)],'2b7bff',5,al*.7)
        q=((t-dl)*.8)%1; fr.circ(cx+(x-cx)*q,cy+(y-cy)*q,9,'ffffff',al)
        fr.circ(x,y,70*s,'16294d',al); fr.circ(x,y,70*s,'2b7bff',al,5)
        if i==0: fr.rect(x-22*s,y-38*s,44*s,76*s,'ffffff',al)
        if i==1: fr.circ(x,y,36*s,'ffffff',al,8); fr.ell(x-36*s,y+10*s,12*s,22*s,'ffffff',al); fr.ell(x+36*s,y+10*s,12*s,22*s,'ffffff',al)
        if i==2: fr.rect(x-45*s,y-8*s,90*s,28*s,'ffffff',al); fr.rect(x-28*s,y-30*s,56*s,24*s,'ffffff',al); fr.circ(x-26*s,y+22*s,11*s,'2b7bff',al); fr.circ(x+26*s,y+22*s,11*s,'2b7bff',al)
        if i==3: fr.rect(x-18*s,y-52*s,36*s,104*s,'8fa6c9',al); fr.rect(x-30*s,y-30*s,60*s,60*s,'ffffff',al)
        if i==4: fr.rect(x-34*s,y-44*s,68*s,88*s,'ffffff',al); fr.circ(x,y+10*s,20*s,'2b7bff',al); fr.circ(x,y-20*s,8*s,'2b7bff',al)
        if i==5: fr.rect(x-46*s,y-30*s,92*s,52*s,'ffffff',al); fr.rect(x-62*s,y+24*s,124*s,8*s,'8fa6c9',al)
        fr.text(name,x,y+108,36,CREAM,al)
    fr.circ(cx,cy,100,'2b7bff'); logo(fr,cx,cy,58,'ffffff',9)
    fr.text(P.get('top','ONE NAME. ONE CONNECTION.'),960,100,62,CREAM,seg(t,0,.5),bold=True)
eng.V.update(fort=fort,rune=rune,stone=stone,net=net)

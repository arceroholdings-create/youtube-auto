import sys; sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import bteng, eng
from eng import *
import math
def orbit(a,fr,t,u,d,P):
    bgcard(a,fr,t,'060a18','0e1830',acc='ffb347'); c=fr.c
    sx,sy=640,560; R=250; jx,jy=sx+560,sy
    fr.circ(sx,sy,46,'ffcf40'); fr.circ(sx,sy,70,'ffcf40',.18)
    c.new_path(); c.arc(sx,sy,R,0,2*math.pi); fr.col('3a5f9a',.8); c.set_line_width(3); c.stroke()
    a0,a1=P.get('a0',0),P.get('a1',180); ang=math.radians(a0+(a1-a0)*min(1,t/ max(.1,P.get('mt',d)*.9)))
    ex,ey=sx+R*math.cos(ang),sy-R*math.sin(ang)
    fr.circ(jx,jy,44,'d9a066'); fr.circ(jx,jy,44,'f0c38a',.4)
    ia=t*3.2; ix,iy=jx+88*math.cos(ia),jy+88*math.sin(ia)
    ecl=(math.cos(ia)>.55 and abs(math.sin(ia))<.5)
    if not ecl: fr.circ(ix,iy,11,'fff2c4')
    else: fr.circ(ix,iy,11,'403020')
    fr.circ(ex,ey,20,'3b8bff'); fr.circ(ex,ey,20,'9fd0ff',.5,3)
    if P.get('ray',True):
        q=(t*.6)%1; fr.line([(jx,jy),(ex,ey)],'ffe28a',2,.25)
        fr.circ(jx+(ex-jx)*q,jy+(ey-jy)*q,8,'ffe28a',.9)
    fr.text('SUN',sx,sy+95,34,CREAM); fr.text('EARTH',ex,ey-40 if ey<=sy else ey+52,34,'9fd0ff'); fr.text('JUPITER',jx,jy+150,34,'f0c38a')
    if ecl: fr.text('ECLIPSE',jx+60,jy-130,40,'ff6a7d',1,bold=True)
    for i,(txt,col) in enumerate(P.get('lines',[])):
        fr.text(txt,960,110+i*72,56 if i==0 else 44,col,seg(t,.3+i*.9,.5),bold=(i==0))
    if 'delay' in P:
        k=ease(t/ max(.1,d*.8)); fr.text('ECLIPSES ARE LATE BY',960,800,42,GREY,1); fr.text(f"{P['delay']*k:.1f} MIN",960,885,80,'ff6a7d',1,bold=True)
eng.V.update(orbit=orbit)

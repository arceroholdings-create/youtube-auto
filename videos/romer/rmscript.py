import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import rmeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
CF={'PARIS':'France','PARIS OBSERVATORY':'France','FLORENCE':'Italy','THE HAGUE':'Netherlands','GREENWICH':'United Kingdom'}
def M(text,v0,v1=None,**kw):
    if 'fills' not in kw:
        for m in kw.get('marks',[]):
            if m[4] in CF: kw['fills']={CF[m[4]]:('2a4f86',.4)}; break
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def O(text,**kw): return ('orbit',kw,text)
DKV=(10.3,56.0,760); HVEN=(12.70,55.91); CPH=(12.57,55.68); PAR=(2.35,48.86)
S=[
M("Light is the fastest thing there is. But for most of history, people were certain it had no speed at all. You lit a lamp, and the light was simply there, everywhere, instantly. The man who proved them wrong was a Dane.",(9,52,2600),(9,54,2100),fills={'Denmark':('c8102e',.5)} if False else {},marks=[(CPH[0],CPH[1],'ffd23f',1.5,'COPENHAGEN')]),
SL("A Dane proved that light has a speed.",[("A DANE PROVED",110,W_),("LIGHT HAS",110,W_),("A SPEED.",140,Y_)],gap=.9),
M("He did it in the year sixteen seventy-six, in Paris, with no laser, no accurate clock, and no computer. All he had was a telescope, a notebook, and a moon of Jupiter.",(2.35,48.86,900),(5,52,1600),marks=[(2.35,48.86,'ffd23f',1.0,'PARIS')],year='1676'),
SL("He used a moon of Jupiter.",[("HIS TOOL:",90,GREY_),("A MOON",120,W_),("OF JUPITER.",120,Y_)],gap=.9),
('num',dict(top='THE SPEED OF LIGHT TODAY',to=299792,fmt='{:,.0f} km/s',bot='about three hundred thousand kilometres, every second',dur=3.0,col=BL),"Today we know that light covers about three hundred thousand kilometres every single second."),
M("This is the story of Ole Rømer, the Danish astronomer who measured it first. And to understand how he got there, we have to start a hundred years earlier, with a man with a metal nose.",(10,56,1800),(11,56,1200),marks=[(CPH[0],CPH[1],'ffd23f',1.0,'')],year='TODAY'),
# ---- Tycho
M("Our story begins in southern Sweden, which in those days was part of Denmark. In fifteen forty-six, a nobleman's son is born there, named Tyge Brahe. History remembers him as Tycho.",(13.2,56.0,420),(13.2,56.0,280),marks=[(13.2,55.99,'ffd23f',1.0,'KNUTSTORP')],year='1546'),
M("As a student in Rostock, Tycho gets into a duel with another student, over who is the better mathematician. He survives, but loses part of his nose, and wears a metal replacement for the rest of his life.",(12,54.5,1500),(12,54.5,1100),marks=[(12.14,54.09,'ff6a7d',1.5,'ROSTOCK')],year='1566'),
SL("A duel over maths.",[("A DUEL",110,W_),("OVER MATHS.",120,C_)],gap=.9),
M("In fifteen seventy-two, Tycho sees a brand new star blaze up in the constellation of Cassiopeia. Today we know it was a supernova, an exploding star. At the time, most people believed the heavens were perfect and never changed.",(12.2,55.8,500),(12.2,55.8,350),marks=[(12.2,55.8,'ffd23f',1.0,'DENMARK')],year='1572',flash=[(2.0,12.2,55.8),(5.0,12.2,55.8),(8.0,12.2,55.8)]),
M("He isn't working alone. His sister Sophie, who is an astronomer in her own right, helps him observe the new star. It is a family affair, in a family of nobles that usually has other plans for its children.",(12.2,55.8,500),(12.2,55.8,350),marks=[(12.2,55.8,'ffd23f',1.0,'DENMARK')],year='1572'),
M("King Frederick the Second is impressed. In fifteen seventy-six, he gives Tycho an entire island, Hven, in the strait between Denmark and Sweden, plus the money to build an observatory.",(12.7,55.9,110),(12.7,55.9,70),marks=[(HVEN[0],HVEN[1],'ffd23f',1.0,'HVEN')],year='1576'),
('num',dict(top='TYCHO OBSERVED THE SKY ON HVEN',to=21,fmt='{:,.0f} years',bot='from 1576 to 1597, with no telescope',dur=2.8,col='ffd23f'),"For about twenty-one years, Tycho studies the sky from Hven. The telescope has not been invented yet, so he builds giant instruments, and makes the most accurate measurements the world has ever seen."),
M("His observatory is called Uraniborg, after Urania, the muse of astronomy. It's the first large observatory in Christian Europe, and it sits in sight of the king's castle at Kronborg.",(12.65,55.95,150),(12.65,55.95,100),marks=[(HVEN[0],HVEN[1],'ffd23f',.5,'URANIBORG'),(12.62,56.04,'ff6a7d',2.0,'KRONBORG')]),
M("Stories say Tycho kept a tame elk at his castle. According to the legend, it died after drinking too much beer and falling down the stairs. Whether that's true or not, Hven was clearly a lively place.",(12.7,55.9,110),(12.7,55.9,70),marks=[(HVEN[0],HVEN[1],'ffd23f',.5,'HVEN')]),
M("In fifteen ninety-seven, with a new king on the throne and less money on offer, Tycho leaves Hven and Denmark. He ends up in Prague, working for the emperor, where he meets a young mathematician named Kepler.",(14,53,1600),(14,52,1300),marks=[(14.42,50.08,'ffd23f',2.0,'PRAGUE'),(HVEN[0],HVEN[1],'ffd23f',.3,'HVEN')],arrows=[([(12.7,55.9),(13.5,53),(14.42,50.08)],'ffffff',.8,3.5)],year='1597'),
M("After Tycho dies in sixteen oh one, his measurements go to his assistant, Johannes Kepler, who uses them to work out the laws of how planets move. Denmark has become a place that takes the sky seriously.",(14,50.5,1700),(11,53,1500),marks=[(14.42,50.08,'ffd23f',1.5,'PRAGUE')],year='1601'),
SL("Danish astronomy had a golden age.",[("A GOLDEN AGE",100,W_),("OF DANISH",100,W_),("ASTRONOMY.",120,Y_)],gap=1.0),
# ---- Romer
M("Ole Rømer is born in the Danish city of Aarhus in sixteen forty-four. He is a gifted student, and he goes on to study at the University of Copenhagen, where one of his teachers is the mathematician Erasmus Bartholin.",(10.2,56.15,400),(10.5,56.0,700),marks=[(10.21,56.16,'ffd23f',1.0,'AARHUS'),(CPH[0],CPH[1],'ffd23f',3.5,'COPENHAGEN')],year='1644'),
M("Then, in sixteen seventy-one, a French astronomer named Jean Picard sails to Hven. His mission is to find exactly where Tycho's observatory stood, so that Danish and French observations can be compared.",(7,53,1600),(10,55,900),marks=[(2.35,48.86,'ffd23f',.5,'PARIS'),(HVEN[0],HVEN[1],'ffd23f',2.0,'HVEN')],arrows=[([(2.35,48.86),(6,53.5),(10,55.5),(12.7,55.9)],'ffffff',.8,3.5)],year='1671'),
M("Picard is helped by a young Dane who has just finished his studies. He is so impressed that he takes him back to Paris. The young man is Ole Rømer.",(8,53,1400),(4,50.5,1100),marks=[(2.35,48.86,'ffd23f',1.5,'PARIS')],arrows=[([(12.7,55.9),(10,55.5),(6,53.5),(2.35,48.86)],'ffffff',.3,3.5)],year='1672'),
M("In Paris, Rømer joins the new Royal Observatory, under its Italian director Giovanni Cassini. He stays there for nine years, right in the middle of the European scientific world.",(2.35,48.86,300),(2.35,48.86,200),marks=[(2.35,48.86,'ffd23f',.5,'PARIS OBSERVATORY')],year='1672–81'),
SL("A young Dane in the centre of European science.",[("A YOUNG DANE",100,W_),("AT THE CENTRE OF",90,W_),("EUROPEAN SCIENCE.",100,Y_)],gap=1.1),
M("Before Rømer, even Galileo had tried to measure the speed of light. He and an assistant stood on two hilltops at night, uncovering lanterns one after the other, and timed the delay.",(11.2,43.8,600),(11.2,43.8,400),marks=[(11.25,43.77,'ffd23f',1.0,'FLORENCE')],year='1600s'),
M("But light is far too fast for that. Any delay was too small to notice. So most scientists drew the obvious conclusion: that light arrives instantly, and has no speed at all.",(11.2,43.8,500),(11.2,43.8,350),marks=[(11.25,43.77,'ffd23f',.5,'')]),
# ---- longitude
M("In Paris, astronomers are fixated on a big practical problem at sea: longitude. Sailors can work out how far north or south they are, but not how far east or west. And ships get lost, and wrecked.",(-10,45,3500),(-12,44,3000),dots=[([(-3,49),(-9,45),(-14,40)],'ffffff',.5,5,12)],tag='THE LONGITUDE PROBLEM'),
O("The answer, they think, is Jupiter. It has moons, and one of them, Io, circles the planet every one point seven six nine days. Then it slips into Jupiter's shadow and disappears, in an eclipse, like a clock striking the hour.",a0=0,a1=40,mt=12,lines=[("IO: A CLOCK IN THE SKY",W_)]),
O("Here's the trick. If two observers, in two places, note the local time of the same eclipse, the difference between their clocks tells them how far apart they are, east to west.",a0=40,a1=70,mt=12,lines=[("SAME ECLIPSE. DIFFERENT CLOCKS.",W_)]),
('num',dict(top='PARIS AND HVEN DIFFERED BY',to=42,fmt='{:,.0f} minutes',bot='which means 10 degrees of longitude',dur=2.8,col=BL),"That is exactly how Picard and Cassini compared Hven and Paris. Their clocks differed by about forty-two minutes, which turned out to be just over ten degrees of longitude."),
M("So astronomers wanted a perfect table of eclipses for Io, a cosmic timetable that anyone could use. And that is where Rømer spots something strange.",(2.35,48.86,300),(2.35,48.86,200),marks=[(2.35,48.86,'ffd23f',.5,'PARIS')]),
# ---- discovery
M("Cassini and his team publish careful tables, predicting exactly when each eclipse of Io should happen, years ahead. They look like the perfect clock. But the clock keeps slipping.",(2.35,48.86,300),(2.35,48.86,200),marks=[(2.35,48.86,'ffd23f',.5,'PARIS')]),
O("The eclipses don't keep perfect time. When Earth is moving towards Jupiter, the gap between eclipses gets a bit shorter. When Earth is moving away, the gap gets a bit longer.",a0=-70,a1=0,mt=11,lines=[("EARTH MOVES TOWARDS JUPITER",W_),("eclipses come early",GREY_)]),
O("The differences are tiny, only seconds each time. But they add up. After half a year, Earth is on the far side of its orbit, and the eclipses are running more than ten minutes late.",a0=0,a1=180,mt=14,lines=[("EARTH MOVES AWAY",W_),("eclipses come late",GREY_)],delay=11),
O("Think of a lighthouse that flashes once a minute. If you walk away from it, each flash has a little further to travel, so every flash reaches you a fraction later. Rømer's logic is the same, with a moon in place of the lighthouse.",a0=100,a1=140,mt=11,lines=[("LIKE A LIGHTHOUSE",W_)]),
O("Rømer sees what that means. Light is not instant. When Earth is far from Jupiter, the light from Io has a longer way to travel, so the eclipse reaches our eyes later.",a0=100,a1=180,mt=11,lines=[("LIGHT TAKES TIME TO TRAVEL",Y_)]),
('num',dict(top='LIGHT CROSSES EARTH\'S ORBIT IN',to=22,fmt='{:,.0f} minutes',bot="Rømer's estimate",dur=2.8,col='ffd23f'),"From the delays, he works out that light needs about twenty-two minutes to cross the whole width of Earth's orbit around the Sun."),
SL("The eclipse will be ten minutes late.",[("THE ECLIPSE WILL",90,W_),("BE TEN MINUTES",110,Y_),("LATE.",150,C_)],gap=1.0),
M("In September sixteen seventy-six, Rømer stands before the French Académie des Sciences and makes a bold prediction. The next eclipse of Io, on the ninth of November, will happen ten minutes later than the tables say.",(2.35,48.86,400),(2.35,48.86,250),marks=[(2.35,48.86,'ffd23f',.5,'PARIS')],year='SEPT 1676'),
M("On the ninth of November, astronomers all over Paris watch the sky. And the eclipse arrives ten minutes late, exactly as the young Dane said it would.",(2.35,48.86,300),(2.35,48.86,200),marks=[(2.35,48.86,'ffd23f',.5,'PARIS')],flash=[(1.5,2.35,48.86),(3.0,2.35,48.86),(5.5,2.35,48.86)],year='9 NOV 1676'),
SL("Light has a speed.",[("LIGHT",140,W_),("HAS A SPEED.",130,Y_)],gap=.9,sub="first shown in 1676"),
M("Think about what that means. If light takes time to arrive, then when you look at a star, you're not seeing it as it is now. You're seeing the past. Every look at the night sky is a look back in time.",(10,56,1800),(10,56,1200),year='AFTER 1676'),
M("And here's a twist. In his short paper, Rømer never even gives a number for the speed of light. He only shows that it is finite, though incredibly fast.",(5,50,1900),(5,50,1600),year='1676'),
M("It's the Dutch scientist Christiaan Huygens who takes Rømer's figures and works out an actual speed, roughly two hundred and twenty to two hundred and thirty thousand kilometres a second.",(5,52,1400),(5,52,1000),marks=[(4.5,52.08,'ffd23f',1.0,'THE HAGUE')],year='1678'),
('num',dict(top='HOW CLOSE WAS HE?',to=25,fmt='{:,.0f} % too low',bot='with a notebook, a telescope, and a moon',dur=2.8,col='ff6a7d'),"The true speed is almost three hundred thousand. So the estimate is only about a quarter too low, which is astonishing for the sixteen-seventies."),
M("Not everyone believes it. Many astronomers stay sceptical. It takes until the seventeen-twenties, when the English astronomer James Bradley finds a completely different proof, before the finite speed of light is generally accepted.",(0,52,1800),(0,52,1400),marks=[(-0.0,51.48,'ffd23f',1.0,'GREENWICH')],year='1729'),
# ---- home
M("In sixteen eighty-one, Rømer is called home by the king, and becomes royal mathematician and a professor at the University of Copenhagen.",(8,53,1800),(11,55.5,900),marks=[(CPH[0],CPH[1],'ffd23f',2.5,'COPENHAGEN')],arrows=[([(2.35,48.86),(6,53.5),(10,55.5),(12.5,55.7)],'ffffff',.5,3.5)],year='1681'),
M("He sets up an observatory at the top of the Round Tower, Rundetårn, in the middle of Copenhagen, and builds new instruments for measuring the exact moment when stars cross the sky.",(12.575,55.681,60),(12.575,55.681,40),marks=[(12.575,55.681,'ffd23f',.5,'ROUND TOWER')]),
SL("He also lit up Copenhagen.",[("HE ALSO",110,W_),("LIT UP",110,W_),("COPENHAGEN.",130,Y_)],gap=.9),
M("Rømer was a practical man. In the sixteen-eighties, he helps bring street lamps to Copenhagen. Later he is put in charge of the city's streets, its water, its weights and measures, and, from seventeen oh five, its police.",(12.57,55.68,80),(12.57,55.68,50),marks=[(CPH[0],CPH[1],'ffd23f',.5,'COPENHAGEN')],year='1705'),
('num',dict(top='RØMER\'S TEMPERATURE SCALE: WATER BOILS AT',to=60,fmt='{:,.0f} degrees',bot='and freezes at seven and a half',dur=2.8,col='f0a848'),"He even invents his own temperature scale. On it, water freezes at seven and a half degrees, and boils at sixty."),
M("In seventeen oh eight, a young instrument maker from Danzig named Daniel Fahrenheit visits him in Copenhagen. Fahrenheit borrows the idea, and later builds the temperature scale that is still used in the United States today.",(14,53.5,1500),(12.5,55,900),marks=[(18.65,54.35,'ffd23f',.5,'DANZIG'),(CPH[0],CPH[1],'ffd23f',2.5,'COPENHAGEN')],arrows=[([(18.65,54.35),(15,54.5),(12.6,55.65)],'ffffff',1.0,3.5)],year='1708'),
M("He is also remembered in the sky. A crater on the Moon carries the name Rømer, in honour of the man who used a moon of Jupiter to show how fast light travels.",(10,56,1800),(10,56,1200),year='TODAY'),
('timeline',dict(ev=[("1644","BORN IN AARHUS",W_),("1672","MOVES TO PARIS",BL),("1676","LIGHT HAS A SPEED",Y_),("1681","BACK IN COPENHAGEN",G_),("1710","DIES",C_)],gap=1.5),"Rømer dies in seventeen ten. Five dates sum up his life: his birth, the move to Paris, the discovery, the return home, and his death."),
M("And then, in seventeen twenty-eight, a great fire sweeps through Copenhagen. Most of Rømer's observation notes burn. That's one reason why we know him today mostly through one short paper from Paris.",(12.57,55.68,90),(12.57,55.68,60),flash=[(1.0,12.57,55.68),(2.0,12.58,55.69),(3.0,12.56,55.67),(4.0,12.57,55.69),(5.0,12.58,55.68)],marks=[(CPH[0],CPH[1],'ff6a7d',0,'COPENHAGEN')],year='1728'),
M("Later measurements bring the number closer. In eighteen forty-nine, the French physicist Hippolyte Fizeau measures the speed of light on Earth, with a spinning toothed wheel and a mirror several kilometres away, and gets about three hundred and fifteen thousand kilometres a second.",(2.2,48.9,300),(2.2,48.9,200),marks=[(2.35,48.86,'ffd23f',.5,'PARIS')],year='1849'),
# ---- now
('num',dict(top='SUNLIGHT REACHES EARTH IN',to=499,fmt='{:,.0f} seconds',bot='about eight minutes and twenty seconds',dur=3.0,col='ffd23f'),"Today we know that light from the Sun takes just under eight minutes and twenty seconds to reach us. Light from the Moon takes only about a second."),
SL("Even the metre is defined by light.",[("EVEN THE METRE",100,W_),("IS DEFINED",100,W_),("BY LIGHT.",130,BL)],gap=1.0),
M("In fact, since nineteen eighty-three, the metre itself is defined by the speed of light: the distance that light travels in one two hundred and ninety-nine million, seven hundred and ninety-two thousandth of a second.",(10,56,1800),(10,56,1200),year='1983'),
M("And Denmark still honours the man. Aarhus, his home town, has a public observatory named after Ole Rømer, where anyone can look at Jupiter and its moons through a telescope.",(10.21,56.16,300),(10.21,56.16,180),marks=[(10.21,56.16,'ffd23f',.5,'AARHUS')],year='TODAY'),
SL("A few seconds of error hid a giant discovery.",[("A FEW SECONDS",100,W_),("OF ERROR HID",100,W_),("A DISCOVERY.",120,Y_)],gap=1.0,sub="Rømer noticed the small mistakes in the table"),
M("That may be the real lesson of Rømer's story. He didn't set out to find the speed of light. He noticed a tiny error that everyone else ignored, and refused to look away. Sometimes that's all a discovery needs.",(10,56,1800),(10,56,1200),year='TODAY'),
('flag',dict(t1="OLE RØMER",t2="THANKS FOR WATCHING"),"So next time you look up at the stars, remember Ole Rømer, the Danish astronomer who showed that the universe has a speed limit. Thanks for watching."),
('flag',dict(t1="WANT MORE STORIES FROM DENMARK?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you enjoyed this, subscribe, because we have plenty more strange stories from Denmark. Thanks for watching."),
]
import re
def _shift(P,tA):
    Q=dict(P); 
    for k in ('fills',):
        if k in Q: Q[k]={a:(b[0],b[1]-tA) for a,b in Q[k].items()}
    if 'labels' in Q: Q['labels']=[(a,b,c,d,e-tA) for a,b,c,d,e in Q['labels']]
    if 'marks' in Q: Q['marks']=[(a,b,c,d-tA,e) for a,b,c,d,e in Q['marks']]
    if 'arrows' in Q: Q['arrows']=[(a,b,c-tA,d) for a,b,c,d in Q['arrows']]
    if 'dots' in Q: Q['dots']=[(a,b,c-tA,d,e) for a,b,c,d,e in Q['dots']]
    if 'flash' in Q: Q['flash']=[(a-tA,b,c) for a,b,c in Q['flash']]
    Q['ydl']=-5; return Q
def _split(item):
    kind,P,text=item
    w=text.split()
    if len(w)<=25 or kind!='map': return [item]
    # best break: sentence end or comma nearest the middle
    best=None
    for i in range(8,len(w)-6):
        if w[i-1][-1] in '.,;:':
            sc=abs(i-len(w)/2)-(3 if w[i-1][-1]=='.' else 0)
            if best is None or sc<best[0]: best=(sc,i)
    i=best[1] if best else len(w)//2
    a,b=' '.join(w[:i]),' '.join(w[i:]); tA=len(w[:i])/3.3
    v0,v1=P['v0'],P['v1']; m=(v0[0]+(v1[0]-v0[0])*.5,v0[1]+(v1[1]-v0[1])*.5,math.sqrt(v0[2]*v1[2]))
    A=dict(P,v1=m); B=_shift(dict(P,v0=m),tA)
    # second part gets a fresh gentle push so it feels like a new beat
    B['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B,b)]
import math
S=[x for it in S for x in _split(it)]

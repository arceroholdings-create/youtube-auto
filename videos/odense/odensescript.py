import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import odenseeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Germany':('2a4f86',.3),'Sweden':('2a4f86',.3),'Norway':('2a4f86',.3),'United Kingdom':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def FLW(text,top,steps,**kw): return ('flow',dict(top=top,steps=steps,**kw),text)
def LN(text,top,pts,**kw): return ('trend',dict(top=top,pts=pts,**kw),text)
ODENSE=(10.3853,55.3959)
S=[
# ---- hook
SL("Here's a small Danish city that used to build container ships. The shipyard shut down in 2012. Today, that same city is home to some of the world's biggest makers of a very different machine: the robot that works right beside you. So what happened in between?",
   [("A SHIPYARD",110,W_),("CLOSED.",130,Y_),("THEN CAME",90,GR),("THE ROBOTS.",130,BL)],gap=.9),
# ---- Odense & the shipyard
M("This is Odense, Denmark's third largest city, on the island of Funen, about an hour and a half from Copenhagen by train. For most of the twentieth century, it was known as a shipbuilding town.",
  (12.5,55.9,900),(10.6,55.5,260),marks=[(ODENSE[0],ODENSE[1],'ffd23f',1.2,'ODENSE')]),
M("The Lindø shipyard here was founded in 1917 and built ships for Maersk for nearly a century, including some of the largest container ships in the world at the time. Maersk announced it was closing the yard in 2009.",
  (10.6,55.5,260),(10.6,55.5,160),marks=[(ODENSE[0],ODENSE[1],'ffd23f',1.0,'LINDØ SHIPYARD')],year='2009'),
N("The last ship built there, a frigate for the Danish navy, sailed out in January twenty twelve. Nearly five hundred and thirty ships had come out of that yard since 1918. Then the gates closed for good.",
  "LINDØ SHIPYARD'S LAST SHIP",2012,'{:.0f}',"~528 ships built there since 1918",col=GREY_,dur=2.2),
# ---- the pivot
SL("So a shipbuilding city lost its biggest employer. But it didn't lose its engineers. Decades earlier, the shipyard and the local university had already started building robots together, to weld and paint steel hulls.",
   [("BUT FIRST,",90,GREY_),("A ROBOT HABIT",110,W_)],gap=1.0),
SL("In 2005, three researchers at that university, the University of Southern Denmark, started a company with an odd pitch: a robot arm cheap and safe enough to work right next to a person, with no safety cage at all.",
   [("2005:",90,GREY_),("UNIVERSAL ROBOTS",120,BL)],gap=1.0),
N("Three years later, they shipped their first product, the UR5. The industry had a new word for machines like it: a cobot, short for collaborative robot.",
  "FIRST COBOT SHIPS",2008,'{:.0f}',"the UR5 — no cage required",col=BL,dur=2.0),
# ---- how a cobot works
FLW("Here's the trick inside one. Torque sensors in every joint measure how hard the arm is pushing. The instant it meets resistance, a hand, an elbow, it feels that and stops within a fraction of a second. That's what lets it work beside a person, uncaged.",
    "WHAT MAKES IT A COBOT",[("TORQUE SENSORS",BL),("FEELS RESISTANCE",Y_),("STOPS INSTANTLY",C_),("WORKS UNCAGED",GR)],gap=.95),
SL("Compare that to an older industrial robot: fast, powerful, and effectively blind to anything soft nearby. It works inside a steel cage because it has no way to tell a person from a car door.",
   [("THE OLD KIND:",90,GREY_),("FAST. BLIND.",130,C_),("CAGED.",110,C_)],gap=.9),
# ---- growth and acquisition
SL("Universal Robots grew fast through the 2010s, selling into factories that had never used a robot before, because the old kind was always too dangerous or too expensive for a small production line.",
   [("THEN IT",90,GREY_),("GREW. FAST.",130,GR)],gap=1.0),
B("In 2015, an American company called Teradyne, which mostly makes testing equipment for computer chips, bought Universal Robots outright for around two hundred eighty-five million dollars, plus up to sixty-five million more tied to performance.",
  "TERADYNE BUYS UR, 2015",[("upfront",285,BL),("+ earnout",65,Y_)],unit='$M',fmt='${:,.0f}M',max=360,bot="SEC filings value the deal near $315M total"),
SL("Teradyne kept Universal Robots running out of the same Odense offices. And the city kept producing robotics founders: in 2013, a group of UR veterans had already started a second company nearby.",
   [("THEN CAME",90,GREY_),("MiR",150,GR)],gap=1.0),
B("Mobile Industrial Robots, or MiR, built self-driving carts instead of arms, to move parts and pallets around a warehouse floor. Teradyne bought MiR too, in 2018. Reported prices vary a lot by source, anywhere from about one hundred forty-eight to two hundred seventy-two million dollars.",
  "TERADYNE BUYS MiR, 2018",[("lower reports",148,C_),("higher reports",272,Y_)],unit='$M',fmt='${:,.0f}M',max=320,bot="sources disagree on the exact price"),
# ---- the cluster
SL("Either way, Odense now had two robot makers under one American parent, and a whole supporting cluster had grown up around them.",
   [("ONE CITY.",100,W_),("TWO ROBOT MAKERS.",110,GR)],gap=1.0),
N("A 2024 industry report counted five hundred ninety-three robotics, automation and drone companies registered across Denmark, with more than half of the cluster's members based right here on Funen.",
  "DENMARK'S ROBOTICS SECTOR",593,'{:,.0f} companies',"per Odense Robotics' 2024 Insight Report",col=Y_,dur=2.4),
N("That cluster employed something like eighteen thousand five hundred people: about thirteen thousand seven hundred inside Denmark, the rest at subsidiaries abroad. Revenue in twenty twenty-two was put at twenty-seven and a half billion Danish kroner.",
  "CLUSTER EMPLOYMENT, 2022 DATA",18500,'{:,.0f}',"~13,700 in Denmark; DKK 27.5bn revenue that year",col=GR,dur=2.4),
SL("The same report projected the Danish side of that workforce growing by roughly fourteen percent a year going forward, which is the kind of growth rate most industries in Denmark would love to have.",
   [("PROJECTED GROWTH:",80,GREY_),("~14% A YEAR",130,GR)],gap=1.1),
SL("Universal Robots alone passed its own milestone: in 2025 the company said it had sold its hundred-thousandth cobot since that first UR5 shipped.",
   [("100,000",150,BL),("COBOTS SOLD",110,W_)],gap=1.0),
# ---- not just UR and MiR
SL("Odense isn't a one-trick cluster, either. Around 2013 and 2014, a company called Blue Ocean Robotics started there too, and spun out a subsidiary, UVD Robots, to build a very different kind of machine: a cart that disinfects a hospital room with ultraviolet light instead of an arm.",
   [("A THIRD",90,GREY_),("ODENSE COMPANY",110,GR)],gap=1.0),
N("When the pandemic hit, demand exploded. By 2020, Blue Ocean Robotics said its disinfection robots were working in more than fifty countries, scrubbing hospital wards without a single human cleaner in the room.",
  "UVD ROBOTS, 2020",50,'{:.0f}+ countries',"deployed during the pandemic",col=C_,dur=2.0),
# ---- 2025 gets rough
SL("For twenty years, the story was mostly growth. Then twenty twenty-five got rough.",
   [("THEN,",100,GREY_),("2025 GOT ROUGH",130,C_)],gap=1.1),
B("In January, Teradyne's robotics group cut about ten percent of its global staff, six percent of it in Denmark. In November, it cut again, this time around fourteen percent. A trade outlet estimated roughly one hundred fifty jobs in the first round, two hundred in the second.",
  "TERADYNE ROBOTICS LAYOFFS, 2025",[("January",10,C_),("November",14,'ff4d5e')],unit='%',fmt='{:.0f}%',max=17,bot="~150 then ~200 jobs cut, a trade outlet estimated"),
SL("Teradyne said growth just hadn't matched its own expectations, and called the cuts a 'proactive step.' Two outside forces were squeezing the whole industry, not just this one company.",
   [("WHY?",120,Y_),("TWO FORCES",110,W_)],gap=1.0),
B("Force one: China. In 2018, Chinese manufacturers shipped under twenty-nine percent of the world's collaborative robots. By 2025, the analyst group Interact Analysis put that share at nearly fifty-five percent, and forecast it climbing past sixty by 2030.",
  "SHARE OF WORLD COBOT SHIPMENTS",[("China, 2018",28.9,C_),("China, 2025",54.7,'ff4d5e')],unit='%',fmt='{:.1f}%',max=62,bot="Interact Analysis; forecast ~61% by 2030"),
N("Here's the twist, though. The same analysts expect total cobot shipments worldwide to almost double by 2030, past a hundred twenty-eight thousand units a year, pushed by humanoid and 'physical AI' demand. The pie is growing fast. Odense's slice of it is what's actually shrinking.",
  "GLOBAL COBOT SHIPMENTS, 2030",128918,'~{:,.0f}',"forecast units/year, nearly double 2025's total",col=Y_,dur=2.6),
SL("Force two: price. Cheaper challengers like Elite Robots and JAKA undercut Universal Robots hard. Estimates of UR's own global market share now swing wildly, from as little as fifteen percent to as much as forty, depending who's counting.",
   [("PRICE WAR:",90,GREY_),("CHEAPER COBOTS",120,Y_)],gap=1.0),
SL("Teradyne didn't take that quietly. In Germany, it sued Elite Robots, and separately JAKA, accusing both of copying Universal Robots' control software and patented hardware. A German court sided with Teradyne in the Elite Robots case.",
   [("TERADYNE",100,W_),("SUES BACK",140,'ff4d5e')],gap=1.0),
SL("The company insists this isn't about punishing an entire country's industry. It says it's about protecting engineering that was actually invented here, in Odense.",
   [("\"PROTECT THE",90,GREY_),("ENGINEERING\"",130,W_)],gap=1.0),
# ---- the turnaround
SL("And then, almost as fast as it fell, the robotics business turned back around.",
   [("THEN IT",100,GREY_),("TURNED AROUND",130,GR)],gap=1.1),
LN("By the first quarter of twenty twenty-six, Teradyne's robotics segment posted ninety-one million dollars in revenue. The next quarter, it hit a hundred million for the first time ever: up thirty-three percent from a year earlier, a fifth straight quarter of growth.",
   "ROBOTICS SEGMENT REVENUE",[("Q1 2026",91,'$91M',.3),("Q2 2026",100,'$100M',1.6)],col=GR,bot="Q2 2026: first-ever $100M quarter, +33% y/y"),
SL("September twenty twenty-six, Universal Robots launched a new line at a trade show in Chicago: Gen 7, its first new cobot platform in years, aimed at the industry's next buzz-phrase, 'physical AI.'",
   [("SEPT 2026:",90,GREY_),("GEN 7 LAUNCHES",120,BL)],gap=1.0),
SL("The three new arms, UR10g, UR17g and UR18g, are certified to the same international safety standards that let any cobot work uncaged. The bet: ride the AI boom without losing the safety story that built the company.",
   [("UR10g",70,BL),("UR17g",70,Y_),("UR18g",70,GR),("— ALL TÜV-CERTIFIED",60,CREAM)],gap=.75),
FLW("'Physical AI' just means pairing that arm with cameras and an AI model, so instead of being programmed step by step for one task, it can look at a new object and figure out how to pick it up on its own.",
    "WHAT'S 'PHYSICAL AI'?",[("CAMERA + MODEL",BL),("SEES THE OBJECT",Y_),("PLANS THE GRIP",C_),("ARM EXECUTES",GR)],gap=.9),
SL("Teradyne Robotics announced a 2026 partnership with the AI company Sereact, built on exactly that idea, aimed at warehouse and retail picking work: the kind of job that's hard to script but easy for a human to just glance at and do.",
   [("2026:",90,GREY_),("TERADYNE x SEREACT",110,C_)],gap=1.0),
# ---- the Michigan question
N("Then, in December twenty twenty-five, Teradyne announced a third factory, in Wixom, Michigan, outside Detroit, due to open sometime in twenty twenty-six.",
  "NEW U.S. OPERATIONS HUB",2026,'{:.0f}',"Wixom, Michigan — Teradyne's third plant",col=Y_,dur=2.2),
N("Reports put it at around thirty-two million dollars and more than two hundred jobs over time. Universal Robots arms are built there first; Teradyne says MiR's self-driving carts could follow later.",
  "WIXOM HUB INVESTMENT",32,'${:.0f}M',"200+ jobs over time; UR cobots built there first",col=BL,dur=2.0),
SL("So is Odense losing its edge to Detroit? Not exactly, by Teradyne's own account. It now calls Denmark, China and Michigan its three manufacturing sites, each serving a different market, with the engineering still centered in Odense.",
   [("DENMARK,",90,GREY_),("CHINA,",90,GREY_),("MICHIGAN",130,BL)],gap=.9),
SL("That's the company's framing, and it's a reasonable one. It's also exactly what you'd expect a company to say right before quietly shifting weight away from a smaller, pricier Danish workforce. Both things can be true at once.",
   [("A FAIR",100,GREY_),("QUESTION",130,C_)],gap=1.0),
# ---- the ecosystem keeps going
SL("Meanwhile, the Odense ecosystem keeps spinning off new companies of its own, not just the two Teradyne-owned giants. The Mobile Robot Company, founded by former MiR engineers, won a 2026 industry award for a self-driving pallet jack called the J1600.",
   [("STILL SPINNING",100,GREY_),("OFF STARTUPS",130,GR)],gap=1.0),
SL("And Blue Ocean Robotics, the disinfection-robot maker, is still privately held and still Danish, not a subsidiary of any American parent. If Teradyne's two companies ever do pull weight out of Denmark, the cluster has more than one leg to stand on.",
   [("NOT EVERY",90,GREY_),("EGG IS IN",100,GREY_),("ONE BASKET",130,GR)],gap=.8),
SL("Odense keeps putting itself on the map, literally: the city hosted its 2026 Week of Robotics in May, and ROBOTBRAG, its annual showcase, drew a record number of companies for its anniversary edition that same year.",
   [("MAY 2026:",90,GREY_),("RECORD TURNOUT",120,Y_)],gap=1.0),
# ---- recap
('timeline',dict(ev=[("2005","UR FOUNDED",W_),("2012","SHIPYARD SHUTS",GREY_),("2015","TERADYNE BUYS UR",BL),("2018","TERADYNE BUYS MiR",BL),("2025","LAYOFFS HIT",C_),("2026","GEN 7 + U.S. HUB",GR)],gap=1.5),
 "Here's the shape of it. Universal Robots founded in 2005. The old shipyard closes in 2012. Teradyne buys UR in 2015, then MiR in 2018. Layoffs hit in 2025. Then 2026 brings a new product line, and a new factory four thousand miles away."),
# ---- honest look
SL("What could go right: Odense keeps doing what it's done for two decades, invent the next category before anyone else, and let the cluster around it absorb the shock, the same way it once absorbed the shipyard's closure.",
   [("WHAT COULD",100,W_),("GO RIGHT",130,GR)],gap=1.0),
SL("What could go wrong: cheaper competitors keep eating market share, the next big customer gets built in the US instead of Denmark, and a cluster leaning on two companies under one foreign parent turns out less resilient than it looks.",
   [("WHAT COULD",100,W_),("GO WRONG",130,C_)],gap=1.0),
SL("A quick note on the numbers: employment, market-share and acquisition-price figures here come from several surveys and company statements that don't always agree, so I've shown the ranges rather than picking one number to sound tidy.",
   [("A NOTE ON",90,GREY_),("THE NUMBERS",110,W_)],gap=1.1),
SL("What to watch next: whether Teradyne's growth streak holds through another earnings quarter, how the German court rules on the JAKA case, and whether that Michigan hub actually opens on schedule this year.",
   [("WHAT TO",100,W_),("WATCH NEXT",130,Y_)],gap=1.0),
SL("So here's the real question. Is Odense the permanent home of the collaborative robot, or just the place where one got invented, before the rest of the industry moved on? Tell me what you think in the comments.",
   [("ODENSE:",110,W_),("HOME OF THE COBOT,",90,W_),("OR JUST ITS BIRTHPLACE?",100,Y_)],gap=.85),
('flag',dict(t1="ODENSE'S ROBOT GAMBLE",t2="THANKS FOR WATCHING"),
 "That's the story of the small Danish city that invented the robot co-worker, and the squeeze it's now under to keep leading. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),
 "If you want more about Denmark's future, engineering and technology, subscribe, and see you in the next one."),
]
import math
def _shift(P,tA):
    Q=dict(P)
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
    best=None
    for i in range(8,len(w)-6):
        if w[i-1][-1] in '.,;:':
            sc=abs(i-len(w)/2)-(3 if w[i-1][-1]=='.' else 0)
            if best is None or sc<best[0]: best=(sc,i)
    i=best[1] if best else len(w)//2
    a,b=' '.join(w[:i]),' '.join(w[i:]); tA=len(w[:i])/3.3
    v0,v1=P['v0'],P['v1']; m=(v0[0]+(v1[0]-v0[0])*.5,v0[1]+(v1[1]-v0[1])*.5,math.sqrt(v0[2]*v1[2]))
    A=dict(P,v1=m); B2=_shift(dict(P,v0=m),tA)
    B2['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B2,b)]
S=[x for it in S for x in _split(it)]

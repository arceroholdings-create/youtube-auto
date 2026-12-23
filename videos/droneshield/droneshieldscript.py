import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import droneshieldeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Germany':('2a4f86',.3),'Netherlands':('2a4f86',.3),'Norway':('2a4f86',.3),'Sweden':('2a4f86',.3),
    'France':('2a4f86',.3),'Latvia':('2a4f86',.3),'United Kingdom':('2a4f86',.3),'Belgium':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def L(text,top,bands,**kw): return ('layers',dict(top=top,bands=bands,**kw),text)
def RA(text,top,blips,**kw): return ('radar',dict(top=top,blips=blips,**kw),text)
CPH=(12.65,55.62); AAL=(9.92,57.05); OSLO=(11.1,60.2); ALLEROD=(12.33,55.87); MYDEF=(12.43,55.84)
RIGA=(24.1,56.95); HAGUE=(4.3,52.08); PARIS=(2.35,48.85); STKHM=(18.07,59.33); BRU=(4.35,50.85); LHR=(-0.45,51.47)
DKCLOSE=(12.0,56.0,300); DKMED=(10.5,55.8,600); DKWIDE=(10.0,56.0,900); NORDIC=(11.0,58.0,1150)
EUR=(9.0,54.0,1900); EURWIDE=(14.0,56.0,2300)
S=[
# ---- hook
M("It's the evening of September the twenty-second, twenty twenty-five, at Copenhagen Airport. Everything's running normally. Then two or three large, unidentified drones show up over the runways, and nobody can say whose they are.",DKWIDE,DKCLOSE,marks=[(CPH[0],CPH[1],'ffd23f',1.5,'COPENHAGEN AIRPORT')],year='22 SEP 2025'),
SL("Copenhagen Airport, shut down by a drone nobody has ever claimed.",[("AIRPORT SHUT",130,C_),("BY A DRONE.",140,W_)],gap=.9),
M("Police close the airport for almost four hours. Dozens of flights get diverted or cancelled outright. And this isn't some toy quadcopter: officers describe large, capable drones, flown by someone who clearly knew exactly what they were doing.",DKCLOSE,DKMED,marks=[(CPH[0],CPH[1],'ff6a7d',.3,'')]),
N("Four hours. That's roughly how long Copenhagen's runways stayed shut, waiting for drones nobody could identify to simply go away.","CLOSED FOR",4,'{:.0f} HOURS',"the length of the shutdown widely reported at Copenhagen Airport",col=C_,dur=1.8),
M("Two days later, it happens again, at Aalborg Airport up in the north of Jutland. That same night, Oslo's main airport across the water in Norway shuts down too. Three airports. Two countries. One single week.",DKMED,NORDIC,marks=[(CPH[0],CPH[1],'ffd23f',.3,'COPENHAGEN'),(AAL[0],AAL[1],'ffd23f',1.0,'AALBORG'),(OSLO[0],OSLO[1],'5fd38d',1.6,'OSLO')],year='3 AIRPORTS, 1 WEEK'),
M("Nobody has ever publicly claimed responsibility. Danish officials pointed to a wider pattern of strange, unexplained incidents across Europe that autumn, and a lot of suspicion fell on Russia. But to be clear: nobody has proven who was actually flying those drones.",NORDIC,DKWIDE),
M("So why is a drone such a hard thing to stop in the first place? It's small, it's slow, and on radar built to track full-sized aircraft, it barely shows up at all. That mismatch is exactly the gap the rest of tonight's story is about closing.",DKWIDE,DKMED),
M("Denmark also moved fast on the simplest, bluntest tool available: temporarily restricting ordinary civilian drone flights near airports and other sensitive sites, while the bigger technical system got built behind the scenes.",DKMED,DKWIDE),
# ---- the gap
SL("And here's the uncomfortable part. Denmark didn't really have an answer.",[("DENMARK HAD",100,GREY_),("NO REAL ANSWER.",130,W_)],gap=.9),
M("Twenty years earlier, Denmark had quietly retired its Hawk missile batteries, its only real ground-based air defense, and never fully replaced them. When those drones showed up, there was almost nothing on the ground built to stop anything like them.",DKWIDE,DKMED,year='THE 2000s'),
M("So Denmark did what you do when you're caught short: it called its friends. France flew in a military team with its own anti-drone equipment. Sweden sent a unit too. Both arrived just ahead of a big European Union summit due to be held in Copenhagen itself.",EUR,DKWIDE,marks=[(PARIS[0],PARIS[1],'ffd23f',.3,'FRANCE'),(STKHM[0],STKHM[1],'5fd38d',.8,'SWEDEN'),(CPH[0],CPH[1],'ff6a7d',1.3,'COPENHAGEN')],year='OCT 2025'),
M("That summit went ahead anyway, with leaders from across the European Union meeting in Copenhagen as planned, under what was easily one of the tightest security operations the city had seen in years.",DKWIDE,DKMED),
M("Part of why allies took this so seriously is geography. Denmark sits right at the mouth of the Baltic Sea, close to NATO's eastern flank and some of Europe's busiest shipping lanes. A gap in the sky there isn't just a Danish problem.",DKMED,NORDIC),
SL("Borrowed help for one summit was never going to be a real long-term plan.",[("BORROWED HELP",100,GREY_),("WASN'T A PLAN.",130,W_)],gap=.9),
M("So over the following year, Denmark set out to build its own answer. A whole layer of homegrown technology, meant to spot, track, and if necessary shoot down, unwanted drones. Call it Denmark's own drone shield.",DKMED,DKWIDE),
# ---- seeing: radars
RA("Step one is simply seeing the things coming. In December twenty twenty-five, Denmark ordered new radar systems from Weibel Scientific, a Danish company based in Allerød, just north of Copenhagen.","STEP ONE: SEEING THEM",[(.15,.6,.4,''),(.5,.8,.9,''),(.75,.4,1.4,'')],speed=1.1),
M("Those first radars, called the XENTA-M5, are built for Denmark's army air-defense units. Deliveries stretch out though: the first unit isn't due until late twenty twenty-seven, with the rest following the year after that.",DKWIDE,DKMED,marks=[(ALLEROD[0],ALLEROD[1],'5fd38d',.5,'ALLERØD')],year='DEC 2025'),
RA("Then, in September twenty twenty-six, almost exactly a year after the Copenhagen shutdown, Denmark ordered still more Weibel radars, this time explicitly for its counter-drone effort.","MORE RADARS, SEP 2026",[(.2,.5,.3,''),(.4,.75,.7,''),(.6,.3,1.1,''),(.85,.6,1.5,'')],speed=1.4,col=C_,bot="Defence Minister Jeppe Bruus: a step toward an actual drone shield"),
# ---- fusing it: Terma
M("Radars on their own just produce data. Somebody still has to turn hundreds of separate signals, from airports, ports, power plants and military bases, into one picture a human can actually act on.",DKMED,DKWIDE),
M("Denmark's defense budget has also been climbing fast since Russia's full-scale invasion of Ukraine in twenty twenty-two, and homegrown drone and counter-drone firms have been picking up a growing share of that spending.",DKWIDE,DKMED),
L("That job went to Terma, a long-established Danish defense company. In August twenty twenty-six, Denmark's own procurement agency picked Terma to build exactly this: a nationwide counter-drone command system.","MANY SENSORS, ONE PICTURE",[("MILITARY RADARS AND SENSORS",120,'2a4f86'),("AIRPORTS, PORTS, POWER PLANTS",140,'3a5f28'),("ONE SHARED, AI-FUSED PICTURE",160,'caa46a')],depth="AWARDED TO TERMA, AUGUST 2026",depth_col=Y_,bubbles=4,bot="a nationwide command system for Danish counter-drone defense"),
M("Terma's system runs on something called Helion, combined with technology from OSL Technology, a smaller company Terma had already bought the year before. OSL's own track record includes protecting Heathrow Airport in London from drones since twenty nineteen.",DKWIDE,EUR,marks=[(LHR[0],LHR[1],'ffd23f',1.0,'LONDON HEATHROW')]),
M("On paper, that single system is meant to cover airports, ports, energy sites and government buildings all at once, not just military bases the way older, narrower air-defense networks used to.",EUR,DKWIDE),
# ---- doing something: MyDefence
M("Seeing a drone is one thing. Actually doing something about it is another. That's where a smaller Danish firm, MyDefence, comes in.",EUR,DKMED),
M("MyDefence builds handheld and wearable jammers: compact devices that quietly cut the radio link between a drone and whoever's flying it. In June twenty twenty-six, the company launched a new one, called Boxer, rated to work at ranges up to ten kilometres.",DKWIDE,DKMED,marks=[(MYDEF[0],MYDEF[1],'5fd38d',.8,'MYDEFENCE')]),
M("A jammer like Boxer doesn't shoot anything down directly. It floods the radio spectrum a drone depends on, for navigation or for its pilot's control link, until the drone turns back, drops out of the sky, or simply loses its way.",DKMED,DKWIDE),
M("Two months later, in August twenty twenty-six, MyDefence and Terma agreed to combine forces: Terma's radar data feeding straight into MyDefence's jammers and its own command software, called IRIS.",DKWIDE,DKMED),
# ---- mobile interceptors: MODRIN/BLAZE
M("By December twenty twenty-six, Denmark had gone a step further again, fielding its first mobile drone-hunting vehicles. Soldiers nicknamed them MODRIN, and under the armor plating, they're built on ordinary Ford Ranger pickup trucks.",DKWIDE,DKMED),
M("Each truck carries a radar from a Dutch company, Robin Radar, plus a rack of small interceptor drones called BLAZE, built by a Latvian firm named ORIGIN. Spot a hostile drone, launch a BLAZE, and let it close in, under a human operator's supervision.",EURWIDE,DKMED,marks=[(HAGUE[0],HAGUE[1],'ffd23f',.4,'NETHERLANDS'),(RIGA[0],RIGA[1],'5fd38d',1.0,'LATVIA')],year='MODRIN + BLAZE'),
M("ORIGIN markets BLAZE as the first autonomous interceptor drone formally recognized within NATO. That's worth hearing as the company's own marketing claim, not as some independently verified fact.",DKMED,DKWIDE),
M("Notice something here. Some of Denmark's new drone shield isn't actually Danish hardware at all. The radar on those trucks is Dutch. The interceptor is Latvian. What's genuinely Danish is mostly the glue holding the whole system together, and the companies now selling it.",DKWIDE,EURWIDE,marks=[(HAGUE[0],HAGUE[1],'ffd23f',.3,''),(RIGA[0],RIGA[1],'5fd38d',.3,'')]),
# ---- Ukraine link
M("There's also a newer, still-unfinished piece. Since the summer of twenty twenty-five, Terma has been working with a Ukrainian company called Odd Systems, to co-develop a cheap, AI-guided interceptor drone of its own, drawing directly on lessons from the drone war inside Ukraine.",EURWIDE,DKWIDE),
# ---- export
SL("And Denmark isn't just buying all this technology. It's already exporting it.",[("NOT JUST BUYING",90,GREY_),("THIS. SELLING IT.",110,Y_)],gap=.9),
N("MyDefence's own export numbers show how fast that's moved. In twenty twenty-five, the United States Army signed a contract for MyDefence's counter-drone gear worth roughly this much.","U.S. ARMY CONTRACT, 2025",26,'${:.0f} MILLION',"in US dollars, for MyDefence counter-drone systems",col=BL,dur=2.2),
N("By April twenty twenty-six, Australia's defense department had agreed to a further deal, worth roughly this much again, delivered through a local partner called HighCom.","AUSTRALIA CONTRACT, 2026",9.8,'${:.1f} MILLION',"in Australian dollars, a separate currency from the US figure",col=G_,dur=2.0),
M("That's a genuine Danish export success story, born directly out of a scare back home. A security crisis turned into an industrial opportunity, almost by accident.",DKMED,DKWIDE),
# ---- EU drone wall
M("Denmark isn't doing all this entirely alone, either. The European Commission has been pushing a continent-wide 'drone wall': a shared network of sensors and interceptors strung along Europe's eastern and northern edges.",DKWIDE,EUR,marks=[(BRU[0],BRU[1],'ffd23f',.8,'BRUSSELS')],year='EU DRONE WALL'),
M("The stated goal is some first capability by the end of twenty twenty-six, with the whole system meant to be fully running by twenty twenty-seven. Whether that timeline actually holds is genuinely unclear right now.",EUR,EURWIDE),
M("Germany's own defense minister has said the idea deserves support, but that expectations need managing carefully. Some southern European governments have pushed back on paying specifically for drone defense on Europe's eastern flank. The politics, in other words, are still being worked out.",EURWIDE,DKWIDE),
# ---- risks
SL("So, what could still go wrong here?",[("WHAT COULD",90,GREY_),("GO WRONG?",120,C_)],gap=.9),
M("First: nobody has ever publicly confirmed who actually flew those original drones over Copenhagen. If the goal was to unsettle people without leaving fingerprints, it worked. We genuinely still don't know who was behind it.",DKWIDE,DKCLOSE,marks=[(CPH[0],CPH[1],'ff6a7d',.3,'')]),
M("Second: calling this purely a 'Danish' drone shield slightly overstates things. Key pieces, like the interceptor drones and some of the radar, come from Latvia and the Netherlands. Denmark's real strength here looks more like systems integration and sales than making every single part itself.",DKCLOSE,EURWIDE,marks=[(RIGA[0],RIGA[1],'5fd38d',.5,'LATVIA'),(HAGUE[0],HAGUE[1],'ffd23f',.8,'NETHERLANDS')]),
M("Third: these interceptors fly and decide with real AI assistance, even with a human notionally watching over them. As more of this gets automated, who's actually accountable if an autonomous interceptor makes the wrong call starts to feel like a real question, not a hypothetical one.",EURWIDE,DKWIDE),
M("Picture an autonomous interceptor locking onto something its software reads as a hostile drone, that turns out to be a research drone, a hobbyist, even a large bird. Whose mistake is that: the operator's, the software's, or the company that built it?",DKWIDE,DKMED),
M("Fourth: reporting also points to a separate Danish contract, with another company called Systematic, for a related command system. It's not clear from public information how that fits alongside Terma's nationwide network, or whether the two end up competing rather than actually working together.",DKWIDE,DKMED),
M("And fifth, there's the money. Denmark's wider rebuild of its ground-based air defenses, radars, missiles and interceptors together, runs into tens of billions of Danish kroner. Counter-drone systems are only one slice of that bill, and keeping it all funded for years is its own separate test.",DKMED,DKWIDE),
# ---- timeline and close
('timeline',dict(ev=[("SEP 2025","CPH AIRPORT SHUT",W_),("DEC 2025","FIRST RADAR ORDER",C_),("AUG 2026","TERMA NATIONWIDE C2",BL),("DEC 2026","MODRIN TRUCKS FIELDED",G_)],gap=1.5),"Here's the shape of it so far. Copenhagen's airport shut down in September twenty twenty-five. The first radar order followed that December. Terma's nationwide command system got awarded in August twenty twenty-six. And by December twenty twenty-six, the first mobile interceptor trucks were already out on Danish roads."),
M("None of this guarantees the next mystery drone gets caught, or even properly identified. What it does show is how fast a small country can turn a genuine scare into a working industry, almost from a standing start.",DKWIDE,DKMED),
M("What's worth watching next: whether Denmark's various command systems actually end up talking to each other, whether the European Union's drone wall hits its own twenty twenty-seven deadline, and whether anyone ever does pin down who flew those first drones over Copenhagen.",DKMED,EUR,year='WATCH FOR'),
M("Ten years from now, this moment might look like the start of a serious European counter-drone industry, with Danish companies right at the center of it. Or it might look like an expensive overreaction to a handful of drones that were never fully explained. Right now, honestly, it could still go either way.",EUR,DKWIDE),
M("What do you think? Is this a smart, fast response to a genuine new threat, or mostly security theater dressed up as innovation? Let us know in the comments.",DKWIDE,DKMED),
('flag',dict(t1="DENMARK'S OWN DRONE SHIELD",t2="THANKS FOR WATCHING"),"That's where Denmark's drone shield stands today. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you want more about Denmark's future, engineering and technology, subscribe, and see you in the next one."),
]
import re, math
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
    A=dict(P,v1=m); B=_shift(dict(P,v0=m),tA)
    B['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B,b)]
S=[x for it in S for x in _split(it)]

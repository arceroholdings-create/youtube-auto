import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import fehmarneng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Germany':('2a4f86',.3),'Sweden':('2a4f86',.3),'Poland':('2a4f86',.3),'Netherlands':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
RODBY=(11.34,54.65); PUTT=(11.23,54.47); FEHMARN_I=(11.1,54.47); LOLLAND=(11.55,54.78)
HAMBURG=(10.0,53.55); CPH=(12.57,55.68); KIEL=(10.13,54.32); GREATBELT=(11.0,55.33); ORESUND=(12.82,55.58)
WIDE=(11.0,55.0,1250); MED=(11.3,54.75,560); CLOSE=(11.25,54.58,220); DKGE=(11.0,54.4,1000)
S=[
# ---- hook
M("Picture this. You're driving from Denmark to Germany, and you never once get on a ferry. No queue at the dock, no waiting for a sailing. Just a road, going straight through a tunnel under the sea.",WIDE,(11.2,54.6,700),marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,'DENMARK'),(PUTT[0],PUTT[1],'5fd38d',1.5,'GERMANY')],year='SOON?'),
SL("One tunnel, eighteen kilometres long.",[("18 KM.",170,C_),("ONE TUNNEL.",130,W_)],gap=.9),
M("That tunnel is being built right now, under the Baltic Sea. When it's done, it will be the longest combined road and rail tunnel on the planet. It's called the Fehmarnbelt tunnel.",MED,CLOSE,marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,'RØDBYHAVN'),(PUTT[0],PUTT[1],'5fd38d',1.5,'PUTTGARDEN')],year='FEHMARNBELT'),
M("It links the Danish island of Lolland to the German island of Fehmarn, across a strip of water called the Fehmarn Belt.",CLOSE,MED),
M("One quick clarification. It won't be the longest tunnel overall, the Channel Tunnel between England and France is longer. But it will be the longest tunnel built by sinking pre-made sections onto the seabed, rather than boring through rock.",MED,CLOSE),
M("Today we'll look at how it's actually built, where it stands right now, and why it just slipped behind schedule.",CLOSE,MED),
# ---- today's crossing
M("Right now, the only way across is a ferry. It's a nice enough ride, but it takes about forty-five minutes, and that's not counting the time you spend waiting in line and loading your car.",MED,CLOSE,marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,''),(PUTT[0],PUTT[1],'5fd38d',1.0,'')],year='TODAY'),
N("People have been crossing this way since nineteen sixty-three.","FERRY CROSSING, TODAY",45,'{:.0f} minutes',"not counting the queue and the loading",col=C_,dur=1.8),
M("So why dig a tunnel instead of just running more ferries? Because this isn't really about one crossing. It's about connecting Scandinavia to the rest of Europe, and Denmark has done this kind of thing before.",DKGE,WIDE,marks=[(GREATBELT[0],GREATBELT[1],'ffd23f',1.0,'GREAT BELT'),(ORESUND[0],ORESUND[1],'5fd38d',1.5,'ØRESUND')]),
M("In nineteen ninety-eight, Denmark opened the Great Belt crossing, joining its own two main islands. In two thousand, the Øresund link opened, joining Copenhagen to Malmö in Sweden. Both were big, both ran late and over budget, and both are now just part of daily life.",WIDE,DKGE,marks=[(GREATBELT[0],GREATBELT[1],'ffd23f',1.0,'GREAT BELT, 1998'),(ORESUND[0],ORESUND[1],'5fd38d',1.5,'ØRESUND, 2000')]),
SL("A playbook Denmark already knows.",[("BORROW. BUILD.",100,W_),("TOLL IT BACK.",120,Y_)],gap=.9,sub="the same financing model as Great Belt and Øresund"),
# ---- why / time savings
M("The Fehmarnbelt tunnel is the next link in that chain. It sits on a European route planners call the Scandinavian-Mediterranean Corridor, running all the way from Finland down to Malta.",DKGE,MED),
M("Because it fits that bigger EU plan, Brussels is co-funding it too, with roughly one point three billion euros in grants, reportedly the largest transport grant the EU has ever given to a single project.",MED,(11.1,54.6,800)),
M("Supporters also point to freight. Shifting trucks off the road and onto trains between Scandinavia and the rest of Europe fits the EU's climate goals, by cutting the number of long-haul lorries making that trip.",(11.1,54.6,800),DKGE),
M("Once it's open, the numbers for people crossing also change a lot.",DKGE,MED),
B("A car will cross in about ten minutes, at a hundred and ten kilometres an hour. A train will do it in seven, at two hundred. Compare that with forty-five minutes on the ferry today.","CROSSING TIME (MINUTES)",[("Ferry, today",45,C_),("Car, tunnel",10,BL),("Train, tunnel",7,GR)],unit='min',fmt='{:.0f}',max=50,bot="Femern's own fact sheet, June 2026"),
M("Zoom out further, and the bigger promise is the train ride between Hamburg and Copenhagen. Today that's something like four and a half to five hours. Femern's fact sheet says it could drop to about two and a half.",(11.0,54.4,1300),(11.0,54.6,1100),marks=[(HAMBURG[0],HAMBURG[1],'ffd23f',1.0,'HAMBURG'),(CPH[0],CPH[1],'5fd38d',1.5,'COPENHAGEN')],year='HAMBURG ↔ CPH'),
N("But here's the honest caveat: the tunnel alone can't deliver that. Germany and Denmark both still need to upgrade the railway lines leading up to it, and some of that work won't be finished even once the tunnel opens.","RAIL TIME, HAMBURG TO COPENHAGEN",2.5,'{:.1f} hours (future)',"today's trip takes roughly 4.5 to 5 hours",col=BL,dur=2.2),
# ---- how it's built
SL("So how do you even build this?",[("NOT DRILLED.",100,W_),("NOT BORED.",100,W_),("SUNK.",150,Y_)],gap=.9),
M("This isn't a bored tunnel, like the ones under the English Channel. It's an immersed tunnel. Giant concrete sections are cast on land, floated out to sea, and sunk into a trench dug into the seabed.",CLOSE,MED),
M("Denmark built a whole factory for this, right next to Rødbyhavn, just to cast the pieces. It's one of the largest construction sites in Europe, built purely to make one eighteen-kilometre tunnel.",(11.34,54.68,160),(11.3,54.68,260),marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,'RØDBYHAVN FACTORY')]),
M("Several thousand people have worked on this project at different points, between the factory, the offshore crews and the engineering teams on both sides of the border.",(11.34,54.68,160),(11.3,54.68,260)),
N("The finished tunnel is made up of these sections, laid end to end across the strait like dominoes.","TOTAL TUNNEL ELEMENTS",89,'{:.0f}',"79 standard elements plus 10 taller special ones",col=G_,dur=2.0),
M("Each standard element is about two hundred and seventeen metres long, roughly the length of two football pitches placed end to end. Inside, there's room for a four-lane motorway, a two-track railway, and a service corridor, all in the same slab of concrete.",CLOSE,MED),
M("The ten special elements are different. They have an extra basement level, for ventilation and technical equipment, and they stand about as tall as a four-storey building. One of those is going in next.",CLOSE,(11.25,54.56,180)),
M("Here's the process, step by step. Workers dredge a long trench on the seabed. A finished concrete element is towed out by tugboats, floated into position above the trench, then flooded just enough to sink it onto its foundation.",CLOSE,MED),
M("Once it's down, divers and remote vehicles connect it to the element already in place, pump the water out from between them, and seal the joint. Then the whole process repeats, piece by piece, all the way across.",MED,CLOSE),
# ---- status
SL("So where does that leave us, right now?",[("STATUS CHECK:",80,GREY_),("LATE 2026",130,W_)],gap=.9),
M("The treaty to build this was signed back in two thousand eight. Denmark's side of construction got moving around twenty twenty-one, after Covid pushed the start back from the original plan. Germany's side started that November.",MED,WIDE,marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,'')],year='2008 → 2021'),
M("The first finished tunnel element left the factory at Rødbyhavn on the fourth of May, twenty twenty-six. It reached its final position on the seabed three days later, after about fourteen hours of careful lowering.",(11.34,54.66,220),(11.27,54.56,180),marks=[(RODBY[0],RODBY[1],'ffd23f',1.0,'')],year='4-7 MAY 2026'),
M("More followed through the summer. By the end of September, four elements were locked into place on the seabed, connected end to end.",CLOSE,(11.25,54.56,170),year='SEP 2026'),
N("That's the first stretch of tunnel actually sitting on the bottom of the Baltic.","INSTALLED SO FAR, LATE 2026",900,'{:.0f} metres',"out of 18,000 metres of tunnel in total",col=BL,dur=2.2),
M("Eighty-five elements to go, including the next one, which is one of the taller special sections. So this is still very early days for a project built piece by piece.",CLOSE,MED),
# ---- the delay
SL("But there's a snag.",[("THERE'S A SNAG.",130,C_)],gap=.9),
M("The elements aren't lowered by hand. There's a purpose-built vessel for the job, nicknamed IVY, and getting it fully tested and approved by the authorities took far longer than planned, about a year and a half longer.",MED,CLOSE),
N("The original plan was for cars and trains to be using this tunnel by now.","ORIGINAL TARGET OPENING",2029,'{:.0f}',"Danish officials said in January that 2031 is more realistic",col=C_,dur=2.0),
M("IVY has now immersed the first standard elements just fine. But it still hasn't been cleared to handle the ten taller special elements, and one of those is the very next one in line.",CLOSE,MED),
M("Because of that uncertainty, Femern now says the tunnel will likely open in two stages. Road traffic first, once that side is ready and tested, with rail traffic following once the trickier parts are finished.",MED,CLOSE,year='TWO STAGES'),
# ---- money
SL("And then there's the money.",[("THEN THERE'S",90,GREY_),("THE MONEY.",130,W_)],gap=.9),
M("Back when Denmark's parliament approved this project in twenty fifteen, the construction budget was set at around fifty-two point six billion kroner, roughly seven billion euros at the time.",MED,DKGE),
M("That was before interest rates rose and steel and concrete got a lot more expensive. Sund and Bælt's own chief executive has already warned that the delay will push the final bill higher still.",DKGE,WIDE,year='COST WATCH'),
M("Denmark is financing all of it through state-backed loans. There's no upfront bill handed to Danish taxpayers for the construction itself.",WIDE,MED),
M("Instead, it works like Great Belt and Øresund did: the loans get repaid over decades by tolls, paid by the drivers and the train operators who actually use the crossing once it opens.",DKGE,WIDE,marks=[(GREATBELT[0],GREATBELT[1],'ffd23f',1.0,''),(ORESUND[0],ORESUND[1],'5fd38d',1.0,'')]),
M("Germany isn't paying for the tunnel. But it is separately spending more than eight hundred million euros of its own, to connect the tunnel to German roads and railway lines on the Fehmarn side.",CLOSE,(11.1,54.45,300),marks=[(PUTT[0],PUTT[1],'5fd38d',1.0,'GERMAN SIDE')]),
M("The delay adds its own cost. Femern's main contractor has filed a claim of roughly fourteen and a half billion kroner against Femern A S over the hold-ups.",MED,CLOSE,year='DKK 14.5bn CLAIM'),
M("And there's a separate international arbitration case still running, over delays from back in the pandemic years.",CLOSE,(11.2,54.6,170)),
M("One more thing worth untangling, so you don't mix up the numbers. On the German side there's a different, much shorter tunnel, under the Fehmarn Sound, linking Fehmarn island to the German mainland.",(11.0,54.4,260),(10.0,54.4,400),marks=[(10.0,54.45,'ff6a7d',1.0,'FEHMARN SOUND TUNNEL')]),
M("Its own cost estimate has jumped from around seven hundred million euros to more than two billion.",(10.0,54.4,400),(10.0,54.4,340)),
M("That's a separate, smaller project. It's easy to see a big scary number in the news and assume it's about the main Fehmarnbelt tunnel, when it's actually about this shorter German-side crossing instead.",(10.0,54.4,400),(10.3,54.3,300)),
# ---- risks ahead
SL("So, what could still go wrong?",[("WHAT COULD",90,GREY_),("STILL GO WRONG?",120,Y_)],gap=.9),
M("First, IVY still needs to be cleared for those ten special elements, including the one that's up next. Until that happens, nobody can say for certain how the rest of the schedule plays out.",CLOSE,MED),
M("Second, the weather. The Baltic has its own currents and storms, and lowering an element the size of an apartment block onto the seabed isn't something you rush in bad conditions.",MED,CLOSE),
M("Third, even a smooth tunnel doesn't guarantee the fast train times everyone's excited about.",CLOSE,MED),
M("Both Denmark and Germany still have railway upgrades of their own to finish, and some of that work is expected to drag on past the tunnel's opening.",MED,(11.2,54.6,700)),
M("Some Danish officials have pointed at Deutsche Bahn specifically, saying Germany's own approach lines are moving too slowly. So the tunnel may simply not be the slowest part of this story anymore.",(11.2,54.6,700),(10.5,54.0,900),marks=[(HAMBURG[0],HAMBURG[1],'ff6a7d',1.0,'GERMAN RAIL LINKS')]),
SL("The tunnel might open before the railway around it is ready.",[("THE TUNNEL",100,W_),("MIGHT BEAT",100,W_),("THE RAILWAY.",110,C_)],gap=.9),
# ---- timeline + lesson
('timeline',dict(ev=[("2008","TREATY SIGNED",W_),("2021","WORK BEGINS",C_),("2026","FIRST ELEMENTS",BL),("2029","OLD TARGET",Y_),("2031","NEW ESTIMATE",GR)],gap=1.5),"Here's the shape of it. The treaty was signed in two thousand eight. Construction really got moving in twenty twenty-one. The first elements went into the sea in twenty twenty-six. The old target was twenty twenty-nine. The new estimate is twenty thirty-one."),
M("None of this makes the Fehmarnbelt tunnel a failure. Big, state-scale infrastructure almost always runs late and over budget somewhere along the way. Great Belt did. Øresund did. What matters more is what's sitting on the seabed in ten years.",DKGE,WIDE),
SL("Big infrastructure rarely arrives on time.",[("IT RARELY ARRIVES",100,W_),("ON TIME.",110,W_),("IT STILL ARRIVES.",110,Y_)],gap=.9),
M("If it works the way Great Belt and Øresund did, people will stop thinking of this as a construction project within a generation, and start thinking of it as just how you get from Denmark to Germany.",WIDE,MED),
M("So here's what to actually watch for. Whether IVY gets cleared for the ten special elements. The next official schedule update from Femern. And whether that fourteen-and-a-half-billion-kroner contractor claim gets settled, or turns into years of arbitration.",MED,CLOSE,year='WATCH FOR'),
M("What do you think? Is a tunnel like this worth the wait and the cost, or should Denmark have just run faster ferries? Let us know in the comments.",CLOSE,MED),
('flag',dict(t1="THE WORLD'S LONGEST IMMERSED TUNNEL",t2="THANKS FOR WATCHING"),"That's the story of the Fehmarnbelt tunnel, so far. Thanks for watching."),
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

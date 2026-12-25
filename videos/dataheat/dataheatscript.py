import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import dataheateng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def M(text,v0,v1=None,**kw): return ('map',dict(v0=v0,v1=v1 or v0,**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.4,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def BA(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
CPH=(12.57,55.68); ODE=(10.3833,55.4038); BAL=(12.358,55.730); HTA=(12.2667,55.6500); SON=(9.7922,54.9094); VAR=(8.4833,55.6167)
DKCLOSE=(11.3,55.75,260); DKWIDE=(10.8,55.9,600); DKMED=(9.5,55.6,1050)
FYN=(10.4,55.4,230); JUT=(9.0,55.4,460)
S=[
# ---- hook
M("Right now, across several Danish towns, some radiators are running warm this winter because of leftover heat from giant computers, piped in from the data center down the road.",DKWIDE,DKCLOSE,marks=[(CPH[0],CPH[1],Y_,1.2,'COPENHAGEN')],year='DEC 2026'),
SL("Denmark's old-fashioned district heating pipes just found a very modern use.",[("DATA CENTERS",108,Y_),("ARE HEATING HOMES.",100,W_)],gap=.9),
M("Tonight: how a small country with under six million people turned a decades-old pipe network into one of the only places on Earth built to catch this wasted heat, and why that's suddenly gotten complicated.",DKCLOSE,DKWIDE),
# ---- backstory
M("Denmark built that pipe network decades ago, long before anyone said the words data center. It runs hot water under most Danish towns, a legacy of a nineteen-seventies push to cut dependence on imported oil.",DKWIDE,DKMED),
N("By twenty twenty-four, this share of Danish households got their heat this way: piped in from a shared network, instead of a boiler in every basement.","SHARE OF DANISH HOMES ON DISTRICT HEATING",69,'{:.0f}%',"share of Danish households connected to district heating as of 2024, per the Danish Energy Agency",col=BL,dur=2.2),
M("That network is why Denmark, almost uniquely, has somewhere to put all the leftover heat a data center makes. Most countries simply don't have the pipes for it. Denmark already did.",DKMED,DKWIDE),
BA("To put that network in perspective: district heating covers something like fifteen percent of heat demand in a country like Germany. In Denmark, it's closer to seventy percent. That gap alone is a big part of why heat-reuse deals keep happening here and almost nowhere else.","DISTRICT HEATING'S SHARE OF HEAT DEMAND",[("GERMANY",15,'~15%',C_,.4),("DENMARK",70,'~70%',G_,1.2)],bot="district heating's share of heat demand by country, latest public estimates"),
SL("So when big computing firms started showing up, Denmark didn't just host them. It plugged them into the heating grid.",[("DON'T JUST HOST IT.",96,GREY_),("PLUG IT IN.",130,G_)],gap=.9),
# ---- odense
M("Start on the island of Funen, in Odense, Denmark's third-largest city. Meta, the company behind Facebook and Instagram, runs a large data center there, built to help train and run its software systems.",DKWIDE,FYN,marks=[(ODE[0],ODE[1],Y_,1.0,'ODENSE')]),
N("The local utility, Fjernvarme Fyn, built a heat-pump plant right next door, pulling warm water off Meta's servers and boosting it up to district-heating temperature. Its rated output is about this much.","ODENSE HEAT-PUMP PLANT OUTPUT",45,'{:.0f} MW',"capacity of the Tietgenbyen Energy Center, built for utility Fjernvarme Fyn to capture Meta's data-center heat, per Ramboll",col=G_,dur=2.0),
N("By last year, Fjernvarme Fyn said that recovered heat was warming around this many homes, without burning any extra gas or oil to do it.","HOMES WARMED, ODENSE",11,'~{:.0f},000 HOMES',"Fjernvarme Fyn's 2025 estimate of households heated using Meta's recovered data-center heat",col=C_,dur=2.2),
M("Exact numbers here vary a bit depending on who you ask and when they counted. Ramboll's original design papers point to larger, longer-term totals. Fjernvarme Fyn's own public updates describe what the plant was actually delivering as of last year. Either way, the direction is the same: more homes, less gas.",DKMED,DKWIDE),
# ---- ballerup / copenhagen
M("Head east, toward Copenhagen, and there's more of this. In Ballerup, a company called atNorth struck a similar deal with Vestforbrænding, Denmark's biggest waste-management utility, to feed its data center's surplus heat into the capital region's heating grid.",DKWIDE,DKCLOSE,marks=[(BAL[0],BAL[1],Y_,1.0,'BALLERUP')]),
M("That connection was due to go live in early twenty twenty-six, one more pipe turning computing power into actual home heat.",DKCLOSE,DKCLOSE,year='EARLY 2026'),
M("Picture it concretely: a rack of computer chips humming away in Ballerup, hot enough to need constant cooling, and on the other end of a pipe a few kilometers away, that exact heat is quietly keeping some family's apartment warm.",DKCLOSE,DKCLOSE),
M("Vestforbrænding isn't just a heating company, either. It's Denmark's largest waste-to-energy utility, burning household trash to generate heat and power for more than a million people across greater Copenhagen. Plugging a data center into that same pipe network was, in a sense, a natural next step.",DKCLOSE,DKWIDE),
N("Not far away, in Høje-Taastrup, heat from a Microsoft-linked data center is expected to cover the annual heating needs of around this many households once it's running at full scale.","HOMES COVERED, HØJE-TAASTRUP",6,'~{:.0f},000 HOMES',"expected households covered by surplus heat from a Microsoft-linked Danish data center, once fully operational",col=BL,dur=2.0),
# ---- sonderborg
M("Head all the way south, near the German border, to Sønderborg, and the setup looks different. There, a government-backed supercomputer, cooled with help from the Danish engineering firm Danfoss, feeds its heat straight into the town's own district-heating network.",DKCLOSE,JUT,marks=[(SON[0],SON[1],Y_,1.0,'SØNDERBORG')]),
N("Sønderborg's been chasing a carbon-neutral energy system since two thousand seven, under a program called ProjectZero. By twenty twenty-five, that effort, data-center heat now included, had already cut the area's energy-related emissions by around this much.","SØNDERBORG'S EMISSIONS CUT SINCE 2007",79,'{:.0f}%',"reduction in Sønderborg's energy-related CO2 emissions by 2025, under its ProjectZero program",col=GR,dur=2.2),
# ---- varde / olgod
M("The biggest project of all is still being built, out near the small town of Ølgod, in Varde municipality, on Denmark's flat, windy west coast.",DKMED,JUT,marks=[(VAR[0],VAR[1],Y_,1.0,'VARDE / ØLGOD')]),
N("atNorth's second Danish campus there is planned to start around this much in computing capacity, on a site of more than a hundred and seventy hectares, roughly two hundred and fifty football pitches.","PLANNED CAPACITY, ØLGOD CAMPUS",250,'{:.0f} MW',"atNorth's planned initial IT capacity for its second Danish data-center campus, on a roughly 175-hectare site",col=C_,dur=2.0),
M("This time, the plan isn't only district heating. Developers want to pipe the leftover warmth into large commercial greenhouses next door, growing vegetables year-round on heat that would otherwise just vent into the Danish sky.",JUT,DKMED),
# ---- policy unlock
SL("None of this happened by accident, either.",[("IT WASN'T",100,GREY_),("AN ACCIDENT.",130,W_)],gap=.9),
M("Denmark actually saw this coming. Back in twenty twenty-one, a national data-center strategy proposed requiring any new center bigger than two megawatts to at least study whether its waste heat could be reused, rather than just vented into the air.",DKWIDE,DKMED,year='2021'),
M("For years, though, a Danish price cap on so-called surplus heat sold into district-heating networks made deals like these barely worth doing. Utilities couldn't pay enough to cover a data center's cost of capturing and upgrading that heat.",DKMED,DKWIDE),
M("In January twenty twenty-five, a broad majority in Denmark's parliament, the Folketing, voted to scrap that price cap, letting utilities and data centers negotiate a real market price for the heat instead.",DKWIDE,DKCLOSE,year='JAN 2025'),
M("That one change is a big part of why projects in Odense, Ballerup, Høje-Taastrup, and Ølgod all suddenly made financial sense.",DKCLOSE,DKWIDE),
# ---- turn: the grid problem
SL("So the heat side of this story is a genuine win. But there's a catch.",[("THE HEAT SIDE",100,GREY_),("IS A WIN. BUT...",110,C_)],gap=.9),
M("None of this exists in a vacuum. Denmark, like most of Europe, is in the middle of a data-center building boom, with companies racing to put new computing capacity as close as possible to cheap, green power.",DKMED,DKWIDE),
M("All these data centers need a lot more than warm water. They need electricity, more and more of it, and that's where Denmark's building boom ran straight into a wall.",DKWIDE,DKMED),
N("Denmark had just under six hundred megawatts of data centers either running or under construction at the start of twenty twenty-six.","DATA CENTERS BUILT OR BUILDING, EARLY 2026",606,'{:.0f} MW',"installed (about 398MW) plus under-construction (about 208MW) Danish data-center capacity at the start of 2026, per industry estimates",col=BL,dur=2.0),
N("By early twenty twenty-six, Energinet, the operator of Denmark's power grid, said requests to connect new projects, mostly data centers, had piled up to roughly this many gigawatts.","GRID-CONNECTION REQUESTS QUEUED",60,'{:.0f} GW',"scale of grid-connection requests reported by Danish grid operator Energinet by early 2026, versus Denmark's roughly 7 GW peak demand",col=C_,dur=2.2),
M("For comparison, Denmark's entire peak electricity demand is only around seven gigawatts. The queue alone was asking for roughly nine times that.",DKMED,DKWIDE),
M("In March twenty twenty-six, Energinet simply paused processing new large connection requests. The queue, stacking up faster than the grid could ever realistically serve, had gotten that out of hand.",DKWIDE,DKMED,year='MAR 2026'),
M("The pause lifted that June, but only with a new process: projects now have to prove they're genuinely ready to build, not just reserve a spot in line and hope.",DKMED,DKWIDE,year='JUN 2026'),
M("That autumn, Denmark's parliament passed what got nicknamed an emergency plan for the electricity grid. It puts households, critical infrastructure, and industrial electrification first in line for capacity. Large, inflexible loads, data centers very much included, go toward the back.",DKWIDE,DKCLOSE,year='OCT 2026'),
BA("Put the two numbers side by side and the gap is almost comical. Around sixty gigawatts once sat in that connection queue. One industry group's own forecast for installed capacity by twenty thirty is roughly this much, about fifty times smaller.","DANISH DATA-CENTER CAPACITY, GIGAWATTS",[("QUEUED REQUESTS, 2026",60,'60 GW',C_,.4),("REALISTIC BY 2030",1.2,'1.2 GW',G_,1.4)],bot="queue size reported by Energinet versus one industry forecast of 2030 installed capacity"),
M("The industry isn't happy about being pushed to the back of the line, either. Its trade group calls the sixty-gigawatt figure a fantasy in the first place, and argues that deprioritizing real projects just spreads the same shortage around instead of actually solving it.",DKCLOSE,DKMED),
SL("So which is it: a heating upgrade for the AI era, or a fight Denmark can't quite win?",[("A HEATING WIN?",104,G_),("OR A FIGHT IT CAN'T WIN?",78,C_)],gap=.9),
# ---- nuance
M("There's a deeper wrinkle, too. Researchers at the University of Southern Denmark point out that a site the size of the planned Ølgod campus could eventually make far more waste heat than any nearby town actually needs.",DKMED,JUT),
M("One idea on the table: use some of that extra heat for industrial carbon capture instead of radiators, since there's only so much heating demand in a small Danish town, even in a cold winter.",JUT,DKMED),
M("Even Apple is reportedly in talks to connect one of its Danish data centers to a district-heating network, though people briefed on it describe its role as modest, nowhere near the scale of Meta's or atNorth's projects.",DKMED,DKWIDE),
N("Engineering firm Ramboll's original design target for the Odense plant alone was to recover around this many megawatt-hours of heat a year, once it's running at full capacity.","ODENSE PLANT'S ANNUAL RECOVERY TARGET",215,'~{:.0f},000 MWh',"Ramboll's designed annual heat-recovery target for the Tietgenbyen Energy Center in Odense",col=BL,dur=2.0),
M("None of this is quite free, either. The heat coming off a server room is lukewarm, nowhere near hot enough for a radiator. Getting it up to district-heating temperature takes big electric heat pumps, which use plenty of power of their own.",DKWIDE,DKMED),
M("That's a cost Denmark can absorb more easily than most places, thanks to cheap power from its own offshore wind fleet. Elsewhere in the world, the economics are a lot less forgiving.",DKMED,DKWIDE),
# ---- close
SL("Step back, and this is a very Danish kind of story.",[("A VERY DANISH",100,GREY_),("KIND OF STORY.",130,W_)],gap=.9),
M("A nineteen-seventies decision to build district heating, made to deal with an oil crisis, turned out, fifty years later, to be exactly the infrastructure a small country needed to make something useful out of a computing boom's biggest side effect: waste heat.",DKWIDE,DKCLOSE),
M("Denmark's also trying to hit a legally binding target: cutting its overall greenhouse-gas emissions by seventy percent from nineteen-ninety levels by twenty thirty. Every tonne of heat that comes from a data center instead of a gas boiler counts toward that number.",DKCLOSE,DKMED,year='2030 TARGET'),
M("What happens next probably depends on whether Denmark's new grid rules let enough data centers actually get built, whether the greenhouse and carbon-capture plans at Ølgod pan out, and whether other countries copy any of this.",DKMED,DKWIDE,year='WATCH FOR'),
M("Ten years from now, this might look like the moment an old Danish pipe network quietly became one of the smartest pieces of computing infrastructure in Europe. Or it might turn out the heat was always the easy part, and the electricity was the real bottleneck all along.",DKWIDE,DKMED),
M("What do you think: is reusing this waste heat a genuine win for Denmark, or a nice side story next to a much bigger power problem? Let us know in the comments.",DKMED,DKCLOSE),
('timeline',dict(ev=[("JAN 2025","PRICE CAP SCRAPPED",BL),("MAR 2026","GRID PAUSED",C_),("JUN 2026","QUEUE REOPENED",G_),("OCT 2026","DATA CENTERS DEPRIORITIZED",Y_)],gap=1.5),"Here's the shape of it so far. January twenty twenty-five, the surplus-heat price cap gets scrapped. March twenty twenty-six, Energinet pauses the grid queue. It reopens that June under tighter rules. And by October, data centers officially move toward the back of the line for power."),
('flag',dict(t1="DENMARK'S WASTE-HEAT BET",t2="THANKS FOR WATCHING"),"That's where Denmark's data-center heat, and its grid growing pains, stand today. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you want more about Denmark's future, engineering, and technology, subscribe, and see you in the next one."),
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

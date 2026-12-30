import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import cloudeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def FL(text,top,steps,**kw): return ('flow',dict(top=top,steps=steps,**kw),text)
CPH=(12.5683,55.6761); DKV=(10.5,56.0,750)
SJS=(12.552,55.679); KBB=(12.569,55.672); VALBY=(12.504,55.666); FRB=(12.534,55.679)
SVAN=(12.585,55.706); GLAD=(12.497,55.733); GENT=(12.541,55.751); ENGP=(12.543,55.665); TAAS=(12.577,55.700)
S=[
# ---- hook
M("It's the second of July, twenty eleven. A storm rolls over Copenhagen, and in just a few hours it dumps more rain than the city has ever recorded in a single day.",
  DKV,(CPH[0],CPH[1],350),marks=[(CPH[0],CPH[1],'ffd23f',1.2,'COPENHAGEN')],year='2 JUL 2011'),
M("Streets turn into rivers. Basements fill up across the city. The metro floods, and so does one of the country's biggest hospitals. By the time the water finally goes down, the damage runs into billions of kroner.",
  (CPH[0],CPH[1],350),(CPH[0],CPH[1],220)),
N("Insurers eventually pay out somewhere between five and six billion kroner, across roughly ninety thousand separate claims. Researchers later call it the costliest natural disaster in Denmark in decades.","INSURANCE PAYOUTS, ONE STORM",6,'{:,.1f} BN DKK',"~90,000 claims; some estimates put total damage closer to 7 bn",col=C_,dur=2.2),
SL("One storm. Billions in damage.",[("ONE STORM.",130,C_),("BILLIONS IN DAMAGE.",90,W_)],gap=.9),
M("So the city asked itself a hard question. How do you protect a flat, low-lying capital, built mostly on hard pavement, from a storm like that ever happening again?",
  (CPH[0],CPH[1],220),(CPH[0],CPH[1],160)),
M("The answer, over the fifteen years since, has been to dig. Copenhagen is quietly building a second city underneath itself: giant concrete tunnels, built for one job only, holding rainwater until it's safe to let go.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],90)),
SL("Today: the plan to out-build the rain.",[("THE PLAN TO",90,W_),("OUT-BUILD THE RAIN",106,BL)],gap=.9),
# ---- why it floods
M("Here's the underlying problem. Copenhagen sits barely above sea level, it's almost perfectly flat, and a lot of its oldest neighborhoods still drain through combined sewers, built generations ago for a gentler climate.",
  (CPH[0],CPH[1],90),(CPH[0],CPH[1],160)),
M("And the climate isn't cooperating. The city's own planners expect roughly thirty percent more rainfall by the end of this century, arriving less as steady drizzle and more as short, violent bursts.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],90)),
N("Keep that number in mind, because almost everything else in this video is a reaction to it.","PROJECTED RAINFALL INCREASE",30,'+{:,.0f}%',"by the end of the century, city estimate",col=BL,dur=2.0),
# ---- the plan and surface projects
M("In twenty twelve, a year after the flood, Copenhagen adopted a Cloudburst Management Plan. The target: protect the city against a once-in-a-hundred-years storm, rolled out over roughly twenty years.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260),year='2012'),
M("The original plan combined two things. Around three hundred visible, surface-level projects, things like rain gardens and rebuilt parks that double as temporary ponds. And, underground, a handful of very large stormwater tunnels.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
M("Take Enghaveparken, over in Vesterbro. After the flood, the city rebuilt it as a sunken park that can fill up like a bowl during a storm, then drains slowly afterward, instead of sending that water into the street.",
  (ENGP[0],ENGP[1],170),(ENGP[0],ENGP[1],80),marks=[(ENGP[0],ENGP[1],'5fd38d',1.0,'ENGHAVEPARKEN')]),
M("Or Tåsinge Plads, over in Østerbro, opened back in twenty fourteen as Denmark's first climate-adapted neighborhood square. Rain gardens and a small treatment tank now pull rainwater away from thousands of square meters of roofs and road.",
  (TAAS[0],TAAS[1],170),(TAAS[0],TAAS[1],80),marks=[(TAAS[0],TAAS[1],'5fd38d',1.0,'TÅSINGE PLADS')],year='2014'),
M("Projects like those are relatively cheap, they're visible, and they double as public space people actually enjoy. But building roughly three hundred of them, one borough meeting at a time, turned out to be slower, and pricier, than planned.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("So the city scaled the surface list back. From around three hundred projects toward roughly two hundred and forty, and city documents now show only about sixty of those being built fully to the original hundred-year standard.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
B("Even at that reduced scope, city estimates put the surface-project bill at about four point seven billion kroner, measured at today's prices, against an original estimate north of eleven billion for the fuller version.","SURFACE PROJECTS, SCALED BACK (BN DKK)",[("2015 estimate",11,BL),("2026, reduced",4.7,Y_)],unit='bn',fmt='{:,.1f}',max=12,bot="same 100-year target, a shorter list of projects"),
M("Which pushes more and more of the weight onto the other half of the plan. And that's where most of the money, and most of the drama, is happening right now: underground.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],90)),
# ---- how it's paid for
M("One more detail before we go underground: who actually pays for this. Since twenty fourteen, Danish rules let cloudburst defenses be financed through wastewater tariffs, the fee on your water bill, not general taxes.",
  (CPH[0],CPH[1],90),(CPH[0],CPH[1],160),year='2014'),
M("Researchers at the University of Copenhagen have flagged that as a fairness problem: a flat fee on water use doesn't obviously track who benefits, or who can afford it, and some property owners near the tunnel routes face separate costs of their own.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
# ---- how a tunnel works
('tunnel',dict(top='HOW A CLOUDBURST TUNNEL WORKS',stage='calm',depth='20+ METERS UNDERGROUND',bot='most days, it just sits there, empty'),
 "Picture a long concrete pipe, buried twenty meters or more under the streets, running for kilometers under the city. On an ordinary day, it just sits there, completely empty."),
('tunnel',dict(top='DURING A CLOUDBURST',stage='storm',depth='FILLING FAST',bot='street drains and overloaded sewers feed straight in'),
 "During a downpour, street drains and overloaded sewer pipes feed straight down into the tunnel, instead of backing up into basements and roads. For an hour or two, the tunnel becomes an underground river."),
('tunnel',dict(top='AFTER THE STORM PASSES',stage='drain',depth='PUMPED OUT',bot='into the harbour, ready for the next one'),
 "Once the rain stops, pumping stations push the water back out into the harbour, sometimes in as little as ten minutes. Then the tunnel sits empty again, waiting for whatever comes next."),
# ---- Kalvebod Brygge tunnel
M("The first of these big tunnels runs from Sankt Jørgens Sø, a lake just west of downtown, out to the harbor at Kalvebod Brygge, right by the city's waterfront offices and apartments.",
  (12.56,55.685,60),(12.565,55.678,30),marks=[(SJS[0],SJS[1],'ffd23f',1.0,''),(KBB[0],KBB[1],'5fd38d',1.8,'KALVEBOD BRYGGE')]),
N("That one tunnel alone can hold about ten thousand cubic meters of stormwater, roughly four Olympic swimming pools, and a pumping station can empty the whole thing in around ten minutes.","KALVEBOD BRYGGE TUNNEL CAPACITY",10000,'{:,.0f} m³',"pumped out at up to 20 cubic meters a second",col=GR,dur=2.2),
M("It cost around three hundred and twenty million kroner to build. And here's an honest wrinkle: HOFOR, the utility behind it, lists it as ready to use this year, in twenty twenty-six. An earlier report had said twenty twenty-seven instead, and I couldn't confirm which one is right as we're posting this.",
  (12.565,55.678,30),(12.565,55.678,60),year='2026?'),
# ---- more tunnels
M("And Kalvebod Brygge is just the first. In March twenty twenty-six, a tunnel-boring machine started chewing through the ground under Valby, on a two-and-a-half kilometer route built jointly with neighboring Frederiksberg.",
  (VALBY[0],VALBY[1],60),(VALBY[0],VALBY[1],30),marks=[(VALBY[0],VALBY[1],'ffd23f',1.0,'VALBY'),(FRB[0],FRB[1],'5fd38d',1.8,'')],year='MAR 2026'),
M("Further northeast, near Svanemøllen, HOFOR is planning a tunnel roughly ten kilometers long, with excavation due to begin in early twenty twenty-six and the whole route targeted for completion by twenty thirty-three.",
  (SVAN[0],SVAN[1],60),(SVAN[0],SVAN[1],30),marks=[(SVAN[0],SVAN[1],'ffd23f',1.0,'SVANEMØLLEN')],year='2033'),
M("And then there's a project called SST04: another roughly ten-kilometer tunnel, but this one is shared across municipal lines, serving HOFOR plus the utilities for Gladsaxe, Gentofte, and Frederiksberg, all feeding into the same pipe.",
  (12.52,55.71,80),(12.52,55.71,45),marks=[(GLAD[0],GLAD[1],'ffd23f',1.0,'GLADSAXE'),(GENT[0],GENT[1],'5fd38d',1.6,'')]),
N("Tender documents put SST04's estimated cost at around two billion kroner, a bit over two hundred and seventy million euros. The deadline for bids was the third of July, twenty twenty-six.","SST04: ESTIMATED COST",2,'{:,.1f} BN DKK',"≈ €270m; bidding deadline passed, no award confirmed yet",col=BL,dur=2.2),
M("That deadline has already come and gone by the time we're making this video, and there's no public confirmation yet of who actually won the work. That's one open thread worth watching in the coming months.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("To get a feel for the scale here: these tunnels range from about one point six meters across, barely wider than a person with their arms out, up to almost five meters in the widest sections, big enough to drive a small truck through.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],90)),
M("And it's not an accident that these particular neighborhoods got picked first. Valby, Svanemøllen, the harbor side of downtown: these are exactly the low-lying areas where water already pooled worst back in twenty eleven, and in smaller storms since.",
  (CPH[0],CPH[1],90),(CPH[0],CPH[1],160)),
('timeline',dict(ev=[("2011","THE FLOOD",C_),("2012","PLAN BEGINS",W_),("2026","FIRST TUNNELS?",BL),("2033","SVANEMØLLE DUE",Y_),("2035","PROGRAM TARGET",GR)],gap=1.5),
 "Zoom out, and here's the rough shape of it. The flood, in twenty eleven. The plan starting the year after. The first tunnels due around now, in twenty twenty-six. Svanemøllen due by twenty thirty-three. And the wider program targeted for twenty thirty-five."),
# ---- total cost
M("Add it up, and HOFOR's planned tunnels alone — there are supposed to be seven of them in total — are priced above three and a half billion kroner combined, just for the digging.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
M("Including the surface projects, press reports on the whole Copenhagen cloudburst program put the running total at around eleven billion kroner through twenty thirty-five. One older city-HOFOR agreement instead cites a much bigger figure, twenty billion. I couldn't fully reconcile the two.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],90)),
B("Compare either number to the bill from just one storm, back in twenty eleven, and the math gets uncomfortable fast.","ONE STORM VS. TWO DECADES OF DEFENSE (BN DKK)",[("2011 storm",6.5,C_),("Program to 2035",11,BL)],unit='bn',fmt='{:,.1f}',max=13,bot="one bad afternoon already cost over half the lower estimate"),
M("In other words: one bad afternoon in twenty eleven already cost more than half of what the entire multi-decade fix is projected to cost, on the more conservative estimate. And storms like that are forecast to get more common, not less.",
  (CPH[0],CPH[1],90),(CPH[0],CPH[1],160)),
# ---- the mechanism, zoomed out
FL("Zoom out, and the whole system is really just four steps, repeated under different neighborhoods, over and over.","THE SYSTEM, IN FOUR STEPS",[("RAIN FALLS",BL),("DRAINS & SEWERS",GR),("TUNNEL FILLS",Y_),("PUMPED TO SEA",C_)],gap=.95,bot="the same four steps, repeated under different neighborhoods"),
# ---- risks / honesty
SL("So is the city keeping up?",[("IS THE CITY",100,W_),("KEEPING UP",110,Y_),("WITH THE RAIN?",90,C_)],gap=.8),
M("First risk: timing. Svanemøllen alone won't be finished until twenty thirty-three. Other tunnels stretch deep into the twenty thirties. Climate change isn't waiting around for permits, tenders, or construction schedules.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("Second risk: the scaled-back surface plan. Cutting the project list from roughly three hundred down to around sixty, to save money, also means fewer parks and green spaces soaking up rain before it ever reaches a sewer.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
M("Third risk: coordination. SST04 alone spans four different utilities and several municipal borders. Big shared infrastructure, split across that many separate budgets and boards, is exactly where schedules tend to slip.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("Fourth risk: fairness. If the whole program rides on water tariffs, the people who pay the most relative to their income may not be the people whose basements actually get protected first.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
M("And a fifth, smaller point, but a telling one: even basic facts are hard to pin down here. Sources disagree on whether the very first tunnel opens this year or next, and on the program's total price tag. That's how fast-moving, and how opaque, a project this size can be.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
# ---- closing
M("So what should you watch for next? Whether Kalvebod Brygge's completion actually gets confirmed this year. Whether SST04's contract gets awarded. And whether Svanemøllen stays on schedule for twenty thirty-three.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],90),year='NEXT'),
M("Copenhagen's bet, essentially, is that spending billions on invisible concrete underground is cheaper, over time, than cleaning up after the next storm. It's a hard sell politically, because nobody cuts a ribbon for an empty tunnel.",
  (CPH[0],CPH[1],90),(CPH[0],CPH[1],160)),
M("It's also why foreign journalists and city planners keep showing up here. Copenhagen's cloudburst program gets cited abroad as one of the clearer examples of a rich, flood-prone city actually trying to engineer its way out of the problem, not just talk about it.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("A quick note on sources: tunnel lengths, capacities, and costs here come from HOFOR, the City of Copenhagen's own planning documents, engineering-consultant project pages, and tunneling-industry press. SST04's price is a tender estimate, not a signed contract.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],260)),
M("This isn't investment advice, and it isn't a verdict on whether the city is spending the money well. It's just one of the biggest, least visible infrastructure stories happening in Denmark right now, running right under people's feet.",
  (CPH[0],CPH[1],260),(CPH[0],CPH[1],160)),
M("So here's the real question. Can a city actually out-build its own climate, tunnel by tunnel, billion by billion? Or does the rain just keep getting ahead of the schedule? Let us know what you think in the comments.",
  (CPH[0],CPH[1],160),(CPH[0],CPH[1],90)),
('flag',dict(t1="COPENHAGEN'S WAR ON THE RAIN",t2="THANKS FOR WATCHING"),"That's the story of Copenhagen's underground war on the rain. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you want more about Denmark's future, its engineering, and its technology, subscribe, and see you in the next one."),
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
    A=dict(P,v1=m); B_=_shift(dict(P,v0=m),tA)
    B_['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B_,b)]
S=[x for it in S for x in _split(it)]

import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import lynetteholmeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Sweden':('2a4f86',.3),'Germany':('2a4f86',.3),'Norway':('2a4f86',.3),'United Kingdom':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def FLW(text,top,steps,**kw): return ('flow',dict(top=top,steps=steps,**kw),text)
def LN(text,top,pts,**kw): return ('trend',dict(top=top,pts=pts,**kw),text)
COP=(12.5683,55.6761); LYN=(12.62,55.70)
S=[
# ---- hook
SL("Copenhagen is building itself a brand new island, more or less by hand, out of soil trucked and barged in from building sites all over Denmark. It's not for a park. It's meant to protect the city from the sea, house tens of thousands of people, and somehow pay for its own metro line and a new road tunnel. That's a lot resting on one patch of reclaimed harbor. So let's see how far it's actually gotten.",
   [("AN ISLAND",110,W_),("FROM SCRATCH.",130,Y_),("PAYING FOR",90,GR),("ITSELF?",130,BL)],gap=.9),
# ---- geography
M("This is Copenhagen, built right on the water, facing the narrow strait of Øresund that separates Denmark from Sweden. Just northeast of the old naval base at Refshaleøen, in the harbor itself, engineers are reclaiming land to build an entirely new peninsula: Lynetteholm.",
  (12.5,55.85,650),(12.62,55.70,180),marks=[(COP[0],COP[1],'ffd23f',1.0,'COPENHAGEN')]),
M("Lynetteholm isn't an island out at sea. It's attached to the coast, filling in a stretch of harbor water between Refshaleøen and the existing port district of Nordhavn. When it's finished, it'll add close to three square kilometers of new land right next to the city center.",
  (12.62,55.70,180),(12.62,55.70,90),marks=[(LYN[0],LYN[1],'ffd23f',1.2,'LYNETTEHOLM')],year='2021'),
# ---- triple purpose
SL("Danish officials describe Lynetteholm as doing three jobs at once. First, a climate shield: a solid barrier against rising seas and storm surges moving through the strait. Second, new land: homes and offices for tens of thousands of people. Third, a funding trick: sell that new land, and use the money to pay for a metro extension and a harbor tunnel the city badly wants anyway.",
   [("ONE PROJECT.",100,W_),("THREE JOBS:",120,Y_),("SHIELD, LAND, FUNDING",90,GR)],gap=.9),
# ---- when it started / who runs it
N("Denmark's parliament passed the law authorizing construction in the summer of twenty twenty-one. Building work on the ground started that same year, run by By and Havn, a company jointly owned by the Danish state and the City of Copenhagen.",
  "CONSTRUCTION LAW PASSED",2021,'{:.0f}',"By & Havn: jointly owned by the state and Copenhagen",col=Y_,dur=2.2),
# ---- scale
N("Once finished, Lynetteholm will cover about two hundred seventy-five hectares of former harbor water, something like three square kilometers of brand new land, built from scratch.",
  "NEW LAND AREA",275,'{:.0f} ha',"roughly 2.75 km² of reclaimed harbor water",col=Y_,dur=2.2),
N("The long-range plan calls for homes and workplaces for about thirty-five thousand residents, plus room for another thirty-five thousand jobs, once the island is fully built out.",
  "LONG-TERM TARGET",35000,'{:,.0f}',"~35,000 jobs planned on the same site",col=GR,dur=2.4),
SL("Here's the catch: 'once it's fully built out' means decades. Soil fill is expected to continue roughly through the twenty-fifties. Housing wouldn't really start until then, with the island not fully inhabited until around twenty seventy. This is a fifty-year project, not a five-year one.",
   [("A 50-YEAR",100,W_),("PROJECT,",130,C_),("NOT A 5-YEAR ONE",90,GREY_)],gap=1.0),
# ---- how big a dig
B("The scale of dirt involved is enormous. One recent construction phase alone, stages two through four of the landfill, handled about one point seven million cubic meters of dredged seabed material and delivered three and a half million cubic meters of fill. Reporting calls it Denmark's largest land reclamation project ever attempted.",
  "LANDFILL, STAGES 2-4",[("dredged",1.7,BL),("delivered",3.5,GR)],unit='million m³',fmt='{:,.1f}M',max=4.2,bot="described as Denmark's largest land reclamation project"),
SL("The main builder is the Danish firm Per Aarsleff, with Rohde Nielsen handling much of the dredging. Overseeing it all is By and Havn, the same public company that also develops Copenhagen's Nordhavn and Refshaleøen waterfronts.",
   [("BUILT BY",90,GREY_),("AARSLEFF + ROHDE NIELSEN",110,W_)],gap=1.0),
# ---- the 2026 milestone
N("On June seventeenth, twenty twenty-six, the project hit a real milestone. Workers closed the last gap in a seven-kilometer ring of stone embankment that now encircles the entire site, holding back the harbor so the fill inside can go in dry. King Frederik the Tenth himself placed the final stones.",
  "EMBANKMENT RING CLOSED",2026,'{:.0f}',"a 7 km stone-and-sand ring around the site",col=Y_,dur=2.4),
SL("That ring isn't just a construction wall. It's built to double as part of the storm-surge defense Copenhagen says it needs: a solid barrier of stone with a sand core, strong enough to take a direct hit from the kind of surge the strait can produce in a bad winter storm.",
   [("NOT JUST A",90,GREY_),("WALL —",120,W_),("A STORM SHIELD",110,BL)],gap=.9),
FLW("Here's roughly how you build a peninsula. First, dredge the harbor floor to get a stable base. Second, ring the site with a stone-and-sand embankment, like the one just closed. Third, pump and truck soil in behind that wall for years. Fourth, let it settle before anyone builds anything on top.",
    "HOW YOU BUILD A PENINSULA",[("DREDGE SEABED",BL),("RING THE SITE",Y_),("FILL WITH SOIL",C_),("LET IT SETTLE",GR)],gap=.95),
# ---- the money
SL("Now, the part that's actually controversial isn't the engineering. It's the money. The whole project was sold to the public on one big promise: that it would basically pay for itself.",
   [("THE REAL",100,GREY_),("FIGHT:",130,W_),("THE MONEY",130,C_)],gap=1.0),
FLW("The plan works like this. By and Havn fills the land, then sells building plots once they're ready. That money is supposed to fund a new metro line out to the island and a harbor road tunnel the city has wanted for years, without the state or the municipality needing to pay for those separately.",
    "THE SELF-FINANCING PLAN",[("FILL LAND",GR),("SELL PLOTS",Y_),("FUND METRO",BL),("FUND TUNNEL",C_)],gap=.95),
B("Even just the landfill part of the project hasn't stayed on budget. The original law set the construction cost near two and a half billion kroner. By the most recent government reporting, that figure had grown to around three point four billion kroner, and officials still call the project financially sound.",
  "LANDFILL COST, OVER TIME",[("2021 law",2.5,BL),("latest estimate",3.4,'ff4d5e')],unit='bn DKK',fmt='{:,.1f}',max=4.2,bot="Danish parliamentary filings"),
B("Zoom out to the whole package, land plus metro plus tunnel, and the numbers get a lot blurrier. A 2020 government estimate put the total near twenty billion kroner. Independent analysts, accounting for costs they say were left out, have put the real total anywhere from thirty-six to forty-two billion.",
  "WHOLE PACKAGE: WIDE RANGE",[("govt. estimate",20,Y_),("independent high est.",42,'ff4d5e')],unit='bn DKK',fmt='{:,.0f}',max=48,bot="estimates disagree by billions of kroner"),
SL("The government's own fact sheet projects land sales could bring in somewhere between seventeen and twenty-three billion kroner. Critics who crunched the same numbers back in twenty twenty concluded that even in the rosiest case, the project would still be short by more than thirteen billion kroner.",
   [("REVENUE VS. COST:",80,GREY_),("STILL A GAP",130,C_)],gap=1.0),
SL("Danish officials still describe Lynetteholm as self-financing. Engineers writing in the trade press have called that claim misleading for years, arguing the real costs of the tunnel and metro were never properly folded into the sales pitch in the first place.",
   [("\"SELF-FINANCING\"?",100,W_),("ENGINEERS SAY NO",120,Y_)],gap=1.0),
# ---- the metro and tunnel
SL("The transit piece everyone's watching is a planned extension of the metro, labelled M5. Stage one would be a bored tunnel running from Copenhagen's central station out to Prags Boulevard, with construction starting around twenty twenty-eight and trains running by twenty thirty-six.",
   [("METRO M5,",90,GREY_),("STAGE ONE: 2036",120,BL)],gap=1.0),
SL("Stage two would carry the line further, on an elevated track from Prags Boulevard across to the new island itself, Lynetteholm North. Current planning documents put that stretch opening around twenty forty-five, nearly a decade after the first stage.",
   [("STAGE TWO:",90,GREY_),("LYNETTEHOLM BY ~2045",110,BL)],gap=1.0),
B("As of twenty twenty-six, city planners put just that stretch, Prags Boulevard to Lynetteholm North, at somewhere between four point six and five point six billion kroner, in current prices, with what the planning documents themselves call considerable uncertainty.",
  "THAT TUNNEL STRETCH ALONE",[("low estimate",4.6,BL),("high estimate",5.6,Y_)],unit='bn DKK',fmt='{:,.1f}',max=6.5,bot="2026 prices; planners call it considerably uncertain"),
SL("Under a twenty twenty-six agreement between the national government and Copenhagen, that stretch counts as an optional add-on. If the city wants it, the city has to find the financing itself, on top of everything else already budgeted.",
   [("WHO PAYS?",120,Y_),("COPENHAGEN DOES",110,W_)],gap=1.0),
SL("There's a second piece of infrastructure riding on this too: a long-planned road tunnel under the harbor called the Eastern Ring Road, meant to pull traffic out of the city center. Its cost and route still depend partly on exactly how the metro tunnel gets built.",
   [("ALSO WAITING:",90,GREY_),("THE RING ROAD",120,C_)],gap=1.0),
# ---- transboundary angle
M("Zoom out across the strait, and the project gets another audience: Sweden sits just a few kilometers away, and the Baltic Sea beyond it is one of the most studied, and most polluted, bodies of water in Europe. Dredging and dumping that much seabed doesn't stay a purely Danish concern.",
  (12.9,55.6,650),(12.7,55.65,500),marks=[(COP[0],COP[1],'ffd23f',1.0,'COPENHAGEN')]),
SL("In October twenty twenty-one, a Danish environmental group called the Climate Movement sued the national Ministry of Transport over Lynetteholm, arguing the government skipped legally required environmental assessments before approving the project.",
   [("2021:",100,GREY_),("LAWSUIT FILED",130,C_)],gap=1.0),
SL("Specifically, the group argues Denmark should have carried out a strategic environmental assessment covering the whole project, and that it breached the Espoo Convention, the international rule requiring countries to assess environmental harm that could cross borders, like sediment drifting toward Swedish and German waters.",
   [("THE CLAIM:",90,GREY_),("NO IMPACT STUDY",120,Y_)],gap=1.0),
SL("As of this video, the case is still working its way through Denmark's Eastern High Court. Legal researchers were still analyzing the standing and access-to-information questions it raises as recently as twenty twenty-five, and no final ruling had been reported.",
   [("STATUS:",110,W_),("STILL UNRESOLVED",120,C_)],gap=1.0),
SL("Denmark isn't the only one unhappy about it. In September twenty twenty-three, the Coalition Clean Baltic, a network of environmental groups from across the Baltic region, published a manifesto specifically opposing Lynetteholm, citing the risk to shared Baltic Sea waters.",
   [("REGIONAL PUSHBACK:",80,GREY_),("COALITION CLEAN BALTIC",100,Y_)],gap=1.0),
N("As part of its environmental permit, the project must offset nutrient pollution released by the construction. The latest progress report, covering twenty twenty-five, was published in May of this year, showing regulators are still actively tracking the compensation scheme years into the build.",
  "ONGOING MONITORING",2025,'{:.0f}',"nutrient-compensation progress report, published May 2026",col=C_,dur=2.2),
SL("Closer to home, reaction has been mixed at best. Residents and workers on neighboring Refshaleøen, right next to the construction site, have described themselves as unenthusiastic about both the project and By and Havn, the company running it.",
   [("LOCAL MOOD:",100,GREY_),("NOT EXACTLY THRILLED",110,W_)],gap=1.0),
# ---- cost trend
LN("Put the fill-cost numbers on a line, and the trend is pretty clear: every major government update since the original law has revised the price upward, never down. That's a pattern worth watching as the rest of the build, the far more expensive rest, still lies ahead.",
   "LANDFILL BUDGET, EACH UPDATE",[("2021 law",2.5,'2.5bn kr',.3),("2022 update",2.9,'2.9bn kr',1.4),("latest",3.4,'3.4bn kr',2.5)],col='ff4d5e',bot="never revised down so far"),
# ---- recap
('timeline',dict(ev=[("2021","LAW & LAWSUIT",W_),("2026","RING CLOSED",Y_),("2028","METRO WORK STARTS",BL),("2036","METRO STAGE 1",BL),("2045","METRO STAGE 2",BL),("2070","FULL HABITATION",GR)],gap=1.5),
 "Here's the shape of it so far. Parliament authorizes the project, and the climate movement sues, both in twenty twenty-one. The embankment ring closes in twenty twenty-six. Metro construction, if it happens on schedule, starts in twenty twenty-eight, opens in stages by twenty thirty-six and twenty forty-five. Full habitation isn't expected until around twenty seventy."),
# ---- honest look
SL("What could go right: the embankment holds, the land sells well, the metro and tunnel get built roughly on budget, and Copenhagen ends up with both a flood defense and a new neighborhood for the price of neither, more or less.",
   [("WHAT COULD",100,W_),("GO RIGHT",130,GR)],gap=1.0),
SL("What could go wrong: costs keep climbing the way they have every year so far, the court case drags on or succeeds, land sales disappoint in a softer property market, and taxpayers end up quietly covering a gap that was supposed to close itself.",
   [("WHAT COULD",100,W_),("GO WRONG",130,C_)],gap=1.0),
SL("A quick note on the figures here: Danish government estimates, parliamentary filings and independent engineering critiques disagree with each other by billions of kroner, sometimes because they're counting different things. I've shown the ranges rather than picking one number to sound tidy.",
   [("A NOTE ON",90,GREY_),("THE NUMBERS",110,W_)],gap=1.1),
SL("What to watch next: whether the Eastern High Court rules on the environmental case, how Copenhagen's city council handles the tunnel financing question in its twenty twenty-seven budget talks, and whether the next cost update, inevitably, goes up again.",
   [("WHAT TO",100,W_),("WATCH NEXT",130,Y_)],gap=1.0),
SL("So here's the real question. Is Lynetteholm a genuinely clever way to build flood defense, housing and transit all at once, for close to nothing extra? Or is it a very expensive bet, dressed up as a sure thing? Tell me what you think in the comments.",
   [("A CLEVER FIX,",100,W_),("OR A COSTLY BET?",110,Y_)],gap=.9),
('flag',dict(t1="AN ISLAND AGAINST THE SEA",t2="THANKS FOR WATCHING"),
 "That's the story of the island Copenhagen is building to save itself from the sea, and the very big financial bet riding on it. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),
 "If you want more about Denmark's future, its engineering and its infrastructure, subscribe, and I'll see you in the next one."),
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

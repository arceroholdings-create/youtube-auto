import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import accsioneng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'; RED_='ff4d5e'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def FLW(text,top,steps,**kw): return ('flow',dict(top=top,steps=steps,**kw),text)
def LN(text,top,pts,**kw): return ('trend',dict(top=top,pts=pts,**kw),text)
AAL=(9.92,57.05); NSEA=(4.0,56.3)
S=[
# ---- hook
SL("Here's a strange fact about Denmark's climate push: its single biggest industrial polluter isn't an oil refinery or a power plant. It's a cement factory on the coast of North Jutland. And that same factory just signed a deal worth billions of kroner to capture almost all of its own carbon dioxide and bury it, starting in twenty thirty. If it works, it could be one of the biggest single climate bets any Danish company has made. If it doesn't, Denmark's twenty thirty climate targets take a direct hit. So let's see what's actually been signed, what it's supposed to fix, and why a cement factory of all places ended up at the center of Denmark's climate strategy.",
   [("DENMARK'S",100,W_),("BIGGEST POLLUTER?",120,Y_),("A CEMENT PLANT.",110,C_)],gap=.95),
# ---- geography
M("This is Aalborg, a port city on the north coast of Jutland, Denmark's mainland peninsula. Just west of the city center sits Aalborg Portland, a sprawling cement plant that's been making Portland cement here since the eighteen hundreds, on a stretch of coast built almost entirely around this one factory.",
  (9.5,56.3,520),(9.92,57.05,70),marks=[(AAL[0],AAL[1],'ffd23f',1.0,'AALBORG')]),
# ---- scale / ownership
N("Today it's Denmark's only cement producer, grey and white combined, with capacity for around three million tonnes a year. It's owned by the Italian group Cementir Holding, which bought the plant back in two thousand four, and it directly employs somewhere around three hundred fifty people, plus a lot more through outside contractors on site.",
  "CEMENT CAPACITY",3,'{:.0f}M tonnes/yr',"Denmark's only cement producer; owned by Italy's Cementir since 2004",col=Y_,dur=2.2),
# ---- global context
SL("Zoom out and cement is a genuinely hard global problem, not just a Danish one. The industry is estimated to produce something like seven to eight percent of the entire world's CO2 emissions, more than most countries manage on their own. Whatever gets solved, or doesn't, in Aalborg has a lot riding on it well beyond Denmark's borders.",
   [("CEMENT:",100,GREY_),("7-8% OF WORLD CO2",110,W_)],gap=1.0),
# ---- emissions trend
LN("Put the numbers on a line and the local trend is real: the plant's own figures show emissions falling from about two point three million tonnes of CO2 in twenty twenty-one to around one point four million in twenty twenty-four, down more than a third, mostly from switching to waste-derived fuel and selling lower-carbon cement blends.",
   "AALBORG PORTLAND CO2 EMISSIONS",[("2021",2.3,'2.3M t',.3),("2024",1.4,'1.4M t',1.8)],col=GR,bot="down more than a third in 3 years, mainly via alternative fuels"),
SL("Even so, estimates still put this one factory at somewhere between two and four percent of all of Denmark's national CO2 emissions, depending on the year and who's counting. Either way, that's enormous for a single site.",
   [("ONE FACTORY,",100,GREY_),("2-4% OF DENMARK",110,C_)],gap=1.0),
# ---- why cement is hard
SL("Here's the part that makes cement genuinely hard to fix. Only about half the CO2 comes from burning fuel to heat the kiln. The other half comes from the chemistry itself: heating limestone to make clinker releases carbon dioxide as a byproduct, no matter what fuel lights the furnace.",
   [("HALF FUEL.",110,W_),("HALF CHEMISTRY.",120,Y_)],gap=1.0),
FLW("Limestone and chalk go into a kiln heated past fourteen hundred fifty degrees Celsius. What comes out is clinker, the raw ingredient of cement, plus carbon dioxide from two separate sources at once: the fuel burned, and the rock itself breaking down as it heats.",
    "HOW A KILN MAKES CO2 TWICE",[("LIMESTONE + CHALK",BL),("KILN, 1450°C",Y_),("CLINKER OUT",C_),("CO2: FUEL + ROCK",GR)],gap=.95),
SL("One fix the company already sells is a cement blend called FutureCem, with roughly thirty percent less clinker, and so a smaller climate footprint, on the market in Denmark since twenty twenty-one. Early sales ran well below what was planned, so the company cut prices to push it, with a goal of selling it right across Europe by twenty thirty.",
   [("FUTURECEM:",90,GREY_),("30% LESS CLINKER",110,GR)],gap=1.0),
# ---- why CCS now
SL("But a lower-carbon recipe only goes so far. You still can't fire a kiln without releasing CO2 from the rock itself. And there's a financial push here too: the price of emitting carbon under Europe's own carbon market keeps climbing, which makes paying to catch and bury that CO2 look a lot more rational than it did a few years ago.",
   [("CARBON HAS",100,GREY_),("A PRICE NOW",120,C_)],gap=1.0),
# ---- ACCSION
SL("Enter ACCSION: Aalborg Portland Carbon Capture and Storage, using Infrastructure Onshore in North Jutland. It's the plant's answer, designed to grab the CO2 right out of the kiln exhaust before it ever reaches open air.",
   [("MEET",90,GREY_),("ACCSION",140,Y_)],gap=1.1),
N("The target is to capture around ninety-five percent of the CO2 coming off the kilns, purify it, and liquefy it for transport. The capture technology itself comes from the French industrial gas company Air Liquide.",
  "TARGET CAPTURE RATE",95,'{:.0f}%',"of kiln CO2, purified and liquefied on-site; tech from Air Liquide",col=GR,dur=2.2),
N("Under the contract Aalborg Portland signed with the Danish state, it's committed to capturing and storing one point two five million tonnes of CO2 every single year, for fifteen straight years, as part of the company's own goal of full carbon neutrality on its direct emissions by twenty thirty.",
  "CONTRACTED CAPTURE VOLUME",1.25,'{:.2f}M t/yr',"under a 15-year state contract, starting 2030",col=Y_,dur=2.2),
# ---- funding
B("The money backing this splits across two pots. The European Union's Innovation Fund already committed roughly one point six billion kroner, about two hundred twenty million euros, toward building the capture plant itself. On top of that, Denmark's own state contract can pay out up to sixteen and a half billion kroner, something like two and a half billion US dollars, over those fifteen years.",
  "WHO'S PAYING",[("EU Innovation Fund",1.6,BL),("Danish state contract (up to)",16.5,Y_)],unit='bn DKK',fmt='{:,.1f}',max=18,bot="EU grant funds the plant; Danish contract pays per tonne captured"),
SL("Do some quick, rough math on just that state contract, and it works out to something like eight hundred eighty kroner of public support for every single tonne of CO2 captured, back of an envelope, not an official figure. That's roughly the price Denmark is effectively willing to pay to keep this plant's carbon out of the sky.",
   [("~880 KR",130,Y_),("PER TONNE CAUGHT",100,W_)],gap=1.1),
SL("That state money comes out of a much bigger pool: twenty-eight point seven billion kroner Denmark set aside specifically to pay companies for capturing and storing carbon, across several industries, not just cement.",
   [("THE POOL:",90,GREY_),("28.7BN KRONER",120,W_)],gap=1.0),
# ---- the tender drama
SL("But getting that money wasn't simple. Ten companies were originally short-listed to compete for a slice of that pool, covering cement, waste incineration and other heavy industry. By the time final bids were due, eight or nine of those ten had walked away from the process entirely.",
   [("10 COMPANIES",100,W_),("SHORTLISTED",120,Y_)],gap=1.0),
SL("Why? Reporting points to strict contract terms: steep financial penalties if construction ran late, a compressed timeline, no guaranteed access to licensed CO2 storage, and price caps that made the economics too risky for projects that had looked viable early on.",
   [("WHY DID",90,GREY_),("8 OR 9 WALK?",120,C_)],gap=1.0),
SL("That left just two bidders standing: Aalborg Portland, and a project called Gaia Carbon Capture, built around the Copenhagen waste-heat company Vestforbrænding and the investment firm CIP. Gaia would have captured CO2 from burning household waste for district heating, a completely different kind of emission source than a cement kiln, which says something about how wide this funding pool was meant to reach.",
   [("DOWN TO",90,GREY_),("TWO BIDDERS",120,W_)],gap=1.0),
SL("In the spring of twenty twenty-six, the Danish Energy Agency picked a single winner. Aalborg Portland took the contract. Gaia was offered a smaller, partial deal instead, and by most reporting, turned it down rather than scale back.",
   [("WINNER:",100,GREY_),("AALBORG PORTLAND",110,Y_)],gap=1.0),
SL("That outcome drew real criticism. Denmark's district-heating industry group warned that funding just one project out of this entire pool probably isn't enough, on its own, to hit the country's twenty thirty climate targets.",
   [("CRITICS SAY",90,GREY_),("ONE ISN'T ENOUGH",110,C_)],gap=1.0),
# ---- special status / timeline
N("In November twenty twenty-five, the Danish government had already granted ACCSION something called special status: a designation meant to speed the project through permitting and planning approval faster than normal industrial projects get.",
  "SPECIAL STATUS GRANTED",2025,'{:.0f}',"fast-tracks permitting and planning approval",col=C_,dur=2.2),
('timeline',dict(ev=[("2022","PILOT: CORT",W_),("2025","SPECIAL STATUS",Y_),("2026","CONTRACT SIGNED",BL),("2027","CONSTRUCTION STARTS",C_),("2030","CAPTURE BEGINS",GR)],gap=1.3),
 "Here's the shape of the timeline. An early pilot capture unit called CORT ran at the plant from twenty twenty-two, with help from the Technical University of Denmark. Special status landed in twenty twenty-five. The full contract was signed in June twenty twenty-six. Construction is planned for twenty twenty-seven through twenty thirty. And if all goes to plan, full-scale capture switches on in twenty thirty."),
# ---- transport & storage
M("Once it's captured, the CO2 still has to go somewhere. The plan is to move it, likely by pipeline and ship, to a licensed storage site under the Danish North Sea, with the UK-based Harbour Energy handling the transport and storage side. Harbour Energy already runs CO2 storage projects elsewhere in the North Sea, so Denmark isn't picking an untested partner. Still, the exact storage field for this project hasn't been named publicly yet.",
  (9.92,57.05,70),(5.0,56.2,650),marks=[(AAL[0],AAL[1],'ffd23f',1.0,'AALBORG'),(NSEA[0],NSEA[1],'4aa3ff',2.4,'NORTH SEA STORAGE')]),
SL("If that sounds familiar, it should. An earlier video on this channel covered Project Greensand, where Denmark already pipes captured CO2 under an old oil field in the North Sea. ACCSION's carbon is expected to head to a broadly similar kind of site.",
   [("SOUND FAMILIAR?",110,W_),("MEET GREENSAND",120,Y_)],gap=1.0),
# ---- wider race and caution
SL("Denmark isn't alone in trying this on cement. Across Europe, Heidelberg Materials alone has similar capture projects lined up in Canada, Belgium, Sweden and the United States, most aiming to start between twenty twenty-seven and twenty thirty. Aalborg Portland is one entrant in a much bigger, continent-wide race to prove cement CCS can actually pay for itself.",
   [("A CONTINENT-WIDE",90,GREY_),("RACE",140,C_)],gap=1.0),
SL("Worth keeping in view: none of this is guaranteed to work financially. In October twenty twenty-six, Heidelberg Materials paused one of those projects, a very similar cement-CCS plant in Germany at its Geseke site, citing missing CO2 transport and storage infrastructure, and economics that didn't add up yet.",
   [("WARNING SIGN:",100,GREY_),("GERMANY PAUSED",120,RED_)],gap=1.0),
SL("There's also a quieter local angle. Denmark keeps building concrete-heavy megaprojects of its own: new metro lines, offshore wind foundations, the Lynetteholm island we covered before. Every one of them needs cement, so a cleaner domestic supply isn't just about this one factory's conscience.",
   [("DENMARK NEEDS",90,GREY_),("CONCRETE TOO",120,W_)],gap=1.0),
# ---- honest look
SL("What could go right: Denmark proves that one of the world's hardest industries to decarbonize can actually get close to zero, and hands other cement makers worldwide a working blueprint instead of just a theory, maybe even making this plant a selling point rather than a liability.",
   [("WHAT COULD",100,W_),("GO RIGHT",130,GR)],gap=1.0),
SL("What could go wrong: construction runs into the same penalty clauses that scared off other bidders, costs climb the way Lynetteholm's did, the storage site falls through, or it simply turns out one project wasn't enough to hit twenty thirty's targets on its own.",
   [("WHAT COULD",100,W_),("GO WRONG",130,C_)],gap=1.0),
SL("A note on the numbers: emissions estimates, funding totals, even the exact capture volume, vary a bit depending on the year and the source quoted. Government filings and company reports don't always agree to the decimal, and that back-of-envelope cost-per-tonne figure is mine, not an official one. I've used ranges here rather than picking whichever number sounds tidiest.",
   [("A NOTE ON",90,GREY_),("THE NUMBERS",110,W_)],gap=1.1),
SL("What to watch next: whether construction actually breaks ground on schedule in twenty twenty-seven, whether Gaia's rival project gets revived in a future funding round, and whether Heidelberg's pause in Germany turns out to be one company's problem, or cement CCS's problem everywhere.",
   [("WHAT TO",100,W_),("WATCH NEXT",130,Y_)],gap=1.0),
SL("So here's the real question. Is betting Denmark's hardest-to-abate industry on one factory, one contract and one capture technology smart focus, or risky concentration? Tell me what you think in the comments.",
   [("SMART FOCUS,",100,W_),("OR RISKY BET?",110,Y_)],gap=.9),
('flag',dict(t1="A FACTORY BURYING ITS OWN CO2",t2="THANKS FOR WATCHING"),
 "That's the story of the cement plant trying to capture almost all of its own carbon, and the billions riding on whether it actually works. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),
 "If you want more about Denmark's future, its engineering and its industry, subscribe, and I'll see you in the next one."),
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

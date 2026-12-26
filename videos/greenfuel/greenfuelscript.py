import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import greenfueleng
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
CPH=(12.57,55.68); AABENRAA=(9.42,55.04)
S=[
# ---- hook
SL("Here's a strange one. A Danish shipping company spent years building ships that run on clean fuel. Last year it had more of those ships than ever. It also burned less green fuel than the year before. So what's going on?",
   [("TWENTY-FIVE",150,W_),("GREEN SHIPS.",130,BL),("LESS GREEN FUEL?",100,Y_)],gap=.9),
# ---- meet Maersk
M("Meet Maersk. It's one of the biggest container shipping companies on the planet, and it was founded in Denmark more than a hundred years ago. Its ships move goods for half the world's retailers, and right now, it's trying to get off fossil fuel faster than almost anyone else in shipping.",
  (10.3,56,1000),(10.3,56,780),marks=[(CPH[0],CPH[1],'ffd23f',1.0,'COPENHAGEN: MAERSK HQ')]),
N("Here's why this matters. International shipping produces something like three percent of the world's carbon dioxide, roughly the same range as aviation. Cleaning up a container ship isn't a side project. It's real climate math.",
  "SHIPPING'S CO2 SHARE",3,'~{:.0f}% of global CO2',"roughly, as widely estimated",col=C_,dur=1.4),
N("Maersk runs something like seven hundred ships; reports differ a bit on the exact count. Only twenty-five of them, so far, are built to burn green methanol.",
  "MAERSK'S FLEET, ROUGHLY",742,'{:,.0f} ships',"only 25 can burn green methanol",col=BL),
N("Maersk has set itself a public target: net-zero emissions across its whole business by twenty forty. That's an ambitious deadline, and green methanol was supposed to be a big part of hitting it.",
  "MAERSK'S OWN TARGET",2040,'{:.0f}',"net-zero across its whole business, it says",col=Y_,dur=2.6),
# ---- the ship
SL("It started with one ship: the Laura Mærsk. Delivered in the summer of twenty twenty-three, built in South Korea, and the first container ship in the world designed to run on green methanol.",
   [("MEET",80,GREY_),("LAURA MÆRSK",130,BL)],gap=.9),
N("Its maiden voyage covered about twenty-one thousand five hundred kilometers, sailing from Korea to Denmark. It stopped in Singapore to take on its first batch of green methanol, supplied by the Dutch producer OCI Global.",
  "MAIDEN VOYAGE, 2023",21500,'{:,.0f} km',"Korea to Denmark, bunkering in Singapore",col=GR,dur=2.2),
SL("A couple of months later, Maersk signed a longer-term deal with Equinor, the Norwegian energy company, to keep supplying green methanol for that one ship's regular routes.",
   [("ENTER:",80,GREY_),("EQUINOR",120,GR)],gap=1.0),
N("Here's a catch. Methanol holds less energy than fuel oil, so a ship burns roughly twice as much to go the same distance. These ships are dual-fuel: they can still burn ordinary fuel when green methanol isn't available.",
  "METHANOL VS. FUEL OIL",2,'~{:.0f}x the volume',"to sail the same distance",col=C_,dur=1.6),
N("Take the Ane Mærsk. Running green instead of conventional fuel saves it around two hundred and eighty tonnes of carbon dioxide a day, Maersk says. That's the upside, when green fuel is actually available.",
  "ANE MÆRSK, RUNNING GREEN",280,'{:,.0f} tonnes CO2/day saved',"vs. a comparable conventional ship",col=GR),
# ---- the order book
SL("So why build dual-fuel ships at all, instead of waiting for pure green ones? Because in twenty twenty-one, nobody knew how fast green fuel would scale. Maersk made a bet anyway, and kept doubling down.",
   [("THE",90,W_),("ORDER BOOK",120,Y_)],gap=.9),
B("Maersk placed its first big methanol order in August twenty twenty-one: a one point four billion dollar bet on twelve large vessels. More orders followed, and by mid twenty twenty-three the tally reached twenty-five ships.",
  "METHANOL SHIPS ON ORDER",[("2021",13,BL),("2022",19,Y_),("2023",25,GR)],unit='ships',fmt='{:,.0f}',max=30,bot="various sizes, cumulative"),
N("Ten of those twenty-five ships joined the fleet during twenty twenty-five alone. Six more are due in twenty twenty-six, with the last one arriving by March twenty twenty-seven. In other words: the ships are basically on schedule.",
  "DELIVERIES",25,'{:,.0f} ships, on schedule',"10 joined in 2025; 6 more in 2026",col=GR,dur=2.2),
# ---- but the fuel
SL("The ships are the easy part, relatively speaking. The harder problem is the fuel. Green methanol doesn't come out of the ground. Someone has to manufacture it, and that's where Denmark's story gets interesting.",
   [("BUT THE",100,W_),("FUEL?",140,C_)],gap=1.0),
FLW("Here's the recipe. Take renewable electricity, split water into hydrogen, then combine that hydrogen with captured carbon dioxide. Run the chemistry, and you get e-methanol: a fuel that's almost chemically identical to the fossil version, just made without oil.",
    "HOW E-METHANOL IS MADE",[("SOLAR POWER",Y_),("HYDROGEN",BL),("+ CAPTURED CO2",C_),("E-METHANOL",GR)],gap=.95),
M("Down in the south of Jutland, near the German border, there's a town called Aabenraa. Next to it sits a solar park, and next to that, a chemical plant most people have never heard of. It's called Kassø.",
  (9.42,55.04,500),(9.42,55.04,360),marks=[(AABENRAA[0],AABENRAA[1],'ffd23f',1.0,'AABENRAA')]),
N("The solar park alone produces three hundred and four megawatts at peak. That power doesn't go to homes. It goes straight into making fuel.",
  "KASSØ SOLAR PARK",304,'{:,.0f} MW peak',"powers the plant next door",col=Y_,dur=1.8),
M("Kassø opened in May twenty twenty-five, and it's described as the world's first e-methanol plant built at large, commercial scale. Not a lab. Not a pilot. An actual factory, running every day.",
  (9.42,55.04,380),(9.42,55.04,280),marks=[(AABENRAA[0],AABENRAA[1],'ffd23f',1.0,'KASSØ')],year='MAY 2025'),
SL("Denmark had already made small amounts of green methanol before this, mostly from biogas or waste. What's different about Kassø is scale: it's the first plant anywhere built to make this much e-methanol as a continuous commercial operation.",
   [("NOT A LAB.",90,W_),("A FACTORY.",130,GR)],gap=1.1),
N("At full tilt, Kassø is designed to make forty-two thousand tonnes of e-methanol a year. By late twenty twenty-six, the operator said it was running at around a hundred tonnes a day, which is close to that full rate.",
  "KASSØ CAPACITY",42000,'{:,.0f} tonnes/year',"running near full rate by late 2026",col=BL,dur=2.4),
SL("The plant belongs to a joint venture: the Danish company European Energy holds fifty-one percent, the Japanese trading house Mitsui holds the rest. In January twenty twenty-six they lined up bridge financing, partly backed by Denmark's own export-credit agency, EIFO.",
   [("WHO OWNS",90,GREY_),("KASSØ?",130,BL)],gap=1.0),
N("European Energy also picked up European Union funding, worth about fifty-five million euros, for a next generation of power-to-X plants in southern Denmark. Kassø is meant to be a first step, not the last one.",
  "EU BACKING FOR MORE PtX",55.8,'€{:,.1f} million',"grant for next-gen plants in S. Denmark",col=C_,dur=2.0),
# ---- the buyers
SL("So who actually buys Kassø's fuel? Four companies, publicly, so far. And the list might surprise you.",
   [("FOUR",150,Y_),("BUYERS",130,W_)],gap=1.0),
SL("Maersk committed to ten thousand tonnes a year, back in twenty twenty-one. LEGO and Novo Nordisk buy methanol too, as a raw material for their own factories, not to burn. And in August twenty twenty-six, OMV signed on as buyer number four.",
   [("MAERSK",80,BL),("LEGO",80,Y_),("NOVO NORDISK",80,GR),("OMV",80,C_)],gap=.7),
SL("That's worth pausing on. Two of Kassø's four customers aren't shipping companies at all. They just want cleaner raw methanol for making plastic bricks and diabetes drugs. Shipping isn't the only market chasing this stuff.",
   [("WAIT —",90,W_),("LEGO BUYS FUEL?",100,Y_)],gap=1.0),
# ---- the gap
N("Here's the number that matters most for our story. Maersk's own Kassø commitment is ten thousand tonnes a year. That's less than a quarter of everything the plant can produce.",
  "MAERSK'S SHARE OF KASSØ",10000,'{:,.0f} tonnes/year',"under a quarter of the plant's output",col=C_,dur=2.0),
B("Now compare that to demand. One industry estimate said just eight of Maersk's largest ships could need three hundred thousand tonnes or more of green methanol a year. Kassø's entire output, even flat out, is a small fraction of that.",
  "TONNES OF METHANOL A YEAR",[("Kassø plant",42000,BL),("8 ships' need",330000,C_)],unit='t',fmt='{:,.0f}',max=380000,bot="2021 industry estimate for 8 ships"),
SL("So one plant, however impressive, was never going to feed Maersk's whole green fleet on its own. That was always going to need many more plants like it, scattered across Europe and beyond.",
   [("ONE PLANT.",110,W_),("NOT ENOUGH.",130,C_)],gap=1.0),
# ---- the reality check
B("And here's where it gets genuinely strange. Maersk's own numbers show its use of biofuel and green methanol fell to about one thousand five hundred gigawatt-hours in twenty twenty-five.",
  "MAERSK'S GREEN FUEL USE",[("2024",3034,BL),("2025",1524,C_)],unit='GWh',fmt='{:,.0f}',max=3200,bot="biofuel + green methanol, by energy"),
B("That's down from roughly three thousand gigawatt-hours in twenty twenty-four. Call it close to a fifty percent drop, in the very year its green-capable fleet kept growing.",
  "MAERSK'S GREEN FUEL USE",[("2024",3034,BL),("2025",1524,C_)],unit='GWh',fmt='{:,.0f}',max=3200,bot="a ~50% drop, fleet still growing"),
SL("So why would a company burn less green fuel while owning more green ships? A few reasons line up.",
   [("WHY THE",90,GREY_),("GAP?",150,Y_)],gap=1.1),
N("Reason one: price. In the middle of twenty twenty-six, sustainable methanol in Singapore was priced at roughly two and a half times the energy-equivalent cost of ordinary heavy fuel oil. Green fuel still costs real money.",
  "GREEN METHANOL PREMIUM",2.6,'~{:.1f}x fuel oil',"energy-equivalent, Singapore, mid-2026",col=C_,dur=2.0),
SL("That premium moves around. Conventional fuel oil prices themselves spiked hard in twenty twenty-six, after the Iran war disrupted oil markets, which narrowed the gap somewhat. But green methanol has stayed the pricier option, pretty much everywhere it's sold.",
   [("PRICES",90,W_),("SWING, TOO",110,C_)],gap=1.0),
SL("Reason two: there isn't much green methanol to go around yet. Kassø is one of very few plants running at commercial scale anywhere. Most of the methanol that exists is still made from fossil gas.",
   [("NOT ENOUGH",100,W_),("GREEN FUEL",120,Y_),("EXISTS YET",100,C_)],gap=.9),
SL("Even where green methanol exists, getting it to the right port, in the right ship's tank, at the right time, is its own logistics puzzle. Maersk itself has said bunkering methanol isn't standardized yet across the industry.",
   [("BUNKERING:",80,GREY_),("NO STANDARD",120,C_)],gap=1.1),
N("By recent counts, Maersk has carried out something like thirty methanol bunkering operations across its whole fleet, so far. That's still a tiny number, for a shipping giant this size.",
  "METHANOL BUNKERING SO FAR",30,'~{:,.0f} operations',"across Maersk's whole fleet, by recent counts",col=C_,dur=2.0),
SL("Reason three: the rules keep moving. The EU's FuelEU Maritime law, in force since January twenty twenty-five, slowly raises the bar on how clean a ship's fuel must be. It phases in gently, so there's little pressure to switch early.",
   [("EU RULES:",80,GREY_),("SLOW RAMP",120,BL)],gap=1.0),
SL("Globally, the picture is murkier. In October twenty twenty-five, countries at the International Maritime Organization voted to delay a worldwide carbon price on shipping fuel, by a year. That price would have made green fuel look cheaper by comparison.",
   [("IMO VOTE:",80,GREY_),("DELAYED A YEAR",110,C_)],gap=1.0),
SL("That rescheduled vote was due this past October. As of filming, I couldn't confirm what it actually decided, so take that piece as unresolved.",
   [("OUTCOME:",80,GREY_),("UNCONFIRMED",110,Y_)],gap=1.1),
SL("And there's reason four. Through twenty twenty-six, Maersk's big new shipbuilding orders weren't for more methanol vessels. Reports describe large new orders for dual-fuel LNG ships instead, alongside Maersk's own language about staying, quote, fuel-agnostic.",
   [("2026 ORDERS:",80,GREY_),("MORE LNG",130,BL)],gap=1.0),
SL("Zoom out, though, and methanol is still a serious industry bet, not just a Maersk thing. Back in twenty twenty-three, the global order book for methanol-capable ships already topped a hundred vessels, across several shipping lines.",
   [("THE WIDER",90,W_),("INDUSTRY BET",120,Y_)],gap=1.0),
SL("In other words, methanol looks less like Maersk's one big answer and more like one option among several: methanol where it's available, LNG where it's cheaper and easier to bunker, and conventional fuel everywhere else, for now.",
   [("METHANOL:",80,GREY_),("ONE OPTION",120,W_),("AMONG SEVERAL",100,Y_)],gap=.9),
# ---- recap
('timeline',dict(ev=[("2021","FIRST ORDER",W_),("2023","LAURA SAILS",BL),("2025","KASSØ OPENS",GR),("2026","FUEL USE DROPS",C_),("2027","FLEET DONE",Y_)],gap=1.6),
 "So here's the shape of the story. The first methanol ships were ordered in twenty twenty-one. Laura Mærsk sailed in twenty twenty-three. Kassø opened in twenty twenty-five, the same year fuel use dropped. The last ordered ship arrives in twenty twenty-seven."),
# ---- honest look
SL("To be fair to the optimists: Kassø works. The chemistry is proven at real scale, not just on paper. European Energy already talks about building more plants like it, once the rules settle down.",
   [("WHAT COULD",90,W_),("GO RIGHT",120,GR)],gap=1.0),
SL("If that delayed global carbon price on shipping fuel is eventually adopted, the economics could flip fast. Green fuel would look a lot more competitive overnight, and plants like Kassø would suddenly look undersized, not oversized.",
   [("IF THE CARBON",90,W_),("PRICE LANDS",120,GR)],gap=1.0),
SL("And to be fair to the skeptics: a slow, patchwork rollout of fuel and a weakening global carbon price could leave Denmark with a brilliant demonstration plant, and not much more than that, for years.",
   [("WHAT COULD",90,W_),("GO WRONG",120,C_)],gap=1.0),
SL("A quick note on the numbers here: fleet sizes, ship counts and prices are reported slightly differently across sources, so I've rounded and flagged the ones that are closer to estimates than hard facts.",
   [("A NOTE ON",80,GREY_),("THE NUMBERS",110,W_)],gap=1.1),
SL("So what should you watch for? Whether Kassø announces a fifth buyer. Whether that delayed IMO carbon price finally gets adopted. And whether Maersk's next big newbuilding order is green methanol again, or something else entirely.",
   [("WHAT TO",90,W_),("WATCH NEXT",120,Y_)],gap=1.0),
SL("So here's the real question. Is Kassø the first of many Danish fuel plants, or the only one anyone actually builds? Let us know what you think in the comments.",
   [("ONE PLANT,",100,W_),("OR THE FIRST",100,W_),("OF MANY?",130,Y_)],gap=.9),
('flag',dict(t1="DENMARK'S GREEN FUEL GAMBLE",t2="THANKS FOR WATCHING"),"That's the story of Denmark's first big bet on green ship fuel, and the gap it still has to close. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you want more about Denmark's future, engineering and technology, subscribe, and see you in the next one."),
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

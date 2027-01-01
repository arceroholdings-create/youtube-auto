import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import flexgrideng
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
def PR(text,**kw): return ('price',dict(**kw),text)
def BA(text,mode='charge',**kw): return ('batt',dict(mode=mode,**kw),text)
DKV=(10.3,56.0,760); CPH=(12.57,55.68); JUT=(9.3,56.1)
HASLE=(14.71,55.18); BORN=(14.9,55.1); STRUER=(8.59,56.49); VANDEL=(9.15,55.72); VIBORG=(9.4,56.45); ESB=(8.45,55.47)
S=[
# ---- hook
M("September the sixth, twenty twenty-six. For one single hour, wind and solar cover a hundred and eighty-four percent of everything Denmark's using. Not a typo. A genuine record.",(9.3,56.1,900),(9.3,56.1,700),marks=[(CPH[0],CPH[1],'ffd23f',1.0,'DENMARK')],year='6 SEP 2026'),
N("Let's sit with that number for a second.","PEAK RENEWABLE OUTPUT, 1 HOUR",184,'{:.0f}% of demand',"6 September 2026, reported by OK",col=GR,dur=2.2),
M("On a day like that, power is nearly free. When wind and sun run way past what the grid can use, the wholesale price can fall to zero, or below it.",(9.3,56.1,900),(9.3,56.1,700)),
SL("So power must be cheap now, right?",[("SO POWER'S",100,W_),("CHEAP NOW,",100,W_),("RIGHT?",120,Y_)],gap=.9),
M("Not quite. The Danish energy firm OK says twenty twenty-six was Denmark's second most expensive year for electricity on record. Only twenty twenty-two was worse.",(9.3,56.1,900),(9.3,56.1,700),year='2026'),
M("OK, by the way, isn't a government body. It's a customer-owned energy cooperative that publishes an annual review of the year's power prices, and most of the twenty twenty-six figures in this video trace back to that report.",(9.3,56.1,900),(9.3,56.1,700)),
M("A country drowning in its own wind power, in one of its priciest years ever. That contradiction is what this video is actually about. And the short answer is: timing.",(9.3,56.1,900),(9.3,56.1,700)),
M("And this problem is only going to grow. Denmark's own energy outlook expects renewables to cover all of the country's electricity use by around twenty twenty-eight, two years ahead of its official target.",(9.3,56.1,900),(9.3,56.1,700),year='TARGET: 2030'),
# ---- background
M("Quick bit of background. Wind and solar now cover roughly half of Denmark's electricity, some hours far more. Brilliant for the climate. But it creates a scheduling problem.",(9.3,56.1,900),(9.3,56.1,700)),
M("A gas plant ramps up exactly when you need it. Wind doesn't take requests. It blows when it blows. So some hours bring far too much clean power, and others, not nearly enough.",(9.3,56.1,900),(9.3,56.1,700)),
PR(top='WHEN WIND OUTRUNS DEMAND',dur=6,zero=.55,amp=.3,freq=2.2,text="Here's roughly what that looks like. When wind and sun push well past what the country can use or export, the wholesale price slides toward zero, and sometimes keeps going."),
PR(top='AND WHEN THE WIND DROPS',dur=5,zero=.5,amp=.32,freq=1.4,labels=False,text="Then, when the wind drops and the sun sets at the same time, a stretch Danes call dunkelflaute, dark doldrums, the price can spike hard the other way."),
SL("Flood. Then drought.",[("TOO MUCH POWER.",100,W_),("THEN TOO LITTLE.",110,Y_)],gap=.9),
# ---- 2026 numbers
M("So look at twenty twenty-six's actual numbers. In western Denmark, the area around Jutland, the wholesale price sat at zero or below for two hundred and twenty-five hours all year.",(8.5,56.2,800),(8.5,56.2,600),marks=[(STRUER[0],STRUER[1]-0.3,'ffd23f',1.0,'WESTERN DENMARK')],year='2026'),
B("That's actually a steep drop from the year before. Western Denmark had five hundred and twenty-one such hours in twenty twenty-five. Eastern Denmark fell too, from two hundred and eighty-nine hours down to a hundred and eleven.","HOURS AT ZERO OR BELOW (WEST DENMARK)",[("2025",521,C_),("2026",225,BL)],unit='hrs',fmt='{:,.0f}',max=600,bot="source: OK, reported by the Copenhagen Post"),
M("That's odd. Renewable output hit records in twenty twenty-six, including that hour at a hundred and eighty-four percent. You'd expect more negative-price hours, not fewer. So something else soaked up the surplus.",(9.3,56.1,900),(9.3,56.1,700)),
M("Part of it is simple weather: the expensive stretches late in the year, when wind and sun both dropped, were severe enough to drag the yearly average up, even with the records earlier on.",(9.3,56.1,900),(9.3,56.1,700)),
M("Quick caveat on those hour-counts. Different trackers measure this differently: some average each hour, others now track Denmark's newer fifteen-minute price windows, and totals shift depending on which method you use. The direction, though, is the same everywhere we looked.",(9.3,56.1,900),(9.3,56.1,700)),
SL("But there's another reason.",[("BUT THERE'S",100,W_),("ANOTHER",100,W_),("REASON.",130,Y_)],gap=.9),
# ---- batteries intro
M("Through twenty twenty-six, Danish developers quietly built a lot of grid-scale batteries. Big, shipping-container-sized units that store electricity and release it later. They don't generate power. They move it through time.",(9.3,56.1,900),(9.3,56.1,700)),
BA(top='HOW A GRID BATTERY MAKES MONEY',mode='charge',dur=5,lvl0=.12,lvl1=.85,bot='buys low, even negative, many times a day',text="The idea is simple. When the price is low, sometimes negative, the battery buys power and charges up."),
BA(top='HOW A GRID BATTERY MAKES MONEY',mode='discharge',dur=5,lvl0=.85,lvl1=.2,bot='the same unit can cycle more than once a day',text="Hours later, when the wind drops and the price climbs, it discharges and sells that same power back, at a profit."),
M("Batteries sell a second thing too: speed. The grid operator Energinet needs split-second backup to hold the grid's frequency steady, and batteries react almost instantly. That's a second income stream, on top of buying low and selling high.",(9.3,56.1,900),(9.3,56.1,700)),
M("Energinet actually runs named markets for exactly this: FCR for frequency response, and aFRR for slower backup. Batteries can bid into several of these at once, stacking small payments instead of relying on one single trade.",(9.3,56.1,900),(9.3,56.1,700)),
# ---- buildout numbers
N("So how much actually got built? The analysts at Modo Energy count about two hundred and eighty-six megawatts of new grid battery capacity, across twenty-nine sites, in the year to December twenty twenty-six.","NEW BATTERY CAPACITY, 2026",286,'{:,.0f} MW',"across 29 sites, per Modo Energy",col=GR,dur=2.2),
M("To put that in perspective, it's roughly thirty average-sized projects, built in a single year, in a country of under six million people. Two years ago, several of these developers barely had a Danish battery business at all.",(9.3,56.1,900),(9.3,56.1,700)),
M("And the pipeline keeps growing. Modo's own estimate points to roughly one point nine gigawatts of battery capacity in Denmark by twenty thirty, nearly seven times today's total, if the forecast holds.",(9.3,56.1,900),(9.3,56.1,700),year='FORECAST: 2030'),
N("Treat that as an early estimate, not a promise.","FORECAST BY 2030",1.9,'{:,.1f} GW',"Modo Energy projection, not government policy",col=BL,dur=1.8),
# ---- projects: Bornholm / Hasle
M("The first big one actually arrived earlier, on the island of Bornholm, in the Baltic. The utility EWII switched on a thirty megawatt, roughly forty-two megawatt-hour battery near the town of Hasle.",(HASLE[0],HASLE[1],500),(HASLE[0],HASLE[1],380),marks=[(HASLE[0],HASLE[1],'ffd23f',1.0,'HASLE, BORNHOLM')],year='2024'),
M("It does double duty. Bornholm leans on a single undersea cable to Sweden for backup power; if that cable ever trips, the battery can help hold the island's lights on while other backup kicks in.",(BORN[0],BORN[1],700),(BORN[0],BORN[1],520),marks=[(BORN[0],BORN[1],'5fd38d',1.0,'BORNHOLM'),(13.0,55.6,'2a4f86',1.8,'SWEDEN CABLE')]),
M("EWII itself is a multi-utility firm: it already runs parts of Bornholm's and southern Jutland's power, heat and fibre networks, so the battery slotted into infrastructure the company was managing anyway.",(9.3,56.1,900),(9.3,56.1,700)),
# ---- projects: Jutland cluster
M("Jutland is where the real scale-up happened in twenty twenty-six. BattMan Energy and the French utility EDF Power Solutions finished financing four batteries there, worth a hundred and seventy-eight megawatts combined.",(8.8,56.3,700),(8.8,56.3,530),marks=[(STRUER[0],STRUER[1],'ffd23f',1.0,'WESTERN JUTLAND'),(VIBORG[0],VIBORG[1],'ffd23f',1.8,'')],year='DEC 2026'),
B("Two of those sites, Struer and Loldrup, are sixty megawatts each, with close to two hundred megawatt-hours of storage apiece. Big enough to matter to the whole regional grid, not just one solar park.","BATTMAN / EDF PROJECTS (MW)",[("Struer",60,BL),("Loldrup",60,Y_)],unit='MW',fmt='{:,.0f}',max=80,bot="roughly 196 MWh of storage at each site"),
M("The renewables developer European Energy has been just as busy, bringing a hundred and sixty-seven megawatts of battery storage online since the start of twenty twenty-six, including a thirty-one megawatt unit beside its Holmen Two solar park.",(9.3,56.1,900),(9.3,56.1,700)),
M("Near Viborg, the investor Infranode is building a sixty megawatt battery at Vandel, while a fifty megawatt, two hundred megawatt-hour project at Kvosted is getting financing help from the Nordic Investment Bank.",(VIBORG[0],VIBORG[1],500),(VIBORG[0],VIBORG[1],380),marks=[(VANDEL[0],VANDEL[1],'5fd38d',1.0,'VANDEL'),(VIBORG[0],VIBORG[1],'5fd38d',1.8,'KVOSTED')]),
M("And Eurowind Energy is pairing a big battery with one of its own hybrid wind-and-solar plants, aiming to store power on site instead of paying to curtail it when the grid's already full.",(9.3,56.1,900),(9.3,56.1,700)),
M("Do the arithmetic on those megawatt-hour figures, and most of these new batteries store roughly three to four hours of their own output. Enough to bridge a typical evening price spike. Not enough for a multi-day calm spell.",(9.3,56.1,900),(9.3,56.1,700)),
M("Batteries aren't the only flexibility Denmark's betting on, either. Smart EV charging and industrial users who can shift their power use to cheaper hours are part of the same puzzle, just less visible than a battery in a field.",(9.3,56.1,900),(9.3,56.1,700)),
N("Add it up, and one developer alone, Copenhagen Energy, says its Danish battery pipeline now tops two point six gigawatts. Most of that isn't built yet, but the ambition is enormous.","ONE COMPANY'S PIPELINE",2.6,'{:,.1f} GW',"Copenhagen Energy, announced pipeline, not yet built",col=C_,dur=2.0),
('timeline',dict(ev=[("2024","HASLE BATTERY",W_),("2026","JUTLAND BOOM",BL),("2026","286 MW ADDED",GR),("2030","1.9 GW? (EST.)",Y_)],gap=1.8),"So here's the shape of it. Bornholm got its battery in twenty twenty-four. Jutland's big build-out landed in twenty twenty-six, adding those two hundred and eighty-six megawatts. Twenty thirty is still just an estimate."),
# ---- is it working / risks
SL("Is this actually working?",[("IS THIS",100,W_),("ACTUALLY",100,W_),("WORKING?",130,Y_)],gap=.9),
M("It's tempting to draw a straight line: batteries went up, negative-price hours went down, job done. Be careful with that. Correlation isn't proof, and plenty of other things moved in twenty twenty-six too.",(9.3,56.1,900),(9.3,56.1,700)),
M("Grid reinforcements, new interconnectors, and demand itself all shift these numbers. Nobody's published a study that isolates batteries alone for Denmark's twenty twenty-six grid, at least not one we could find.",(9.3,56.1,900),(9.3,56.1,700)),
M("There's a real risk called cannibalization, too. The whole battery business model depends on prices swinging low, then high. If enough batteries chase that same swing, they flatten it, and shrink their own future profits.",(9.3,56.1,900),(9.3,56.1,700)),
M("That risk falls on the developers and their lenders, not directly on your power bill. But if the swings shrink too far, some of these projects could quietly stop making financial sense, long before twenty thirty.",(9.3,56.1,900),(9.3,56.1,700)),
M("Worth remembering, too: wind farms that still get the older, guaranteed subsidy rate barely notice a negative hour. It's newer, market-exposed farms, and batteries sitting between buyer and seller, that actually feel these price swings.",(9.3,56.1,900),(9.3,56.1,700)),
M("There are plainer risks as well. Lithium battery fires are rare but serious, and some projects have faced local pushback over noise, land use or fire planning before a single cell was installed.",(9.3,56.1,900),(9.3,56.1,700)),
M("And batteries, even at gigawatt scale, store hours of power, not days. A multi-day dunkelflaute, the kind that hit late in twenty twenty-six, needs other answers too: imports, gas backup, or demand that can simply wait.",(9.3,56.1,900),(9.3,56.1,700)),
M("There's a grid bottleneck to watch as well. Energinet, the operator, has a long queue of wind, solar and battery projects all waiting for a connection point, and that queue can slow down even well-financed plans.",(9.3,56.1,900),(9.3,56.1,700)),
M("Denmark isn't doing any of this in isolation. Grid batteries are booming across Europe and the US for basically the same reason: more wind and solar on a grid means more hours where supply and demand badly mismatch.",(9.3,56.1,900),(9.3,56.1,700)),
# ---- big picture
SL("Denmark keeps doing this.",[("DENMARK",110,W_),("KEEPS DOING",100,W_),("THIS.",130,Y_)],gap=.9),
M("It built the world's first offshore wind farm back in nineteen ninety-one. It rebuilt its wind auctions around guaranteed prices after a failed tender, something we covered in an earlier video. Now it's racing to tame the wind surplus it created.",(9.3,56.1,900),(9.3,56.1,700),year='1991 -> 2026'),
M("None of this is charity. Every battery on this list is a commercial bet, by private developers and foreign utilities, that Danish price swings are big and frequent enough to turn a profit. If they're wrong, some projects simply won't get finished.",(9.3,56.1,900),(9.3,56.1,700)),
M("Notice, too, who's actually paying for this build-out. It's not mostly the Danish state. It's French, Swedish and Danish private investors and utilities, betting their own capital on a Danish problem that Danish wind created in the first place.",(9.3,56.1,900),(9.3,56.1,700)),
M("But if enough of them are right, Denmark ends up with something genuinely useful: a grid that can soak up its own wind surplus instead of wasting it, and that's a little steadier the next time the wind just stops.",(9.3,56.1,900),(9.3,56.1,700)),
M("It's also a useful story for anyone else building a wind-heavy grid. The lesson isn't just build more turbines. It's that turbines eventually need somewhere for their power to go when nobody's ready to use it yet.",(9.3,56.1,900),(9.3,56.1,700)),
M("Storage, in other words, isn't a footnote to the wind story. For a grid this far along, it's becoming the main event, arguably as important now as the turbines themselves were twenty years ago.",(9.3,56.1,900),(9.3,56.1,700)),
# ---- close
M("A quick honesty check. That twenty thirty forecast comes from market analysts, not government policy, and it could easily be wrong in either direction. We've tried to flag the figures that rest on a single source as we went.",(9.3,56.1,900),(9.3,56.1,700)),
M("This isn't investment advice, and we're not predicting where power prices go next. We're just watching a genuinely interesting engineering race, as it happens, one battery at a time.",(9.3,56.1,900),(9.3,56.1,700)),
M("So here's the question to leave you with. Can Denmark build flexibility fast enough to keep up with the wind and solar power it's already built? Let us know what you think in the comments.",(9.3,56.1,900),(9.3,56.1,700)),
('flag',dict(t1="DENMARK'S BATTERY RACE",t2="THANKS FOR WATCHING"),"That's the story of Denmark's scramble to store its own wind power. Thanks for watching."),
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
    A=dict(P,v1=m); B2=_shift(dict(P,v0=m),tA)
    B2['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B2,b)]
S=[x for it in S for x in _split(it)]

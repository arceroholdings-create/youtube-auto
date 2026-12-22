import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import greensandeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Germany':('2a4f86',.3),'Netherlands':('2a4f86',.3),'Belgium':('2a4f86',.3),'Norway':('2a4f86',.3),'Sweden':('2a4f86',.3),'United Kingdom':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def L(text,top,bands,**kw): return ('layers',dict(top=top,bands=bands,**kw),text)
ESB=(8.45,55.47); NINI=(5.32,56.64); ANTW=(4.4,51.22); CPH=(12.57,55.68); MALMO=(13.0,55.6)
WIDE=(6.5,55.3,1000); MED=(6.0,56.0,480); CLOSE=(5.3,56.5,200); EUR=(6.5,53.0,1500); DKMED=(8.0,55.3,650)
NBAND=[('NORTH SEA, 60-90 M OF WATER',120,'12304d'),('SEABED AND SEALING CAP ROCK, ~1,700 M',220,'3a2f28'),('POROUS SANDSTONE, ONCE FULL OF OIL',160,'caa46a')]
S=[
# ---- hook
M("Somewhere under the North Sea there's an old oil field that's basically run dry. The oil is mostly gone. But this year, Denmark started pumping something else back in, on purpose, forever.",WIDE,MED,marks=[(NINI[0],NINI[1],'ffd23f',1.5,'NINI WEST')],year='LATE 2026'),
SL("Denmark is burying carbon dioxide at sea.",[("BURYING CO2",130,C_),("AT SEA.",150,W_)],gap=.9),
M("It's called Project Greensand, and it just became the European Union's first full-scale site built to permanently store carbon dioxide under the seabed. At least, that's how the companies behind it describe it.",MED,CLOSE,marks=[(NINI[0],NINI[1],'ffd23f',1.5,'NINI WEST')]),
M("The idea sounds almost too simple. Take carbon dioxide that would otherwise drift into the atmosphere, squeeze it into a liquid, and pump it back into rock it effectively came out of millions of years ago.",CLOSE,MED),
M("Today we'll look at how that actually works, how far Denmark has already pushed it, and where the real open questions still are.",MED,WIDE),
M("Denmark has been pulling oil and gas out of this same stretch of the North Sea since the early nineteen seventies, through a long-running consortium of state and private partners. Now a piece of that same infrastructure is being turned around, to put carbon back in instead of taking fossil fuel out.",WIDE,DKMED,year='SINCE THE 1970s'),
# ---- the field
SL("First, a bit of background on the field itself.",[("THE FIELD",100,GREY_),("ITSELF.",130,W_)],gap=.9),
M("Nini West sits roughly two hundred fifty kilometres off the Danish coast, out past Esbjerg, in the Danish part of the North Sea.",DKMED,MED,marks=[(ESB[0],ESB[1],'ffd23f',1.0,'ESBJERG'),(NINI[0],NINI[1],'5fd38d',1.5,'NINI WEST')]),
M("It's a small platform, pumping crude oil since the early two thousands. Like a lot of North Sea fields, that oil has been running low for years.",MED,CLOSE),
L("Here's the twist that makes this work at all.","WHY AN OLD OIL FIELD WORKS SO WELL",NBAND,depth="1,800 METRES BENEATH THE SEABED",depth_col=Y_,bubbles=4,bot="the same trap that held oil for millions of years"),
M("The same layer of rock that held oil in place for millions of years, sealed under a solid cap of impermeable rock, can hold carbon dioxide in place too.",CLOSE,MED),
M("The geology was already mapped in detail by decades of oil drilling. There's a web of existing wells to reuse, and a field running out of oil doesn't need much more pumped out of it anyway.",MED,DKMED),
M("Denmark isn't new to storing gas underground either. Onshore, at a site called Stenlille, Danish utilities have stored natural gas in similar porous rock for decades, to even out swings in winter demand. Greensand borrows that same basic idea, just offshore, and with carbon dioxide instead of methane.",DKMED,MED),
# ---- pilot
SL("But Denmark didn't start big. It started small, and from abroad.",[("A SMALL START,",90,GREY_),("FROM ABROAD.",130,W_)],gap=.9),
M("In March twenty twenty-three, the first ever shipment of captured carbon dioxide for this project arrived from Antwerp, in Belgium, and was pumped straight down into Nini.",EUR,MED,marks=[(ANTW[0],ANTW[1],'ffd23f',1.0,'ANTWERP'),(NINI[0],NINI[1],'5fd38d',1.5,'')],year='MAR 2023'),
N("It was a modest amount, just enough to prove that storing CO2 under the seabed actually worked at real pressure, not only on paper.","FIRST CO2 EVER INJECTED HERE",15000,'{:,.0f} tonnes',"shipped in from an industrial site in Belgium, as a trial",col=G_,dur=2.4),
M("The companies involved called it a world first: carbon dioxide moved across a national border specifically to bury it at sea. That's a bigger deal than it sounds.",CLOSE,MED),
M("It's worth treating a company's own 'world first' claim with a little caution, since they have an obvious incentive to make it. But independent reporting on this cross-border shipment, and the agreement behind it, does line up with what the companies said.",MED,CLOSE),
M("International rules, under something called the London Protocol, generally ban exactly that: shipping CO2 across borders to store it offshore. Belgium and Denmark had to sign their own special bilateral agreement just to allow this one pilot.",MED,EUR,year='LONDON PROTOCOL'),
M("So this pilot wasn't only testing geology. It was quietly testing the politics and the paperwork of an entirely new kind of international trade, in captured carbon instead of oil or gas.",EUR,WIDE),
# ---- scaling up
SL("That was the test run. Then came the real thing.",[("TEST RUN:",90,GREY_),("DONE.",110,W_),("NOW, THE REAL THING.",110,Y_)],gap=.9),
M("In December twenty twenty-five, the Danish Energy Agency issued the country's first full-scale permit for offshore CO2 storage, covering Nini West specifically, not just a pilot.",MED,DKMED,year='DEC 2025'),
M("On the eighteenth of September twenty twenty-six, Denmark's King Frederik the Tenth formally opened commercial operations, at a ceremony at the Port of Esbjerg.",DKMED,(8.45,55.47,250),marks=[(ESB[0],ESB[1],'ffd23f',1.5,'ESBJERG')],year='18 SEP 2026'),
M("That's where tonight's story really starts: an actual working industrial site, not just a plan on paper anymore.",(8.45,55.47,250),MED),
N("To start, the site is rated to take in this much carbon dioxide a year, pumped straight down into the old reservoir.","FIRST-PHASE CAPACITY",400000,'up to {:,.0f} t/yr',"roughly comparable to a mid-sized factory's yearly emissions",col=BL,dur=2.6),
M("Five days after the opening, the first batch of so-called biogenic CO2 went in, carbon captured from a Danish bioenergy plant rather than from burning fossil fuel.",MED,CLOSE,year='23 SEP 2026'),
M("That distinction matters for the climate math. Capturing CO2 from burning biomass, then burying it, can count as actually pulling carbon out of the air, not merely avoiding new emissions.",CLOSE,MED),
# ---- logistics
SL("So how does the CO2 actually get out there?",[("HOW DOES IT",90,GREY_),("GET OUT THERE?",120,W_)],gap=.9),
M("It starts on land, at Danish plants that burn biomass or biogas for energy. Their exhaust gets captured, cleaned up, and chilled into a liquid, far denser than the gas it started as.",MED,CLOSE),
M("Trucks carry that liquefied CO2 to a new terminal built at the Port of Esbjerg, where it waits in storage tanks until a ship is ready to load.",CLOSE,(8.45,55.47,220),marks=[(ESB[0],ESB[1],'ffd23f',1.5,'ESBJERG TERMINAL')]),
M("That ship is called Carbon Destroyer One, billed as the EU's first purpose-built carbon dioxide carrier. Its only job is hauling liquid CO2 out to the platform.",(8.45,55.47,220),MED,year='CARBON DESTROYER 1'),
M("From Esbjerg it's roughly a two hundred fifty kilometre voyage out into open water, to the small platform standing over Nini West.",MED,CLOSE,marks=[(ESB[0],ESB[1],'ffd23f',1.0,''),(NINI[0],NINI[1],'5fd38d',1.5,'')]),
L("Once it arrives, it goes straight down, through rock, not through the air.","THEN IT GOES STRAIGHT DOWN",NBAND,depth="~1,800 M THROUGH AN OLD OIL WELL",depth_col=BL,bubbles=6,bot="into the same sandstone that used to hold Nini's oil"),
M("Engineers then watch the reservoir with seismic surveys and pressure sensors, checking that the CO2 is spreading the way their models predict, and staying exactly where it's supposed to.",CLOSE,MED),
M("That monitoring doesn't stop after one survey. Sensors threaded down the wells keep tracking pressure and temperature, and later seismic surveys get compared against the earlier ones, to see whether the underground CO2 plume is still behaving the way the models expected.",MED,CLOSE),
M("Denmark's own energy regulator is meant to oversee all of this, requiring monitoring reports from the operator and holding it liable if stored CO2 ever does leak back out.",CLOSE,MED),
# ---- money and partners
SL("None of this is cheap, or built alone.",[("NOT CHEAP.",110,W_),("NOT ALONE.",120,Y_)],gap=.9),
M("The commercial project is led by INEOS Energy, together with Harbour Energy and Denmark's own state-owned North Sea Fund, Nordsøfonden. Wintershall Dea was also a partner back in the early pilot phase.",DKMED,WIDE),
M("The European Union has backed it too, with tens of millions of euros in grants, under a programme that classes Greensand as a strategic carbon-storage project for the whole bloc.",WIDE,DKMED,year='EU FUNDING'),
M("That EU interest fits a bigger pattern. Brussels wants a functioning carbon-storage industry across Europe, and Denmark's North Sea rock, mapped out over decades of oil drilling, is one of the more promising places to build it.",DKMED,WIDE),
M("There's already at least one paying customer lined up. In twenty twenty-five, the Swedish energy company Öresundskraft agreed to send around two hundred ten thousand tonnes of CO2 a year to Greensand.",WIDE,(10.5,55.6,700),marks=[(MALMO[0],MALMO[1],'ffd23f',1.0,'SWEDEN')],year='ÖRESUNDSKRAFT DEAL'),
M("That's the emerging business model. Companies capturing carbon, whether from biomass plants or factories, pay Greensand to take it off their hands and bury it for good.",(10.5,55.6,700),DKMED),
M("Customers like Öresundskraft are partly chasing targets under European Union carbon rules, where permanently storing CO2 can earn credits that are harder to get any other way, especially for emissions that are genuinely tricky to eliminate at the source.",DKMED,WIDE,year='EU CARBON RULES'),
# ---- scale ambition
B("Today's rated capacity is a fraction of what the partners are talking about for the end of the decade.","HOW BIG COULD THIS GET? (MILLION TONNES/YR)",[("First phase, now",0.4,BL),("Stated target, 2030",8,G_)],unit='Mt/yr',fmt='{:.1f}',max=8.5,bot="Greensand's own published ambition, not all of it under contract yet"),
M("The partners have talked about scaling Greensand up toward eight million tonnes of CO2 injected every year by twenty thirty, spread across a wider stretch of old North Sea oil fields.",DKMED,MED,year='TARGET: 2030'),
M("Reaching anywhere near that number would mean more wells, more platforms, and probably more fields beyond Nini West alone, inside the wider licence area the partners already hold.",MED,DKMED),
M("Even hitting the low end of that range would still make Greensand one of the larger carbon storage operations anywhere in Europe, not just in Denmark.",DKMED,WIDE),
N("For comparison, Denmark's entire economy produces roughly this much greenhouse gas in a typical year, depending on exactly what's counted in the total.","DENMARK'S OWN ANNUAL EMISSIONS",36.8,'~{:.0f} Mt/yr',"official Danish figure for all greenhouse gases, not just CO2",col=C_,dur=2.8,size=150),
M("So, at full scale, one project could in theory offset a real slice of that. But today's four hundred thousand tonnes is still a small opening phase, not the finished picture.",MED,CLOSE),
M("Carbon storage is also only one piece of Denmark's bigger climate plan, alongside offshore wind and green hydrogen, under a national law that commits the country to cutting its own emissions seventy percent by twenty thirty, compared with nineteen ninety.",CLOSE,MED,year='70% BY 2030'),
# ---- risks
SL("So what could still go wrong, or go badly?",[("WHAT COULD",90,GREY_),("GO WRONG?",120,C_)],gap=.9),
M("First, the obvious physical worry: could buried CO2 leak back out, through an old well, a crack in the cap rock, or slowly over centuries nobody's watching closely enough?",CLOSE,MED),
M("Engineers point to the oil itself as their answer. The same seal held hydrocarbons in place for tens of millions of years, which is a fairly long track record for a cap rock.",MED,CLOSE),
M("Second, there's a harder question about what carbon capture is actually for. Critics argue that burying CO2 can let polluters, especially in oil and gas, keep operating a bit longer than they otherwise would.",CLOSE,MED),
M("Supporters counter that some emissions, like those from cement, waste incineration, or biomass power plants, are genuinely hard to eliminate outright, and burying them beats not dealing with them at all.",MED,CLOSE),
M("Third, there's plain execution risk. Commercial start came a few months later than the original target, which isn't unusual for a first-of-its-kind project, but scaling to millions of tonnes is a different challenge than one test shipment.",CLOSE,MED),
M("And fourth, the economics still lean on carbon prices and government support staying favourable long enough to pay back decades of investment in ships, terminals, and platforms.",MED,DKMED),
# ---- timeline and close
('timeline',dict(ev=[("2023","TEST INJECTION",W_),("DEC 2025","FULL-SCALE PERMIT",C_),("SEP 2026","COMMERCIAL LAUNCH",BL),("2030","SCALE-UP GOAL",G_)],gap=1.5),"Here's the shape of it so far. The first test injection came in twenty twenty-three. The full storage permit followed in December twenty twenty-five. Commercial operations began in September twenty twenty-six. And the target for real scale is twenty thirty."),
M("None of this makes carbon capture a substitute for simply burning less fossil fuel in the first place. Almost nobody serious claims that it is.",DKMED,WIDE),
SL("It's one tool, not a fix for everything.",[("ONE TOOL.",110,W_),("NOT A FIX",100,W_),("FOR EVERYTHING.",110,Y_)],gap=.9),
M("What Greensand actually proves so far is narrower, and still useful: an old North Sea oil field can be turned into working, commercial carbon storage, not just a lab experiment.",WIDE,MED),
M("Whether that scales cleanly to eight million tonnes a year, with enough paying customers and the economics holding up, is still an open question, not a settled fact.",MED,CLOSE),
M("What to actually watch for: whether Greensand signs up more customers beyond Öresundskraft, whether the next expansion phase gets its permit on schedule, and whether independent monitoring data on the buried CO2 gets published.",CLOSE,MED,year='WATCH FOR'),
M("Ten years from now, Nini West might be remembered as a footnote, or as the place where carbon storage in Europe actually started working at scale. Right now, honestly, both outcomes are still on the table.",MED,WIDE),
M("What do you think? Is turning old oil fields into carbon graveyards a genuine climate tool, or mostly a way to keep the oil and gas industry comfortable a little longer? Let us know in the comments.",MED,WIDE),
('flag',dict(t1="DENMARK'S FIRST CO2 STORAGE SITE",t2="THANKS FOR WATCHING"),"That's where Project Greensand stands today. Thanks for watching."),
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

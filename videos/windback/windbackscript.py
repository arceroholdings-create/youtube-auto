import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import windeng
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
DKV=(10.3,56.0,760); CPH=(12.57,55.68)
HVIDE=(8.13,56.0); HESSELO=(11.72,56.2); BORN=(14.9,55.1); ESB=(8.45,55.47); THOR=(7.7,56.33); NSI=(6.3,56.3); VIND=(11.13,54.97); HORNS=(7.85,55.5)
S=[
# ---- hook
M("December twenty twenty-four. Denmark opens an auction for new offshore wind farms in the North Sea. The country has done this for decades. Everyone expects a crowd of bidders. And then the deadline passes.",(8,56,700),(8,56,520),marks=[(HVIDE[0],HVIDE[1],'ffd23f',1.0,'NORTH SEA')],year='DEC 2024'),
SL("Not a single bid.",[("ZERO",170,C_),("BIDS.",170,W_)],gap=.9),
M("Not one company puts in an offer. The world's most experienced offshore wind country, and the auction comes back empty. So what went wrong? And how did Denmark turn it around in under two years?",(10.3,56,1200),(10.3,56,900)),
M("Here's the short version. In August twenty twenty-six, Denmark awarded two new offshore wind farms, to Vattenfall, at prices that were guaranteed by the state. Today we'll look at how that happened, what it costs, and what could still go wrong.",(10.3,56,900),(10.3,56,700),marks=[(HVIDE[0],HVIDE[1],'ffd23f',1.0,''),(HESSELO[0],HESSELO[1],'5fd38d',1.5,'')],year='AUG 2026'),
SL("The comeback of Danish offshore wind.",[("DENMARK'S",100,W_),("OFFSHORE WIND",110,BL),("COMEBACK",140,Y_)],gap=.9),
# ---- pioneer
M("First, a bit of background. Denmark built the world's first offshore wind farm back in nineteen ninety-one, at Vindeby, just off the island of Lolland. Eleven small turbines. By today's standards, they were tiny.",(11.13,54.97,420),(11.13,54.97,300),marks=[(VIND[0],VIND[1],'ffd23f',1.0,'VINDEBY')],year='1991'),
M("Eleven years later came Horns Rev, off the west coast of Jutland. Eighty turbines, in the open North Sea. It was one of the biggest offshore wind farms in the world at that time.",(7.9,55.5,420),(7.9,55.5,300),marks=[(HORNS[0],HORNS[1],'ffd23f',1.0,'HORNS REV')],year='2002'),
M("Those projects built an industry. Danish companies learned to make turbines, to lay cables, to install giant machines at sea. And that know-how went global. Many of the offshore wind farms you see today use ideas first tried here.",(10.3,56,1100),(10.3,56,800),year='TODAY'),
SL("Wind is a big part of Denmark's power.",[("WIND POWER",100,W_),("COVERS ROUGHLY",100,W_),("HALF OF POWER",110,BL)],gap=.9,sub="rough figure, recent years - check Energinet for exact data"),
M("So you'd think the next steps would be easy. Build more. Build bigger. And in twenty-twenty, the Danish parliament set out a really bold plan: two energy islands, hubs that would collect power from huge wind farms at sea.",(10.3,56,1000),(10.3,56,780),marks=[(NSI[0],NSI[1],'ffd23f',1.0,'NORTH SEA'),(BORN[0],BORN[1],'ffd23f',1.0,'BORNHOLM')],year='2020'),
M("One island would sit in the North Sea, roughly a hundred kilometres off the coast of Jutland. The other would be Bornholm, out in the Baltic. Together, they were meant to link Danish wind to Denmark and to its neighbours.",(10.3,56,1200),(10.3,56,950),marks=[(NSI[0],NSI[1],'ffd23f',1.0,'NORTH SEA ISLAND'),(BORN[0],BORN[1],'ffd23f',1.0,'BORNHOLM')]),
# ---- auction fails
M("But the plan had a catch. Big wind farms need big investments, and the investors need to know what price they'll get for their power twenty years from now. That's a very long time to guess.",(10.3,56,1000),(10.3,56,800)),
M("In the old auction, there was no state support and no price protection at all. And there was something else. Bidders could offer to pay the state money for the right to build. Reports call that uncapped negative bidding.",(10.3,56,1000),(10.3,56,800)),
SL("No safety net. Unlimited risk.",[("NO PRICE SAFETY NET",80,W_),("+ PAY THE STATE",80,C_),("= NO BIDDERS",100,Y_)],gap=1.0),
M("Put yourself in a developer's shoes. Costs for steel, cables and ships have gone up. Interest rates are higher than before. And you'd be asked to take all of the price risk, and maybe pay for the privilege too. A lot of companies simply said no.",(10.3,56,1000),(10.3,56,800)),
M("That's the day Denmark learned an important lesson. An auction works only when the people bidding can actually build something that makes money. A good idea isn't enough. The numbers have to work.",(10.3,56,1000),(10.3,56,800)),
# ---- the fix
M("So the government went back to the drawing board. In May twenty twenty-five, a broad group of parties agreed to try again. This time, with a different kind of deal on the table.",(10.3,56,1000),(10.3,56,700),year='MAY 2025'),
SL("The new tool: a CfD.",[("THE NEW TOOL:",90,GREY_),("A CONTRACT",100,W_),("FOR DIFFERENCE",100,Y_)],gap=.9),
('cfd',dict(strike=.5,dur=6),"Here's how a contract for difference works. The winner of the auction gets a fixed price, called the strike price. Think of it as a line drawn in the sand."),
('cfd',dict(strike=.5,dur=3),"Now watch the market price wobble around it. If the market price is lower, the state pays the difference. If the market price is higher, the owner pays the extra back."),
('cfd',dict(strike=.5,dur=2),"So the owner isn't ruined when prices crash, and doesn't get a windfall when prices spike. That's why it's called two-sided. And it lowers the risk enough that banks are willing to lend."),
N("In Denmark's new design, that price is guaranteed for twenty years, counted from the day each wind farm starts operating.","GUARANTEE PERIOD",20,'{:,.0f} years',"from the day each farm is commissioned",col=BL),
M("And the winner isn't picked by a beauty contest. It's the bidder who asks for the lowest guaranteed price per megawatt hour. Lowest price wins. Simple, and easy to compare.",(10.3,56,1000),(10.3,56,800)),
M("The authorities also tweaked the plan again in November twenty twenty-five. The tender now covered three areas, with about two point eight gigawatts in total. The area called Nordsøen Syd got more time, with its deadline moved to autumn twenty twenty-eight.",(8.5,56,500),(9.5,56,700),marks=[(HVIDE[0],HVIDE[1],'ffd23f',1.0,'NORDSØEN MIDT'),(8.2,55.1,'ffd23f',1.8,'NORDSØEN SYD'),(HESSELO[0],HESSELO[1],'5fd38d',2.5,'HESSELØ')],year='NOV 2025'),
M("Hesselø got a small change too. Its minimum size was lowered from a thousand megawatts to eight hundred. That gives bidders a bit more room to design a wind farm that fits the site.",(11.7,56.2,360),(11.7,56.2,260),marks=[(HESSELO[0],HESSELO[1],'5fd38d',1.0,'HESSELØ')]),
M("Hesselø is in the Kattegat, the sea between Denmark and Sweden. It's not the open North Sea, so it sits closer to Zealand and Copenhagen than the sites on the west coast.",(11.7,56.2,500),(11.7,56.2,380),marks=[(HESSELO[0],HESSELO[1],'5fd38d',1.0,'HESSELØ'),(CPH[0],CPH[1],'ffd23f',1.5,'COPENHAGEN')]),
# ---- bid day
M("The first bid deadline was the twentieth of May, twenty twenty-six. This time, the offers came in. Industry groups called it a much-needed success, and bidders were back in Denmark.",(10.3,56,1000),(10.3,56,800),year='20 MAY 2026'),
M("And then, in early August, the result. Vattenfall won both sites, with the lowest bids. The Swedish state-owned energy company is no stranger to Denmark, and it already runs offshore wind farms here.",(10.3,56,900),(10.3,56,700),year='AUG 2026'),
M("The first site is Nordsøen Midt, in the North Sea, about twenty kilometres off the coast near Hvide Sande. It has a minimum capacity of one gigawatt. The grid connection point is around fifty kilometres inland.",(8.3,56.0,360),(8.3,56.0,260),marks=[(HVIDE[0],HVIDE[1],'ffd23f',1.0,''),(7.6,56.0,'5fd38d',1.8,'NORDSØEN MIDT')]),
M("The second is Hesselø, in the Kattegat, with a minimum of eight hundred megawatts. Together, that's at least one point eight gigawatts of new offshore wind for Denmark.",(10.3,56,1000),(10.3,56,800),marks=[(7.7,56.0,'5fd38d',1.0,'NORDSØEN MIDT: 1 GW+'),(HESSELO[0],HESSELO[1],'5fd38d',1.5,'HESSELØ: 0.8 GW+')]),
N("Together, the two sites add at least one point eight gigawatts.","NEW CAPACITY AWARDED",1.8,'{:,.1f} GW',"Nordsøen Midt plus Hesselø",col=GR,dur=1.0),
B("And the prices? Nordsøen Midt will get five hundred and four kroner per megawatt hour. Hesselø will get five hundred and forty-two. Those are the strike prices, guaranteed for twenty years.","STRIKE PRICES (DKK PER MWh)",[("Nordsøen Midt",504,BL),("Hesselø",542,Y_)],unit='DKK',fmt='{:,.0f}',max=600,bot="two-sided CfD, 20 years from commissioning"),
M("Five hundred and four kroner per megawatt hour is about fifty øre per kilowatt hour, or roughly sixty-seven euros per megawatt hour. Hesselø's price is thirty-eight kroner higher per megawatt hour than Nordsøen Midt.",(10.3,56,1000),(10.3,56,800)),
N("Let's be clear on what that number means.","NORDSØEN MIDT: STRIKE PRICE",50,'{:,.0f} øre/kWh',"not the market price: the price the CfD protects",col=BL,dur=1.0),
M("It's not a price you pay on your power bill. It's the level the contract aims for. If the market pays less, the state tops up. If the market pays more, money flows back to the state.",(10.3,56,1000),(10.3,56,800)),
B("The state also set a ceiling on how much it could pay. For Nordsøen Midt, the net support is capped at about fifteen point seven billion kroner. For Hesselø, about twenty-one point nine billion.","MAXIMUM NET STATE SUPPORT (BILLION DKK)",[("Nordsøen Midt",15.7,BL),("Hesselø",21.9,Y_)],unit='bn',fmt='{:,.1f}',max=25,bot="caps, not forecasts: in many price scenarios the state pays far less"),
M("That's a ceiling, not a forecast. If market prices stay high, the state might pay little, or even get money back. If prices stay low, it could pay up to the cap. That's the trade the country has chosen.",(10.3,56,1000),(10.3,56,800)),
N("The goal is to have both wind farms fully operating by twenty thirty-two.","BOTH FARMS OPERATING BY",2032,'{:.0f}',"according to the tender terms",col=GR,dur=2.5),
M("There's one more detail. The award is subject to formal verification, and the tender needs state aid clearance under European rules. So the story isn't over until the contracts are signed.",(10.3,56,1000),(10.3,56,800),year='CHECKS'),
# ---- context numbers
M("One more project is already underway. Thor, a one gigawatt wind farm off the west coast of Jutland, is under construction, and is expected to start delivering power in twenty twenty-seven.",(7.9,56.3,420),(7.9,56.3,300),marks=[(THOR[0],THOR[1],'5fd38d',1.0,'THOR')],year='2027'),
M("According to the reports, the new awards would lift Denmark's installed offshore wind by about seventy percent compared with today, not counting Thor. That's a real step up.",(10.3,56,1000),(10.3,56,800)),
N("That's roughly the size of the increase.","INCREASE IN OFFSHORE WIND",70,'+{:,.0f} %',"vs. today, not counting Thor (as reported)",col=GR,dur=1.0),
M("Now let's look at what's not in the picture. Nordsøen Syd, the third site, is still waiting. Its bid deadline is in autumn twenty twenty-eight, and no one knows yet how that auction will go.",(8.2,55.5,500),(8.2,55.5,380),marks=[(8.2,55.1,'ffd23f',1.0,'NORDSØEN SYD'),(ESB[0],ESB[1],'ff6a7d',2.0,'ESBJERG')],year='AUTUMN 2028'),
M("WindEurope, the industry group, says Denmark's next offshore auction after this one is planned for twenty twenty-eight. So there's a gap, and a gap makes it harder for suppliers to plan their factories and ships.",(10.3,56,1000),(10.3,56,800)),
# ---- energy islands
SL("And the energy islands?",[("AND THE",100,W_),("ENERGY ISLANDS?",110,Y_)],gap=.9),
M("The North Sea energy island, the big flagship project, has hit trouble. In August twenty twenty-four, the government delayed it by at least three years, because costs had gone up and interest rates were high.",(6.8,56.3,600),(6.8,56.3,450),marks=[(NSI[0],NSI[1],'ff6a7d',1.0,'NORTH SEA ISLAND')],year='AUG 2024'),
N("The island was priced at around two hundred billion kroner, plus close to fifty billion in state funding.","PROJECTED INVESTMENT",200,'{:,.0f} bn DKK',"about 30 bn USD, plus ~50 bn DKK state support",col=C_),
M("Then there's the question of what the island is for. The idea was to link wind farms to several countries. But when the economics change, the grand design has to be rethought, and that takes time.",(10.3,56,1000),(10.3,56,800)),
M("Bornholm, in the Baltic, is further along. On the twenty-sixth of January twenty twenty-six, Denmark and Germany signed an agreement at the North Sea Summit in Hamburg, with Energinet and Germany's 50Hertz as partners.",(12.5,54.9,900),(13.0,54.9,700),marks=[(BORN[0],BORN[1],'ffd23f',1.0,'BORNHOLM'),(12.5,54.2,'5fd38d',1.8,'GERMANY')],year='JAN 2026'),
M("The plan: a link of two gigawatts from Bornholm to Germany, and one point two gigawatts to Zealand. The system will run at five hundred and twenty-five kilovolts, which is a very high voltage for sea cables.",(13.0,54.9,800),(12.6,55.2,700),arrows=[([BORN,(13.5,54.5),(13.6,54.2)],'5fd38d',.5,1.5),([BORN,(13.5,55.4),(12.2,55.6)],'ffd23f',2.2,1.5)],year='525 kV'),
M("Contracts are moving too. The cables go to the Danish company NKT, and Siemens Energy was picked to deliver and build the substations. These are some of the biggest items in the whole system.",(10.3,56,1000),(10.3,56,800)),
M("One report says Bornholm's operation is now targeted for twenty thirty-six, and not twenty thirty, as first planned. It also notes a cost overrun of about one point seven billion kroner on the onshore buildings. Treat that as a reported figure, since I couldn't confirm it with official sources.",(14.9,55.1,700),(14.9,55.1,520),marks=[(BORN[0],BORN[1],'ff6a7d',1.0,'BORNHOLM')],year='2036?'),
('timeline',dict(ev=[("2020","ISLANDS PLAN",W_),("2024","ISLAND DELAYED",C_),("2024","ZERO BIDS",BL),("2026","CfD WINS",GR),("2032","FARMS DUE",Y_)],gap=1.6),"So here's the timeline. The islands were launched in twenty-twenty. The big one was delayed in twenty twenty-four. The auction failed that same year, then worked in twenty twenty-six, with the new farms due by twenty thirty-two."),
# ---- risks
M("So is this a clear success? It's a good sign. But there are real risks, and a fair look should name them. First, the cost. Support is capped, but the cap is billions of kroner, and the final bill depends on future electricity prices.",(10.3,56,1000),(10.3,56,800)),
M("Second, the supply chain. Turbines, cables and installation vessels are in demand all over Europe. If many countries build at the same time, prices and waiting times can go up. That's a risk for the schedule.",(10.3,56,1000),(10.3,56,800)),
M("Third, the grid. Power from the sea has to get to the people using it. That means new cables, new substations and, sometimes, local debates about where to put them. Those can take years.",(10.3,56,1000),(10.3,56,800)),
M("And fourth, nature. The Hesselø tender asked for nature-inclusive design, and bids included blade recycling. Those are good ideas, but they need to be turned into real practice, and checked.",(11.7,56.2,500),(11.7,56.2,380),marks=[(HESSELO[0],HESSELO[1],'5fd38d',1.0,'HESSELØ')]),
SL("Support helps. It isn't free.",[("SUPPORT HELPS.",100,W_),("IT ISN'T FREE.",110,C_)],gap=.9),
M("Let's be honest about the criticism, too. Some people ask why a rich, wind-experienced country needs subsidy at all. The answer from the government, and the industry, is that the risks are too high for the market to carry alone.",(10.3,56,1000),(10.3,56,800)),
M("Others say the CfD model is just the sensible way to share risk. The state takes some of the downside, and also gets some of the upside. Many European countries now use a similar approach for offshore wind.",(10.3,56,1000),(10.3,56,800)),
# ---- what to watch
M("So what should you watch for next? First, whether the contracts are signed and cleared. Without that, the award is only a promise on paper.",(10.3,56,1000),(10.3,56,800),year='NEXT'),
M("Second, what happens with the North Sea island. Will it be rebuilt as a smaller plan, or redesigned from scratch? The answer matters for the cables, the ports and the country's wind ambitions for the thirties.",(6.8,56.3,700),(6.8,56.3,550),marks=[(NSI[0],NSI[1],'ffd23f',1.0,'NORTH SEA ISLAND')]),
M("Third, the Bornholm timeline and its bill. It's an enormous international project, shared with Germany, and any delay or cost change will be a big story.",(13.2,54.9,900),(13.2,54.9,700),marks=[(BORN[0],BORN[1],'ffd23f',1.0,'BORNHOLM')]),
M("And fourth, the next auctions. If Nordsøen Syd attracts good bids in twenty twenty-eight, it would show that the CfD model works more than once.",(8.2,55.3,600),(8.2,55.3,450),marks=[(8.2,55.1,'ffd23f',1.0,'NORDSØEN SYD')],year='2028'),
# ---- lessons
M("What's the big lesson? A country can have the best engineers in the world, and still get an empty auction. Engineering and money have to match. When the rules changed, the bidders came back.",(10.3,56,1000),(10.3,56,800)),
SL("Good rules make good projects.",[("FIX THE RULES,",100,W_),("THE BIDDERS",100,W_),("COME BACK.",120,Y_)],gap=.9),
M("It also shows something about trust. Companies will build for decades only if they can believe the rules won't change in the middle of the game. Denmark just rebuilt some of that trust.",(10.3,56,1000),(10.3,56,800)),
M("Of course, we can't call it a victory yet. No turbine has been installed. No power has flowed. What we have is a successful auction, and a very busy next six years.",(10.3,56,1000),(10.3,56,800),year='2032'),
M("A quick note on sources. The award details and prices come from offshore wind trade press and the industry group WindEurope. Some Bornholm figures come from a single report, so treat them with care. Links are in the description.",(10.3,56,1000),(10.3,56,800)),
M("This isn't investment advice, and we aren't predicting prices. We're just following a big infrastructure story, as it unfolds, with numbers you can check.",(10.3,56,1000),(10.3,56,800)),
M("So here's the question to leave you with. Can Denmark turn a failed auction into a new wave of wind power, and do it at a cost people accept? Let us know what you think in the comments.",(10.3,56,1000),(10.3,56,800)),
('flag',dict(t1="DENMARK'S OFFSHORE WIND COMEBACK",t2="THANKS FOR WATCHING"),"That's the story of Denmark's offshore wind comeback. Thanks for watching."),
('flag',dict(t1="WANT MORE ABOUT DENMARK'S FUTURE?",t2="SUBSCRIBE FOR THE NEXT ONE"),"If you want more about Denmark's future, engineering and technology, subscribe, and see you in the next one."),
]
def conv(prefix,rows,sub=None):
    for i,(k,P,t) in enumerate(S):
        if t.startswith(prefix):
            kw=dict(rows=rows,gap=.8)
            if sub: kw['sub']=sub
            S[i]=('slam',kw,t); return
    raise Exception(prefix)
conv("Put yourself in a developer's shoes",[("COSTS: UP",100,C_),("INTEREST RATES: UP",90,C_),("ALL PRICE RISK: YOURS",90,W_)])
conv("That's the day Denmark learned",[("AN AUCTION NEEDS",90,W_),("BIDDERS WHO CAN",90,W_),("MAKE IT PAY",110,Y_)])
conv("So is this a clear success",[("RISK 1",120,C_),("THE COST",120,W_)],sub="support is capped, but the cap is billions of kroner")
conv("Second, the supply chain",[("RISK 2",120,C_),("SUPPLY CHAIN",110,W_)],sub="turbines, cables, vessels: Europe wants them all")
conv("Third, the grid",[("RISK 3",120,C_),("THE GRID",120,W_)],sub="new cables, new substations, local debates")
conv("Others say the CfD model",[("THE CASE FOR CfDs:",80,GREY_),("SHARE THE RISK,",100,W_),("SHARE THE UPSIDE",100,GR)])
conv("Let's be honest about the criticism",[("THE CRITICS ASK:",80,GREY_),("WHY SUBSIDY",110,W_),("FOR A WIND PIONEER?",90,C_)])
conv("It also shows something about trust",[("INVESTORS NEED",90,W_),("RULES THEY",90,W_),("CAN TRUST",120,Y_)])
conv("Of course, we can't call it a victory",[("NO TURBINE",110,W_),("INSTALLED YET.",110,W_),("NO POWER FLOWING.",90,C_)])
conv("Those projects built an industry",[("A WHOLE INDUSTRY",100,W_),("GREW FROM",100,W_),("THESE PROJECTS",100,Y_)])
conv("It's not a price you pay on your power bill",[("NOT YOUR",100,W_),("POWER BILL.",110,W_),("A CONTRACT TARGET.",90,Y_)])
conv("And the winner isn't picked",[("LOWEST",120,W_),("GUARANTEED PRICE",100,GR),("WINS.",130,Y_)])
conv("This isn't investment advice",[("NOT INVESTMENT",90,W_),("ADVICE.",110,W_),("JUST CHECKABLE NUMBERS.",70,Y_)])

import re
def _shift(P,tA):
    Q=dict(P); 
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
    # best break: sentence end or comma nearest the middle
    best=None
    for i in range(8,len(w)-6):
        if w[i-1][-1] in '.,;:':
            sc=abs(i-len(w)/2)-(3 if w[i-1][-1]=='.' else 0)
            if best is None or sc<best[0]: best=(sc,i)
    i=best[1] if best else len(w)//2
    a,b=' '.join(w[:i]),' '.join(w[i:]); tA=len(w[:i])/3.3
    v0,v1=P['v0'],P['v1']; m=(v0[0]+(v1[0]-v0[0])*.5,v0[1]+(v1[1]-v0[1])*.5,math.sqrt(v0[2]*v1[2]))
    A=dict(P,v1=m); B=_shift(dict(P,v0=m),tA)
    # second part gets a fresh gentle push so it feels like a new beat
    B['v1']=(v1[0],v1[1],v1[2]*0.9)
    return [('map',A,a),('map',B,b)]
import math
S=[x for it in S for x in _split(it)]

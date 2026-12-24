import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import novoriskeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def M(text,v0,v1=None,**kw): return ('map',dict(v0=v0,v1=v1 or v0,**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.4,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def BA(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
def ST(text,top,pts,**kw): return ('stock',dict(top=top,pts=pts,**kw),text)
CPH=(12.57,55.68); KAL=(11.09,55.68); INDY=(-86.16,39.77); NYC=(-74.0,40.71)
DKCLOSE=(11.3,55.75,260); DKWIDE=(10.8,55.9,600); DKMED=(9.5,55.6,1050)
USA=(-85.0,40.0,2300)
S=[
# ---- hook
M("It's the seventeenth of December, just last week. American regulators approve Novo Nordisk's newest weight-loss shot, a drug called Glemway. For Denmark's biggest company, that's rare good news, after a year and a half most people there would rather forget.",DKWIDE,DKCLOSE,marks=[(CPH[0],CPH[1],'ffd23f',1.2,'COPENHAGEN')],year='17 DEC 2026'),
SL("Novo Nordisk isn't just Denmark's biggest company anymore. It's become the engine of the whole Danish economy.",[("DENMARK'S ENGINE",110,Y_),("IS ONE DRUG COMPANY.",100,W_)],gap=.9),
M("So tonight: how one pharmaceutical company got this big, why the last year and a half has been so rough for it, and what that actually means for Denmark's future.",DKCLOSE,DKWIDE),
# ---- peak
N("At its very peak, back in June twenty twenty-four, Novo Nordisk briefly became the single most valuable company in all of Europe.","EUROPE'S MOST VALUABLE COMPANY",615,'${:.0f} BILLION',"Novo Nordisk's approximate market value at its peak, June 2024",col=BL,dur=2.2),
M("That value came almost entirely from two drugs: Ozempic, for diabetes, and Wegovy, for weight loss, both built around the same active ingredient, semaglutide, made largely in one small Danish town, Kalundborg.",DKWIDE,DKMED,marks=[(KAL[0],KAL[1],'5fd38d',1.0,'KALUNDBORG')]),
N("Part of why Wegovy's market got so big: a large twenty twenty-three trial found it also cut the risk of heart attack, stroke, or cardiovascular death by around this much in overweight adults with existing heart disease, not just helping them lose weight.","WEGOVY'S HEART-RISK TRIAL, 2023",20,'~{:.0f}%',"reduction in major cardiovascular events found in Novo Nordisk's SELECT trial, published 2023",col=BL,dur=2.2),
# ---- dependence
N("The International Monetary Fund has tracked just how dependent Denmark became. Novo Nordisk's sales went from roughly one percent of the entire Danish economy in the early nineteen-nineties to about this much by twenty twenty-three.","SHARE OF DENMARK'S GDP, 2023",8.3,'{:.1f}%',"Novo Nordisk's sales as a share of Denmark's GDP in 2023, per IMF analysis",col=G_,dur=2.2),
N("One widely cited analysis from Danske Bank went further, estimating that in a recent year, Novo Nordisk alone accounted for close to half of Denmark's entire economic growth.","SHARE OF DENMARK'S GDP GROWTH",48,'~{:.0f}%',"Novo Nordisk's estimated share of a recent year's Danish GDP growth, per Danske Bank analysis",col=C_,dur=2.2),
SL("Commentators have started calling this Denmark's own 'Nokia moment,' just waiting to happen.",[("A 'NOKIA MOMENT',",100,GREY_),("WAITING TO HAPPEN?",120,W_)],gap=.9),
M("Finland leaned on one company, Nokia, until its phone business collapsed almost overnight. The worry now is whether Denmark quietly built the same kind of single point of failure, just with a drug company instead of a phone maker.",DKMED,DKWIDE),
# ---- the fall
SL("Then, through 2025 and into 2026, the cracks started to show.",[("THEN THE CRACKS",110,GREY_),("STARTED TO SHOW.",130,W_)],gap=.9),
M("It actually started earlier than most people remember. In January twenty twenty-five, disappointing trial results for a newer drug, CagriSema, sent the stock tumbling, and Novo lost its 'most valuable in Europe' title right back to LVMH.",DKWIDE,DKMED,year='JAN 2025'),
M("Four months later, in May, Novo's board abruptly pushed out its chief executive, Lars Fruergaard Jørgensen, the man who had led the entire Ozempic and Wegovy boom.",DKMED,DKWIDE,year='MAY 2025'),
N("Two months after that, in July, Novo admitted its US weight-loss sales were sliding and cut its own profit forecast. The stock fell by more than twenty percent in a single day, wiping out roughly this much in market value.","ONE DAY, JULY 2025",70,'~${:.0f} BILLION',"wiped off Novo Nordisk's market value in a single trading day, after its profit warning",col=C_,dur=2.2),
M("Part of the problem was cheaper copies. US compounding pharmacies and telehealth startups had been selling their own versions of semaglutide, Wegovy's active ingredient, and chipping away at Novo's branded sales before regulators finally cracked down in the spring.",DKWIDE,DKMED),
M("A few weeks later, in August, an insider named Mike Doustdar took over as the new chief executive, promising to prove increasingly skeptical investors wrong.",DKWIDE,DKMED,year='AUG 2025'),
M("Doustdar had joined Novo Nordisk back in 1992, as a junior clerk in Vienna, and spent most of the following three decades running its operations outside the US. By some accounts, he's the first non-Danish chief executive in the company's hundred-year history.",DKMED,DKWIDE),
# ---- layoffs
N("In September, Novo Nordisk announced the biggest round of layoffs in Danish corporate history: about nine thousand jobs cut worldwide, roughly five thousand of them inside Denmark itself.","JOBS CUT, SEPTEMBER 2025",9,'~{:.0f},000 JOBS',"cut worldwide, including about 5,000 in Denmark, by Novo Nordisk's own count",col=C_,dur=2.2),
SL("That's roughly one in every nine jobs at the company, gone.",[("1 IN 9 JOBS,",110,GREY_),("GONE.",150,W_)],gap=.9),
# ---- competition
M("Meanwhile, across the Atlantic, in Indianapolis, Novo's biggest rival was closing the gap fast. Eli Lilly makes its own weight-loss shot, Zepbound, and by last year it was already outselling Novo's older injectable, Ozempic.",USA,USA,marks=[(INDY[0],INDY[1],'ffd23f',.8,'INDIANAPOLIS')],year='ELI LILLY, USA'),
N("Lilly's diabetes shot, Mounjaro, pulled in more revenue last year than Novo's Ozempic did: almost twenty-three billion dollars, against roughly twenty billion for Ozempic.","MOUNJARO VS OZEMPIC, 2025 SALES",23,'${:.0f}B VS $20B',"Eli Lilly's Mounjaro sales versus Novo Nordisk's Ozempic sales, prior year, in US dollars",col=BL,dur=2.2),
M("Then, this April, American regulators approved Lilly's biggest threat yet: a weight-loss pill called Foundayo. No refrigeration, no injection, none of the strict eating rules that semaglutide pills still require.",USA,USA,marks=[(INDY[0],INDY[1],'ffd23f',.3,'')]),
SL("Novo had actually gotten there first, with a pill of its own.",[("NOVO GOT THERE",100,GREY_),("FIRST, THOUGH.",130,Y_)],gap=.9),
M("Novo's own oral version of Wegovy had launched in the US back in January, three months ahead of Lilly's pill. By last summer, Novo's own chief executive said that head start still held roughly ninety percent of the entire oral weight-loss pill market.",DKWIDE,USA),
SL("Nobody even agrees on how big this whole market gets.",[("HOW BIG DOES",100,GREY_),("THIS MARKET GET?",130,BL)],gap=.9),
M("Estimates for the entire weight-loss drug industry by twenty thirty swing wildly: some analysts say under eighty billion dollars a year, others say well over two hundred and fifty billion. Nobody really knows yet, which is exactly why Novo and Lilly are racing so hard.",USA,DKWIDE),
# ---- metsera
M("Novo also tried buying its way to a bigger pipeline. It went after a small biotech called Metsera, already being courted by Pfizer, and a bidding war broke out in New York last November.",USA,USA,marks=[(NYC[0],NYC[1],'ffd23f',.6,'NEW YORK')],year='NOV 2025'),
N("Novo kept raising its offer, pushing the price for Metsera up toward roughly this much, before Pfizer ultimately won.","METSERA BIDDING WAR OUTCOME",10,'~${:.0f} BILLION',"the approximate value of Pfizer's winning offer for the obesity biotech Metsera",col=G_,dur=2.0),
M("Metsera's own board ultimately sided with Pfizer, pointing to American antitrust concerns regulators had raised about Novo's bid. Novo walked away rather than raise its offer again, calling it financial discipline.",USA,DKWIDE),
# ---- governance
SL("Here's something unusual, though: Novo Nordisk isn't really controlled by ordinary shareholders at all.",[("WHO ACTUALLY",100,GREY_),("CONTROLS NOVO?",130,W_)],gap=.9),
N("A charitable foundation, the Novo Nordisk Foundation, owns a holding company that controls the firm through special voting shares. Public investors hold most of the stock, but that foundation's holding company controls roughly this much of the actual vote.","VOTING CONTROL HELD BY NOVO HOLDINGS",77,'~{:.0f}%',"of shareholder votes at Novo Nordisk held by Novo Holdings, per a November 2024 filing",col=Y_,dur=2.2),
M("That structure exists mainly to block hostile takeovers, and it usually stays quiet. But last November, that same controlling shareholder pushed through a shake-up of Novo's own board, and some outside investors cried foul over how it was handled.",DKCLOSE,DKWIDE),
M("Here's the twist, though: the foundation itself isn't nearly as exposed as Denmark is. Its holding company owns stakes in well over a hundred other companies, biotech, real estate, all kinds of industries. If Novo Nordisk stumbles badly, that foundation has plenty of cushion. Denmark, as a country, has far less.",DKWIDE,DKMED),
# ---- kalundborg
SL("Away from all that boardroom drama, though, Novo kept building. Literally.",[("AWAY FROM THE",100,GREY_),("DRAMA: BUILDING.",130,G_)],gap=.9),
M("In the small harbor town of Kalundborg, west of Copenhagen, Novo Nordisk has spent years pouring money into new factories, turning it into one of the largest pharmaceutical manufacturing sites anywhere in Europe.",DKWIDE,DKCLOSE,marks=[(KAL[0],KAL[1],'5fd38d',.8,'KALUNDBORG')]),
N("In twenty twenty-one, Novo committed more than this much to new plants there alone.","KALUNDBORG EXPANSION, 2021",17,'{:.0f}+ BILLION KRONER',"more than 17 billion Danish kroner, for new manufacturing plants at Kalundborg",col=C_,dur=2.0),
N("Two years later, in twenty twenty-three, it added still more: another forty-two billion kroner, mostly for the raw-ingredient plants behind Ozempic and Wegovy, construction running out to twenty twenty-nine.","KALUNDBORG EXPANSION, 2023",42,'{:.0f}+ BILLION KRONER',"more than 42 billion Danish kroner, for expanded ingredient manufacturing at Kalundborg, construction through 2029",col=C_,dur=2.2),
M("All that growth comes with friction on the ground, though. Kalundborg has only around sixteen thousand, five hundred residents, and Novo alone employs roughly fifty-five hundred of them. Thousands of construction workers moved in for the expansion, and local rents jumped sharply.",DKCLOSE,DKWIDE,marks=[(KAL[0],KAL[1],'ff6a7d',.3,'')]),
M("Whatever happens to the stock price, that physical infrastructure, the factories, the pipework, the trained workforce around it, doesn't just disappear overnight. It's a genuine industrial bet on Denmark's future, poured in concrete and steel.",DKCLOSE,DKWIDE),
# ---- stock arc
ST("Put the whole stock story on one chart and the shape is pretty stark: a steep climb, a brief reign at the top, then a long, bruising slide.","NOVO NORDISK, MARKET VALUE OVER TIME",[("SEP 2023",428,'$428B',.3),("JUN 2024",615,'$615B',1.0),("DEC 2026",181,'$181B',1.9)],bot="approximate market value at each point; figures vary slightly by source and exact date",dur=2.0),
# ---- december comeback signs
SL("And yet, this past December, there were real signs of a comeback too.",[("BUT DECEMBER",100,GREY_),("BROUGHT GOOD NEWS.",130,G_)],gap=.9),
N("That new drug approved on the seventeenth, Glemway, combines semaglutide with a second hormone, amylin. In its main trial, patients lost an average of this much of their body weight over sixty-eight weeks.","GLEMWAY TRIAL RESULTS",22.7,'{:.1f}%',"average body weight lost over 68 weeks in Novo Nordisk's REDEFINE 1 trial, versus 2.3% on placebo",col=G_,dur=2.2),
M("Novo also won approval for a stronger, twenty-five milligram dose of its Ozempic pill, and published new data in The Lancet showing Wegovy still works well through menopause. Small wins, but real ones, all inside a single December.",DKWIDE,DKMED),
M("Not every signal was positive, though. Just days before Glemway's approval, on the first of December, Bank of America downgraded the stock, cutting its price target and warning the turnaround still has a long way to go.",DKMED,DKWIDE),
# ---- risk: concentration, employment mismatch
SL("So step back, and the real risk for Denmark isn't really about one drug at all.",[("THE REAL RISK",100,GREY_),("ISN'T ONE DRUG.",130,C_)],gap=.9),
M("It's concentration. One company, controlled by one foundation, now shapes an outsized share of an entire national economy, its growth figures, its tax revenue, even its export numbers.",DKWIDE,DKCLOSE),
N("There's also a strange mismatch underneath those numbers. Denmark's pharmaceutical sector makes up around six point seven percent of the country's entire economic output, but employs only roughly this share of its workforce.","PHARMA'S SHARE OF DANISH JOBS",1,'~{:.0f}%',"the pharmaceutical sector's approximate share of Danish employment, versus 6.7% of GDP value added, per IMF figures",col=Y_,dur=2.2),
M("In other words, this industry generates enormous value, but it doesn't employ very many people relative to that value. A stumble at the top wouldn't cost Denmark a huge number of jobs directly, but it would absolutely show up in the growth numbers.",DKCLOSE,DKWIDE),
BA("Economists are already baking pharma's swings into their forecasts. Denmark's central bank, the European Commission, and the OECD all expect strong growth in twenty twenty-six, largely thanks to pharmaceutical exports, before that growth cools sharply.","2026 GROWTH FORECASTS FOR DENMARK",[("NATIONALBANK",4.0,'4.0%',BL,.4),("EU COMMISSION",4.5,'4.5%',G_,1.2),("OECD",4.2,'4.2%',C_,2.0)],bot="Denmark's projected 2026 GDP growth by forecaster, each citing pharmaceutical exports as a key driver"),
M("Every one of those forecasters expects growth to roughly halve by twenty twenty-seven, down toward two percent, once that pharmaceutical export surge eases off. Take Novo and the wider drug sector out of the picture, and Denmark's underlying economy looks a lot more ordinary.",DKWIDE,DKMED),
M("It's also not the only bet Denmark's making on its own future. The country's also pouring money into offshore wind, a tunnel under the Baltic Sea, and its own homegrown counter-drone industry. None of those projects come anywhere close to Novo Nordisk's scale yet.",DKMED,DKWIDE),
# ---- timeline recap
('timeline',dict(ev=[("SEP 2023","EUROPE'S TOP COMPANY",BL),("JUN 2024","PEAK VALUE, $615B",G_),("JUL 2025","CRASH, LAYOFFS",C_),("DEC 2026","GLEMWAY APPROVED",Y_)],gap=1.5),"Here's the shape of it so far. September twenty twenty-three, Novo becomes Europe's most valuable company. It peaks in June twenty twenty-four. The crash and the layoffs follow through twenty twenty-five. And this December, Glemway gets approved, right as the company tries to rebuild."),
# ---- outlook and close
M("What's worth watching next: whether Glemway's January launch actually moves the stock, whether Eli Lilly's pill keeps eating into Novo's lead, and whether Denmark's government starts seriously trying to grow other industries alongside this one.",DKMED,DKWIDE,year='WATCH FOR'),
M("Ten years from now, this might look like the moment Denmark's biggest company weathered real competition and came out stronger. Or it might look like the moment a small, wealthy country found out the hard way what happens when one firm gets too big to fail quietly.",DKWIDE,DKCLOSE),
M("What do you think? Is Denmark's reliance on Novo Nordisk a smart bet that's paying off, or a risk the country's been too comfortable ignoring? Let us know in the comments.",DKCLOSE,DKMED),
('flag',dict(t1="DENMARK'S ONE-COMPANY ECONOMY",t2="THANKS FOR WATCHING"),"That's where Novo Nordisk, and the Danish economy built around it, stand today. Thanks for watching."),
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

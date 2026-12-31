import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import orstedeng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'United States of America':('2a4f86',.3),'United States':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
DKV=(10.0,55.8,500); JUT=(9.0,55.9,420)
FRED=(9.766,55.566); ESB=(8.454,55.476); CPH=(12.5683,55.6761)
USC=(-72.6,40.2,950)
NJ=(-74.3,39.3); RI=(-71.35,41.1); NY=(-72.0,40.9)
S=[
# ---- hook
M("Picture owning the world's most valuable renewable energy company. Majority-owned by the Danish state. The undisputed leader in offshore wind, racing to power whole countries with turbines out at sea.",
  DKV,JUT,marks=[(FRED[0],FRED[1],'ffd23f',1.0,'ØRSTED, DENMARK')],year='JAN 2021'),
M("That was Ørsted, in January twenty twenty-one. Four years later: billions in writedowns, a replaced CEO, and a US government that twice tried to freeze one of its nearly finished power plants.",
  JUT,(JUT[0],JUT[1],280)),
N("Here's the headline number to start with. By early twenty twenty-one, adjusted trading data puts Ørsted's all-time high at around seven hundred and seventy-eight kroner a share.","ØRSTED SHARE PRICE, 8 JAN 2021",778,'{:,.0f} DKK',"adjusted all-time high, per TradingView; not the nominal price people saw on the day",col=GR,dur=2.4),
SL("From green-energy darling to crisis case.",[("GREEN-ENERGY DARLING.",96,W_),("TO CRISIS CASE.",92,C_)],gap=.9),
# ---- origin story
M("Go back further, and the story gets more interesting. Ørsted used to be called DONG Energy — Danish Oil and Natural Gas. A fossil-fuel company, majority-owned by Denmark, same as today.",
  (FRED[0],FRED[1],260),(FRED[0],FRED[1],160)),
M("Starting around twenty-ten, DONG bet heavily on offshore wind instead. By twenty nineteen, roughly eighty-six percent of its power came from renewables. In twenty seventeen, it renamed itself Ørsted, after the Danish scientist who discovered electromagnetism.",
  (FRED[0],FRED[1],160),(FRED[0],FRED[1],90),year='2017'),
M("It worked, for a while. Ørsted built the world's biggest portfolio of offshore wind: farms in the North Sea off Denmark and the UK, off Taiwan, and especially along the US East Coast, where it placed its biggest bets of all.",
  (ESB[0],ESB[1],320),(ESB[0],ESB[1],200),marks=[(ESB[0],ESB[1],'ffd23f',1.0,'ESBJERG')]),
# ---- US expansion
M("Three American projects anchored that US bet: Ocean Wind, off New Jersey. Revolution Wind, off Rhode Island. And Sunrise Wind, off New York. Billions of dollars, and years of permitting fights, rode on all three.",
  USC,(USC[0],USC[1],700),marks=[(NJ[0],NJ[1],'ffd23f',1.2,'OCEAN WIND, NJ'),(RI[0],RI[1],'5fd38d',1.2,'REVOLUTION WIND, RI'),(NY[0],NY[1],'ff6a7d',1.2,'SUNRISE WIND, NY')]),
# ---- first crack: Ocean Wind cancelled
M("Then, in the autumn of twenty twenty-three, the first big crack appeared. On the first of November, Ørsted announced it was cancelling Ocean Wind entirely, both phases, citing supply-chain problems and high interest rates.",
  (NJ[0],NJ[1],300),(NJ[0],NJ[1],180),marks=[(NJ[0],NJ[1],'ff6a7d',1.0,'OCEAN WIND: CANCELLED')],year='1 NOV 2023'),
N("The writedown was steep: about twenty-eight point four billion kroner, roughly three point eight billion euros, close to four billion dollars. Most of it tied to Ocean Wind 1 alone.","IMPAIRMENT, NOV 2023",28.4,'{:,.1f} BN DKK',"≈ €3.8bn / $4bn, mostly Ocean Wind 1",col=C_,dur=2.4),
M("Shares fell more than twenty percent in a single day. Ørsted insisted the rest of its US pipeline, Revolution Wind and Sunrise Wind, was still on track. Markets weren't fully convinced.",
  (NJ[0],NJ[1],180),(NJ[0],NJ[1],320)),
SL("One cancelled project. A lot more doubt.",[("ONE PROJECT CANCELLED.",92,W_),("A LOT MORE DOUBT.",92,C_)],gap=.9),
M("And it wasn't only Ørsted feeling the squeeze. Through late twenty twenty-four, BP folded its offshore wind unit into a joint venture with Japan's JERA, cutting its own planned spending by nearly half. Shell stepped back from new offshore wind bets. Equinor scrapped several early-stage projects too.",
  USC,(USC[0],USC[1],850)),
M("Rising costs and higher interest rates were squeezing the whole industry, not just one Danish company. But Ørsted, with its US bets, had more riding on it than most. Through twenty twenty-four, its stock kept drifting lower: down roughly two-thirds from the twenty twenty-one peak by that September, Bloomberg reported.",
  (FRED[0],FRED[1],200),(FRED[0],FRED[1],320),year='SEP 2024'),
# ---- CEO change
M("Then, on the thirty-first of January twenty twenty-five, the board decided enough was enough. CEO Mads Nipper, in the job since that very same peak month back in twenty twenty-one, was out.",
  (FRED[0],FRED[1],320),(FRED[0],FRED[1],200),year='31 JAN 2025'),
M("Reporting at the time said the shares had fallen around eighty-three percent during his roughly four years in charge. His replacement, Rasmus Errboe, had actually been at Ørsted since twenty twelve, most recently as deputy CEO.",
  (FRED[0],FRED[1],200),(FRED[0],FRED[1],320),year='1 FEB 2025'),
M("The political ground had already shifted too. On his first day back in office, the twentieth of January twenty twenty-five, President Trump signed an order temporarily withdrawing federal waters from new offshore wind leases, and pausing permits still waiting on approval.",
  USC,(USC[0],USC[1],700),year='20 JAN 2025'),
M("The stated reasons: alleged legal problems with past approvals, and navigational safety concerns. Errboe had inherited a company with enormous sums riding on US offshore wind, right as American politics turned openly hostile to it.",
  (USC[0],USC[1],700),(USC[0],USC[1],950)),
# ---- crisis summer: rights issue
M("In August twenty twenty-five, Ørsted had been trying to sell part of Sunrise Wind, its New York project, to raise cash. Citing, in its own words, a material adverse development in the US offshore wind market, it scrapped that sale instead.",
  (NY[0],NY[1],300),(NY[0],NY[1],200),marks=[(NY[0],NY[1],'ff6a7d',1.0,'SUNRISE WIND')],year='AUG 2025'),
N("In its place: a huge rights issue, roughly sixty billion kroner, about nine point four billion dollars. The Danish state, which owns just over half of Ørsted, committed to subscribe its full share.","RIGHTS ISSUE ANNOUNCED",60,'~{:,.0f} BN DKK',"≈ $9.4bn; Danish state (50.1% owner) to subscribe pro-rata",col=BL,dur=2.4),
M("Here's the mechanic, in plain terms. A rights issue lets existing shareholders buy new shares, at a discount, in proportion to what they already own. It raises fresh cash for the company.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],420)),
M("But if you skip your share of the new money, your ownership stake quietly shrinks instead. The announcement itself spooked investors: shares fell further on the news.",
  (FRED[0],FRED[1],420),(FRED[0],FRED[1],280)),
# ---- stop-work order #1
M("Barely had the market absorbed that, when US regulators dropped another one: on the twenty-second of August, a stop-work order on Revolution Wind, off the coast of Rhode Island.",
  (RI[0],RI[1],300),(RI[0],RI[1],180),marks=[(RI[0],RI[1],'ff6a7d',1.0,'REVOLUTION WIND: HALTED')],year='22 AUG 2025'),
M("This wasn't some early-stage proposal. The project was about eighty percent built, forty-five of its sixty-five turbines already standing in the water. The stated reason was 'national security.' Specifics were thin.",
  (RI[0],RI[1],180),(RI[0],RI[1],320)),
N("By the twenty-fifth of August, the stock had touched an intraday record low, around a hundred and seventy-three kroner. Reports put it down somewhere between forty and forty-five percent for the year.","SHARES, 25 AUG 2025",173.4,'{:,.1f} DKK',"intraday record low; down roughly 40-45% year to date",col=C_,dur=2.2),
M("Connecticut and Rhode Island's attorneys general sued to overturn the order on the fourth of September. Ørsted, with its partner Skyborn Renewables, filed its own federal lawsuit, arguing the order broke US administrative law.",
  (RI[0],RI[1],320),(RI[0],RI[1],180),year='4 SEP 2025'),
M("On the twenty-second of September, federal judge Royce Lamberth granted a preliminary injunction. Construction resumed. By October, Ørsted said Revolution Wind was back on schedule to finish in the second quarter of twenty twenty-six.",
  (RI[0],RI[1],180),(RI[0],RI[1],320),year='22 SEP 2025'),
# ---- rights issue closes
M("That same October, the rights issue finally closed: about fifty-nine point six billion kroner raised, roughly nine point three five billion dollars, with new shares priced at just sixty-six kroner sixty øre each.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],420),year='OCT 2025'),
('stockline',dict(top='ØRSTED SHARE PRICE, 2021-2025',pts=[(0.0,1.0,'JAN 2021 PEAK','ffd23f'),(0.32,0.45,'NOV 2023\nWRITEDOWN','ff6a7d'),(0.55,0.28,'JAN 2025\nCEO EXIT','ff6a7d'),(0.78,0.1,'AUG 2025\nRECORD LOW','ff6a7d'),(1.0,0.07,'OCT 2025\n66.60 DKK','4aa3ff')],dur=6.5,bot='illustrative path; see sourced figures in this video for exact prices'),
 "Zoom out, and here's the rough shape of the fall: from a share price north of seven hundred kroner, in early twenty twenty-one, down to new shares changing hands for barely sixty-six, less than five years later."),
B("Put those two numbers side by side, and the scale of it is hard to miss.","JAN 2021 PEAK VS. OCT 2025 NEW SHARES (DKK)",[("Jan 2021 peak*",778,Y_),("Oct 2025 new shares",66.6,C_)],unit='',fmt='{:,.1f}',max=850,bot="*adjusted all-time high, TradingView; not the nominal price at the time"),
# ---- stop-work order #2
M("The relief didn't last long. On the twenty-second of December twenty twenty-five, regulators issued a second, much broader stop-work order, this time hitting five US offshore wind projects at once.",
  (USC[0],USC[1],700),(USC[0],USC[1],950),year='22 DEC 2025'),
M("Revolution Wind and Sunrise Wind were both on that list, alongside Empire Wind, Vineyard Wind, and Coastal Virginia Offshore Wind. This time the reasoning was more specific: concern that turbine blades and other structures could interfere with military radar.",
  (RI[0],RI[1],320),(NY[0],NY[1],320),marks=[(RI[0],RI[1],'ff6a7d',1.0,'REVOLUTION WIND'),(NY[0],NY[1],'ff6a7d',1.5,'SUNRISE WIND')]),
M("Revolution Wind was by then eighty-seven percent finished, with its own lawyers saying only about forty-one days of work remained. Sunrise Wind was much earlier, roughly forty-five percent complete.",
  (RI[0],RI[1],320),(RI[0],RI[1],200)),
M("Judge Lamberth ruled again, on the twelfth of January twenty twenty-six, that Revolution Wind could keep going. Within weeks, courts had cleared all five halted projects to resume construction.",
  (RI[0],RI[1],200),(RI[0],RI[1],340),year='12 JAN 2026'),
# ---- where the money goes, assets
M("Where did the rescue money actually go? Mostly to cover an extra forty billion kroner in costs from keeping full ownership of Sunrise Wind, instead of selling part of it off as first planned.",
  (NY[0],NY[1],280),(NY[0],NY[1],420)),
M("The company said it was still aiming to finish about eight point one gigawatts of offshore wind under construction, pushing its total operating capacity up toward eighteen point three gigawatts.",
  (FRED[0],FRED[1],320),(FRED[0],FRED[1],500)),
M("At the same time, Ørsted kept selling pieces elsewhere to raise cash and cut risk: stakes in Changhua Two, off Taiwan, and Hornsea Three, in the UK, plus a sale process for its European onshore wind and solar business.",
  (FRED[0],FRED[1],500),(FRED[0],FRED[1],700)),
('timeline',dict(ev=[("2021","SHARE PRICE PEAK",Y_),("2023","OCEAN WIND CANCELLED",C_),("2025","CEO REPLACED",W_),("2025","2ND STOP-WORK ORDER",C_),("2026","REVOLUTION WIND ONLINE",GR)],gap=1.3),
 "Zoom out further, and here's the rough shape of it. The peak, in twenty twenty-one. Ocean Wind cancelled, in twenty twenty-three. The CEO replaced, in early twenty twenty-five. A second stop-work order, that December. And, by late twenty twenty-six, Revolution Wind finally online."),
# ---- 2026 results
M("Back in February twenty twenty-six, Ørsted published its first full results under this new structure. Profit missed analysts' estimates. Impairments were still dragging the numbers down.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],420),year='FEB 2026'),
M("But there were also signs of a tentative turn. Management said it planned to raise investment to as much as fifty-five billion kroner in twenty twenty-six, and to start returning cash to shareholders for the first time since twenty twenty-three.",
  (FRED[0],FRED[1],420),(FRED[0],FRED[1],280)),
# ---- current status: Revolution Wind finishes
M("And here's where things actually stand, as we're making this video. Revolution Wind began delivering power to the New England grid back in March twenty twenty-six. Its last turbine went in that September.",
  (RI[0],RI[1],320),(RI[0],RI[1],180),year='MAR 2026'),
M("Then, on the fifth of November, Ørsted confirmed on an investor call that the project was fully operational: seven hundred and four megawatts, sixty-five turbines, enough for around three hundred and fifty thousand homes in Rhode Island and Connecticut.",
  (RI[0],RI[1],180),(RI[0],RI[1],320),marks=[(RI[0],RI[1],'5fd38d',1.0,'REVOLUTION WIND: ONLINE')],year='5 NOV 2026'),
M("Sunrise Wind hasn't caught up yet. As of August twenty twenty-six, Ørsted said it had passed the halfway mark, now targeting full completion sometime in twenty twenty-seven, later than its original schedule.",
  (NY[0],NY[1],320),(NY[0],NY[1],200),marks=[(NY[0],NY[1],'ffd23f',1.0,'SUNRISE WIND: ~HALFWAY')]),
SL("Is the worst actually over?",[("IS THE WORST",98,W_),("ACTUALLY OVER?",98,Y_)],gap=.9),
# ---- honesty / risks
M("First, an honesty check. Nobody quite agrees on how bad the fall really was. One report says two-thirds down by late twenty twenty-four. Another says eighty-three percent down over the CEO's tenure. Adjusted trading data points to something closer to eighty-eight percent, peak to trough. The real number depends on exactly what you compare, and when.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],460)),
M("Second, political risk is real, but it's not simple either. This administration issued two separate stop-work orders against Revolution Wind, and courts struck both down, along with orders against four other projects. So far, the industry is five-for-five in court. Whether that holds under further appeals is still an open question.",
  USC,(USC[0],USC[1],700)),
M("Third, Danish taxpayers are directly exposed. The state owns just over half of Ørsted, and it has now put fresh billions into rescue capital. If the turnaround doesn't hold, the bill doesn't land only on private shareholders.",
  (FRED[0],FRED[1],420),(FRED[0],FRED[1],280)),
M("Fourth, execution. Ørsted has promised turnarounds before, then announced fresh writedowns anyway. Right now, the company's credibility is being rebuilt right alongside its balance sheet.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],420)),
M("A prolonged crisis here isn't just a shareholder problem, either. Ørsted's supply chain runs through Esbjerg, Denmark's main offshore wind port, and through component makers up and down the Danish coast.",
  (ESB[0],ESB[1],320),(ESB[0],ESB[1],180),marks=[(ESB[0],ESB[1],'ffd23f',1.0,'ESBJERG')]),
M("Slower construction abroad, or a stalled turnaround, ripples back into Danish jobs, not just into a Copenhagen stock ticker. And Denmark's own climate targets assume offshore wind keeps scaling, both at home and through companies like this one operating abroad.",
  (ESB[0],ESB[1],180),(ESB[0],ESB[1],320)),
# ---- closing
M("So why does any of this matter for Denmark's future, specifically? Because Ørsted isn't just another company. It's the flagship of the country's entire bet on offshore wind as a twenty-first-century export industry.",
  (FRED[0],FRED[1],420),(FRED[0],FRED[1],280)),
M("This isn't investment advice, and it isn't a verdict on whether Ørsted's leadership is doing a good job. It's one of the biggest, most consequential corporate stories running through Denmark's energy transition right now.",
  (FRED[0],FRED[1],280),(FRED[0],FRED[1],420)),
M("So here's the real question. Revolution Wind made it to the finish line. Can the rest of Ørsted's pipeline, and its balance sheet, follow it there? Denmark, and its state-owned stake, is finding out in real time. What do you think? Let us know in the comments.",
  (FRED[0],FRED[1],420),(FRED[0],FRED[1],280),year='NEXT?'),
('flag',dict(t1="DENMARK'S GREEN GIANT, AFTER THE FALL",t2="THANKS FOR WATCHING"),"That's the story of Ørsted, Denmark's green energy giant, after the fall. Thanks for watching."),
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

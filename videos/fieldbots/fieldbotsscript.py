import sys; sys.path.insert(0,'/root/rm'); sys.path.insert(0,'/root/bt'); sys.path.insert(0,'/root/emp')
import fieldbotseng
GREY_='93a3ad'; CREAM='f3ecdd'
W_,Y_,G_,C_='ffffff','ffd23f','f0a848','ff6a7d'; BL='4aa3ff'; GR='5fd38d'
def dr(v,k=.9): return (v[0],v[1],v[2]*k)
FD={'Germany':('2a4f86',.3),'Sweden':('2a4f86',.3),'Norway':('2a4f86',.3),'United Kingdom':('2a4f86',.3),'Netherlands':('2a4f86',.3),'France':('2a4f86',.3)}
def M(text,v0,v1=None,**kw):
    kw.setdefault('fills',FD)
    return ('map',dict(v0=v0,v1=v1 or dr(v0),**kw),text)
def SL(text,rows,**kw): return ('slam',dict(rows=rows,**kw),text)
def N(text,top,to,fmt,bot,col=G_,dur=2.8,**kw): return ('num',dict(top=top,to=to,fmt=fmt,bot=bot,dur=dur,col=col,**kw),text)
def B(text,top,items,**kw): return ('bars',dict(top=top,items=items,**kw),text)
DK=(9.5,56.0,900); VEJEN=(9.14,55.48); RØDDING=(9.07,55.38); AARHUS=(10.21,56.15); HERNING=(8.97,56.14)
S=[
# ---- hook
M("Here's a strange one. Two Danish companies spent years building robots to do the one farm job everybody hates: weeding. By the end of twenty twenty-six, one of them had robots working in more than two dozen countries. The other was bankrupt.",DK,dr(DK),marks=[(VEJEN[0],VEJEN[1],'ffd23f',1.0,'DENMARK')],year='2026'),
SL("Same idea. Opposite year.",[("SAME IDEA.",110,W_),("OPPOSITE YEAR.",100,Y_)],gap=.9),
M("This isn't really a story about killer robots or some futuristic farm of tomorrow. It's a much more ordinary story, about how hard it is to turn a machine that genuinely works into a business that survives.",DK,dr(DK)),
# ---- why denmark, why robots
M("Start with why Denmark even needs farm robots in the first place. It's a small country, but an intensely farmed one: roughly sixty percent of its land is cropland, one of the highest shares anywhere in Europe.",DK,dr(DK),year='~60% CROPLAND'),
M("Labor is expensive here, and the European Union keeps pushing growers to cut pesticide use, with a voluntary goal of halving it by twenty thirty. The EU actually dropped its attempt to make that binding back in twenty twenty-four, but the pressure on farmers hasn't gone away.",DK,dr(DK)),
M("For a crop like sugar beet, or onions, or carrots, that pressure is brutal. Weeds between the rows get sprayed easily enough. Weeds right next to the seedling usually get hand-hoed, row by row, field by field. It's slow, it's exhausting, and fewer people want to do it.",DK,dr(DK)),
M("Danish farms have leaned on seasonal workers from elsewhere in Europe for exactly this kind of labor for years, and that supply has gotten tighter and more expensive, not looser, as wages rise across the continent.",DK,dr(DK)),
M("So for years now, growers across Europe have been asking the same question: can a machine do that hoeing instead, without drowning the field in herbicide to make up for it? Two Danish companies each built a very different answer.",DK,dr(DK)),
SL("Enter the robots.",[("ENTER THE",100,W_),("ROBOTS.",140,Y_)],gap=.9),
# ---- farmdroid origin
M("The first of our two companies started with one man's sore back. Near Rødding, in southern Jutland, Jens Warming was out hand-hoeing organic fodder beets on the family farm, and figured there had to be a better way.",(RØDDING[0],RØDDING[1],600),(RØDDING[0],RØDDING[1],420),marks=[(RØDDING[0],RØDDING[1],'ffd23f',1.0,'RØDDING')]),
M("He and his brother Kristian built one. In twenty eighteen, the two of them founded FarmDroid, based in Vejen, and set out to automate exactly the job that had worn out Jens's back in the first place.",(VEJEN[0],VEJEN[1],600),(VEJEN[0],VEJEN[1],420),marks=[(VEJEN[0],VEJEN[1],'5fd38d',1.0,'VEJEN')],year='2018'),
M("Their robot, the FD20, is almost eerily simple. It plants every single seed itself, and it remembers the exact spot where it put each one. Days later, it drives back over the same field and mechanically hoes the weeds around each seedling, no herbicide needed for that part at all.",DK,dr(DK)),
N("It runs on battery power, charged by four solar panels bolted to its frame. No diesel engine, no driver, nothing to refuel.","FD20 WEIGHT",1250,'{:,.0f} kg',"solar-charged, battery-electric, driverless",col=GR,dur=2.4),
M("One of these robots covers about six hectares a day, which doesn't sound huge, until you realize nobody has to stand over it while it works. It just seeds, and weeks later, it just weeds, season after season, field after field.",DK,dr(DK)),
M("It isn't cheap to buy. One trade report puts the list price at around ninety-seven thousand euros, plus tax, before you add the high-precision satellite base station the robot needs to navigate that precisely. Treat that single figure with some caution.",DK,dr(DK)),
M("But run the arithmetic over several seasons, against paying people to hoe the same fields by hand year after year, or spraying extra herbicide to compensate, and for the right size of vegetable farm, the robot can pay for itself.",DK,dr(DK)),
# ---- farmdroid growth
N("Eight years on, FarmDroid says it's sold more than five hundred of these robots, into twenty-six different countries. That's the company's own figure, reported by trade press, not an audited public filing.","ROBOTS SOLD (COMPANY-REPORTED)",500,'{:,.0f}+',"across 26 countries",col=GR,dur=2.2),
M("Its biggest markets are close to home: the Netherlands, Germany, France, Italy, the UK, Austria. Mostly vegetable and sugar-beet growers, exactly the crops that made hand-hoeing such a headache to begin with.",DK,dr(DK),marks=[(4.9,52.4,'5fd38d',1.0,'NETHERLANDS'),(10.0,51.0,'5fd38d',1.8,'GERMANY')]),
M("The company isn't bootstrapping this completely alone, either. In late twenty twenty-four, it raised roughly ten and a half million euros, from Denmark's state export-investment fund EIFO and two Dutch investors, to build faster and push into new markets.",DK,dr(DK),year='OCT 2024'),
M("EIFO is worth a quick word: it's the state-owned fund formed by merging Denmark's old export credit agency with its growth fund, created specifically to back Danish companies trying to scale abroad. A seed-and-weed robot qualifies, apparently.",DK,dr(DK)),
M("And in twenty twenty-six, it went bigger, literally. The FD60 is a wider version of the same robot, six and three quarter meters across, rated to cover at least sixty hectares in a season, about three times what the original FD20 can manage.",DK,dr(DK),year='2026'),
B("Scale a simple seed-and-weed robot up enough, and it stops being a niche tool for small vegetable growers. It starts looking like something a much bigger arable farm could actually use.","FARMDROID'S ROBOTS",[("FD20",6,BL),("FD60",60,Y_)],unit='ha/season-ish',fmt='{:,.0f}',max=70,bot="FD60 rated for at least 60 ha a season, vs FD20's ~6 ha a day"),
# ---- pivot to agrointelli
SL("But FarmDroid isn't the only Danish robot story of 2026.",[("NOT THE ONLY",90,W_),("DANISH ROBOT",90,W_),("STORY.",130,Y_)],gap=.8),
M("Three years before FarmDroid even existed, another Danish company, Agrointelli, based in Aarhus, was already building a very different kind of farm robot. One meant to replace the tractor itself, not just one job on it.",(AARHUS[0],AARHUS[1],600),(AARHUS[0],AARHUS[1],420),marks=[(AARHUS[0],AARHUS[1],'ffd23f',1.0,'AARHUS')],year='2015'),
M("Its robot, called Robotti, is a driverless tool-carrier. Instead of doing one fixed task, it tows whatever a farmer bolts onto the back: a seeder, a hoe, a sprayer, a sensor rig. The pitch was one machine for an entire arable farm's jobs, not just one crop.",DK,dr(DK)),
M("That's a genuinely bigger ambition than FarmDroid's. Robotti was aimed at large-scale arable farms and research institutes, growing cereals and row crops across whole rotations, not just the vegetable beds where seed-and-weed robots usually live.",DK,dr(DK)),
M("It's a harder engineering problem, too. A tool-carrier has to safely handle whatever's bolted onto it, stay precise across many different crops and soils, and still be simple enough for an ordinary farmhand to operate without a robotics degree.",DK,dr(DK)),
M("Over roughly a decade, Agrointelli raised something like seventeen million dollars, from backers including Denmark's state investment fund Vækstfonden, the venture firm Nordic Alpha Partners, and a German agricultural family office called EAAVL.",DK,dr(DK)),
M("As recently as May twenty twenty-five, EAAVL and Nordic Alpha Partners put in fresh money specifically to help Robotti scale up across Europe. On paper, that's experienced investors placing a fresh bet on the company, less than a year before the end.",DK,dr(DK),year='MAY 2025'),
# ---- bankruptcy
M("It didn't work. On the twenty-seventh of February twenty twenty-six, a Danish court in Herning declared Agrointelli bankrupt. Reporting on the collapse says the company had real, working technology. It simply ran out of the capital, distribution and service network it needed to scale fast enough.",(HERNING[0],HERNING[1],600),(HERNING[0],HERNING[1],420),marks=[(HERNING[0],HERNING[1],'ff6a7d',1.0,'HERNING')],year='27 FEB 2026'),
M("It's worth being honest about what we can and can't compare here. We know Agrointelli's rough lifetime total, about seventeen million dollars. For FarmDroid, we only have its most recent disclosed round, ten and a half million euros, not a full lifetime figure.",DK,dr(DK)),
M("So the real lesson isn't really about who raised more money. Having working technology, and outside investors, wasn't enough on its own to keep one of these two companies alive through twenty twenty-six.",DK,dr(DK)),
M("Agrointelli's patents, its software, the Robotti brand, even its finished machines and spare parts, got sold off in pieces out of bankruptcy. A UK company, Autonomous Agri Solutions, picked up the robot itself and says it plans to keep building and supporting it.",DK,dr(DK)),
# ---- wider european churn
SL("And Agrointelli isn't alone either.",[("AGROINTELLI",90,W_),("ISN'T ALONE",90,W_),("EITHER.",130,Y_)],gap=.8),
M("Widen the lens past Denmark, and twenty twenty-four and twenty twenty-five were rough years for field robots across Europe. The UK's Small Robot Company went into liquidation in early twenty twenty-four, after failing to raise the funding it needed for its next stage.",DK,dr(DK),year='2024'),
M("France's pioneer in the space, Naio Technologies, was placed under court-supervised recovery in June twenty twenty-five, seeking a buyer to avoid the same fate. It's since relaunched with new, more conservative backing, aiming for balance by twenty twenty-eight.",DK,dr(DK),year='JUN 2025'),
M("And in the Netherlands, a horticultural robot maker called Honest AgTech filed for its own bankruptcy, citing a liquidity shortage, with a relaunch now being investigated. None of these companies lacked real engineering. All of them ran low on cash and patience.",DK,dr(DK)),
SL("So why did one of our two survive?",[("WHY DID ONE",90,W_),("OF OUR TWO",90,W_),("SURVIVE?",130,Y_)],gap=.8),
# ---- analysis
M("Nobody's published a clean answer, and we're not going to pretend we have one. But a few differences stand out. FarmDroid builds one cheaper, simpler robot for one well-defined job, and its founders still own most of the company.",DK,dr(DK)),
M("Agrointelli was chasing something more ambitious: a general-purpose autonomous tractor meant to compete with much bigger, established farm-equipment makers, a harder sell that needed far more service infrastructure standing behind it.",DK,dr(DK)),
M("It's a pattern that shows up again and again in hardware startups, not just in farming. The narrow idea that does one job well sometimes beats the bigger, more impressive idea that tries to do everything, at least early on.",DK,dr(DK)),
M("None of this means autonomous farming itself is failing. Across Europe, dozens of field-robot makers are chasing the same labor shortage and the same pesticide rules. Some of them will fold, the way four of them just did. Some, like FarmDroid right now, will keep growing.",DK,dr(DK)),
('timeline',dict(ev=[("2015","AGROINTELLI",W_),("2018","FARMDROID",BL),("2026","BANKRUPTCY",'ff6a7d'),("2026","FD60 LAUNCH",GR)],gap=1.8),"Lay the key dates out, and the shape of this story is pretty clear. Agrointelli came first, in twenty fifteen. FarmDroid followed three years later. Then twenty twenty-six split them apart: one went bankrupt in February, the other launched a bigger robot that same year."),
M("A word of caution on these numbers. Figures like five hundred robots sold, or seventeen million dollars raised, come from the companies themselves and the trade press covering them, not from audited public filings. Treat the exact totals as estimates, not certainties.",DK,dr(DK)),
# ---- big picture / close
M("Step back, and this is a very Danish kind of story. A country this small doesn't out-muscle its way into farming or robotics. It wins, when it wins, on precision: seeds placed exactly right, fewer chemicals, less diesel, one clever idea executed well.",DK,dr(DK)),
M("And it loses the same way startups anywhere else lose: by running out of money before the idea finishes proving itself, no matter how real the underlying engineering actually was.",DK,dr(DK)),
M("Worth watching in twenty twenty-seven: whether FarmDroid's bigger FD60 actually lands real sales on broadacre arable farms, beyond the vegetable growers it already owns, and whether Autonomous Agri Solutions can genuinely relaunch Robotti, rather than just keep its name alive.",DK,dr(DK),year='2027?'),
M("So here's the question this one leaves you with. Is Danish agricultural robotics actually racing ahead, or are we just watching the normal, brutal churn of any young hardware industry, dressed up as a success story? Let us know what you think.",DK,dr(DK)),
('flag',dict(t1="DENMARK'S ROBOT HARVEST",t2="THANKS FOR WATCHING"),"That's the story of two Danish robot makers, and the very different years they had. Thanks for watching."),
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

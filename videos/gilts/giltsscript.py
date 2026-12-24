import sys; sys.path.insert(0, '/root/fin'); sys.path.insert(0, '/root/emp')
from finhelp import *

# Facts (checked Dec 24, 2026; sources: Bank of England letter of 5 Oct 2022 (Cunliffe to Treasury Committee) and Quarterly Bulletin 2023 Q4 gilt case study;
# IFS mini-budget response 23 Sep 2022; Institute for Government 29 Sep 2022; CNBC 29 Sep + 6 Oct 2022; City AM 18 Oct 2022; Wikipedia "September 2022 UK mini-budget".
# Mini-budget 23 Sep 2022 (Kwarteng, 17 days after he took office on 6 Sep); IFS: almost GBP45bn a year of tax cuts, biggest since 1972; OBR offered a forecast, government declined.
# BoE: 30y gilt +~30bp 23 Sep, +~50bp 26 Sep, +67bp 27 Sep evening vs morning; ~130bp in three days; -100bp+ on 28 Sep; purchases "up to GBP65bn" capacity, GBP19.3bn bought 28 Sep-14 Oct;
# LDI >GBP1tn (BoE letter; CNBC says 1.5tn); "five largest daily moves in the 30y index-linked gilt in data back to 2000". Pound record low $1.0327 on 26 Sep (Wikipedia). $1.14 on 3 Oct.
# 45% rate U-turn 3 Oct; Kwarteng sacked 14 Oct (38 days); Hunt reversal 17 Oct; Truss announced resignation 20 Oct, Sunak PM 25 Oct (49 days from 6 Sep).
# US now: debt passed $40tn on 18 Aug 2026 (PGPF); net interest FY2026 $1.05tn vs $970bn FY2025 (Bloomberg Government); PGPF: interest 19.5% of revenue, above 1991 high;
# 10y yield late Sep 5.23% (Fortune) / 5.29% (PGPF), highest since 2007; deficit about $2tn, third largest (PGPF).

def _splitSC(L):
    out=[]
    for k,P,t in L:
        w=t.split()
        if k=='talk' and len(w)>26:
            best=None
            for i in range(6,len(w)-5):
                if w[i-1][-1] in '.?!':
                    sc=abs(i-len(w)/2)
                    if best is None or sc<best[0]: best=(sc,i)
            i=best[1] if best else len(w)//2
            P2=dict(P); P2.pop('say',None); P2['say']=P.get('say2')
            if P2['say'] is None: P2.pop('say')
            P2.pop('say2',None); P1=dict(P); P1.pop('say2',None)
            if 'other' in P2: P2['who'],P2['other']=P2['other']['who'],dict(who=P['who'],mood=P['mood'],pose=P['pose']) ; P2['mood']=P['other']['mood']; P2['pose']=P['other']['pose']
            out+=[(k,P1,' '.join(w[:i])),(k,P2,' '.join(w[i:]))]
        else: out.append((k,P,t))
    return out
S = finish([
# ---------------- hook
SC("America now pays over a trillion dollars a year in interest on its debt. And lenders recently demanded the highest rates in almost two decades.",
   "Is that\nbad?", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='stand'), prop='debt', prop_label='$1T'),
SC("So what happens when lenders lose faith in a government? Four years ago, Britain gave us a very fast and very ugly answer.",
   "Fast.\nAnd ugly.", who='host', mood='shocked', pose='point', other=dict(who='penny', mood='shocked', pose='stand')),
SL("Forty-nine days. One budget. A crashing currency, an emergency rescue by the central bank, and a prime minister gone.",
   [("49 DAYS", 190, GLD), ("1 BUDGET", 120, WHT), ("1 EMERGENCY RESCUE", 100, WHT)], gap=1.0),
SC("This is the story of Britain's mini-budget of September twenty twenty-two, and the night pension funds came close to the edge.",
   "Pension\nfunds?!", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='worried', pose='point'), prop='bank'),
SC("Why tell a British story? Because bond markets have no borders. When one big borrower wobbles, lenders everywhere start paying attention.",
   "No borders", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='globe'),
ST("Here's the plan. How government bonds work, what the mini-budget said, how markets reacted, and what it might mean for today.", "IN THIS VIDEO",
   ["How bonds work", "The mini-budget", "The market panic", "The rescue", "Echoes today"], num=True, gap=1.0),
SC("Quick note. This is explanation, based on public sources up to December twenty-fourth, twenty twenty-six. Where experts disagree, I'll say so.",
   "Facts, not\nforecasts", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand')),
# ---------------- bonds
FL("Governments borrow by selling bonds. Investors hand over money now, and the government promises regular interest, plus the money back later.",
   [('i', 'INVESTORS', 400, 540, GRN), ('g', 'GOVERNMENT', 1500, 540, GLD)], [('i', 'g', 'money now', 1.4, GRN, -45), ('g', 'i', 'interest + money back', 3.0, GLD, -45)], top="A BOND IS AN IOU"),
SC("In Britain, government bonds are called gilts. The name comes from the gilt-edged certificates of old. They have long been seen as very safe.",
   "Gilt-edged!", who='penny', mood='smug', pose='cheer', other=dict(who='host', mood='think', pose='point'), prop='gold'),
FL("Bonds trade every day. When buyers want fewer of them, the price falls, and the yield, the return for a new buyer, rises.",
   [('p', 'BOND PRICE\nFALLS', 400, 540, RED_), ('y', 'YIELD\nRISES', 1500, 540, GLD)], [('p', 'y', 'move opposite', 1.5, RED_)], top="PRICE UP, YIELD DOWN. PRICE DOWN, YIELD UP"),
SC("For a government, a higher yield means a higher bill on every new loan. That is how markets can push back on a government's plans.",
   "The market\nvotes daily", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='bank'),
SC("Back in nineteen ninety-three, an adviser to Bill Clinton reportedly joked that he'd like to come back as the bond market, because it can intimidate everybody.",
   "Scary\nbond market", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='smug', pose='shrug')),
# ---------------- setting the scene
TL("Our timeline: Russia invades Ukraine in February, energy prices surge, a new prime minister arrives in September, and the mini-budget lands two weeks later.",
   [('FEB 2022', 'Russia invades Ukraine', GRY), ('SUMMER', 'Energy bills surge', ORG), ('6 SEP', 'Liz Truss is PM', BLU), ('23 SEP', 'The mini-budget', RED_)], gap=1.8),
SC("Britain was already in a squeeze. Energy bills were soaring, and families felt it in every shop and every home.",
   "Bills,\nbills, bills", who='host', mood='worried', pose='shrug', other=dict(who='penny', mood='shocked', pose='stand'), prop='fire', prop_label='ENERGY'),
N("Prices were rising at about ten percent a year that summer, the fastest pace in around forty years, according to Britain's official statistics.",
  "UK INFLATION, SUMMER 2022 (APPROX.)", 10, 'about {:.0f}%', "annual rate; fastest in roughly 40 years", col=ORG, dur=2.2),
M("On the sixth of September, Liz Truss became prime minister. She named Kwasi Kwarteng as Chancellor, the minister in charge of the money. Their promise: growth.",
  (-2, 54, 1500), (-2, 53, 1150), marks=[(-0.13, 51.5, GLD, 1.0, 'LONDON')], year='6 SEP 2022'),
SC("Two days later came an energy plan: the state capped household bills and paid the difference. Reports put six months at around sixty billion pounds.",
   "Government\npays", who='penny', mood='happy', pose='stand', other=dict(who='host', mood='worried', pose='point'), prop='bills'),
SL("So the government was already borrowing heavily. Then, two weeks later, it announced something bolder: big tax cuts.",
   [("ALREADY BORROWING", 90, GRY), ("THEN: BIG", 110, WHT), ("TAX CUTS", 170, GLD)], gap=1.0),
SC("On Friday the twenty-third of September, the Chancellor stood up in Parliament, just seventeen days into the job. The plan was called the Growth Plan.",
   "Day 17\non the job", who='host', mood='smug', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='bag'),
ST("He reversed a National Insurance rise, cancelled a corporation tax rise, cut stamp duty, and scrapped the top forty-five percent income tax rate.",
   "WHAT THE MINI-BUDGET DID", ["Reversed a National Insurance rise", "Cancelled a corporation tax rise", "Cut stamp duty on homes", "Scrapped the 45% top rate"], num=False, gap=1.1),
N("The Institute for Fiscal Studies counted almost forty-five billion pounds a year of tax cuts, the biggest of any budget since nineteen seventy-two.",
  "TAX CUTS ANNOUNCED, PER YEAR (IFS)", 45, '£{:.0f} billion', "the biggest tax cuts of any budget since 1972", col=ORG, dur=2.4),
SC("The idea was growth. Lower taxes, the argument went, would let the economy expand faster and, over time, help pay for itself.",
   "Cut taxes,\ngrow more", who='penny', mood='happy', pose='cheer', other=dict(who='host', mood='think', pose='stand'), prop='factory'),
FL("Critics asked a simple question. Who pays? The answer was more borrowing, which meant selling many more gilts into a nervous market.",
   [('t', 'TAX CUTS', 330, 540, ORG), ('b', 'MORE\nBORROWING', 960, 540, GLD), ('g', 'MORE GILTS\nTO SELL', 1590, 540, RED_)], [('t', 'b', '', 1.3, ORG), ('b', 'g', '', 2.6, GLD)], top="WHO PAYS?"),
SC("There was a second problem. The independent forecaster, the OBR, offered to publish a forecast. The government reportedly turned that down.",
   "No forecast,\nno trust", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand')),
CP("Supporters said Britain needed a shock to boost growth. Critics said the plan was unfunded, came with no forecast, and fought against the Bank of England.",
   ("SUPPORTERS", ["Growth is too slow", "Lower taxes boost work", "Be bold now"], GRN), ("CRITICS", ["Unfunded plan", "No official forecast", "Fights the central bank"], RED_), top="TWO READINGS", gap=1.3),
SC("That last point matters. The Bank of England was raising rates to fight inflation, while the government was cutting taxes. Two drivers, pulling in opposite directions.",
   "Brake and\ngas pedal", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='point'), prop='bank'),
# ---------------- the market reaction
SC("The market's reply came within hours. The pound dropped sharply, by around three percent against the dollar on the Friday, and gilts were sold hard.",
   "Ouch.", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='worried', pose='stand'), prop='fire'),
B("The Bank of England later reported how thirty-year gilt yields moved: about thirty basis points on Friday, fifty on Monday, sixty-seven on Tuesday.",
  "30-YEAR GILT YIELD RISE, BASIS POINTS (APPROX.)", [("Fri 23 Sep", 30, ORG), ("Mon 26 Sep", 50, ORG), ("Tue 27 Sep", 67, RED_)],
  fmt='+{:.0f}', unit=' bp', max=80, bot="Bank of England; 100 basis points = 1 percentage point"),
SC("A basis point is a hundredth of a percentage point. Thirty-year yields rose about a hundred and thirty of them in days. Normally, a few.",
   "130 in\n3 days", who='host', mood='shocked', pose='point', other=dict(who='penny', mood='shocked', pose='stand')),
N("On Monday the twenty-sixth, the pound hit an all-time low against the dollar, close to one dollar and three cents.",
  "POUND IN DOLLARS, 26 SEPTEMBER 2022", 1.03, '${:.2f}', "a record low; the dollar was also strong worldwide", col=RED_, dur=2.2),
SC("Not all of that was Britain's doing. The dollar was strong everywhere that year, and the war had rattled everyone. Economists weigh the causes differently.",
   "Not just\nBritain", who='host', mood='think', pose='shrug', other=dict(who='penny', mood='think', pose='stand'), prop='globe'),
FL("A weaker pound makes imports, like fuel and food, cost more in pounds. That can push prices up when inflation is already high.",
   [('p', 'WEAKER\nPOUND', 330, 540, RED_), ('i', 'IMPORTS COST\nMORE', 960, 540, ORG), ('c', 'PRICES\nRISE', 1590, 540, GLD)], [('p', 'i', '', 1.3, RED_), ('i', 'c', '', 2.6, ORG)], top="WHY A FALLING CURRENCY HURTS"),
SC("Families felt it fast. Mortgage lenders reportedly pulled hundreds of deals within days, because they couldn't price loans when borrowing costs jumped around.",
   "Deal\nwithdrawn", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='worried', pose='point'), prop='house'),
SL("But the real danger was not on the High Street. It was inside the pension system.",
   [("THE REAL DANGER", 100, WHT), ("WAS HIDDEN IN", 100, WHT), ("PENSION FUNDS", 150, GLD)], gap=1.0),
# ---------------- LDI
SC("Many British companies run final-salary pensions. They promise workers a fixed income for life, so the fund must always hold enough to pay those promises.",
   "Fixed pay\nfor life", who='host', mood='think', pose='point', other=dict(who='penny', mood='happy', pose='stand'), prop='bag', prop_label='PENSION'),
FL("Those promises sit far in the future, so funds hold long-dated gilts, which move in step with them. The strategy is called liability-driven investing, or LDI.",
   [('p', 'PENSION PROMISES\nIN 30 YEARS', 420, 540, GLD), ('g', 'LONG-DATED\nGILTS', 1500, 540, GRN)], [('p', 'g', 'matched with', 1.6, GRN, -45)], top="LDI IN ONE PICTURE"),
SC("Here's the twist. To free up cash for other investments, many funds borrowed against their gilts. That's leverage. It works, as long as prices stay calm.",
   "Borrow\nagainst gilts", who='host', mood='worried', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='debt'),
CP("When gilt prices fall, lenders ask for more collateral, a margin call. A calm day is fine. A sudden fall means cash is needed at once.",
   ("CALM DAY", ["Gilt prices steady", "Loans stay covered", "Nobody notices"], GRN), ("SUDDEN FALL", ["Gilt prices drop", "Lenders want more cash", "Fund must find it"], RED_), top="THE MARGIN CALL", gap=1.2),
FL("And to raise cash fast, funds had to sell gilts. But selling gilts pushes prices down even further, which triggers still more margin calls. A loop.",
   [('a', 'YIELDS\nSPIKE', 500, 360, ORG), ('b', 'GILT PRICES\nFALL', 1420, 360, RED_), ('c', 'MARGIN\nCALLS', 1420, 740, GLD), ('d', 'FUNDS\nSELL GILTS', 500, 740, BLU)],
   [('a', 'b', '', 1.2, ORG), ('b', 'c', '', 2.2, RED_), ('c', 'd', '', 3.2, GLD), ('d', 'a', 'more selling', 4.2, BLU)], top="THE DOOM LOOP"),
N("How big was this? The Bank said more than a trillion pounds sat in LDI funds. One news report said even more, so figures vary.",
  "MONEY IN LDI FUNDS (BANK OF ENGLAND)", 1, 'over £{:.0f} trillion', "one news report said about £1.5 trillion", col=GLD, dur=2.0),
SC("On Tuesday night, the Bank says, the fall threatened to exceed the cushions of many LDI funds. Without action, they would likely have begun winding up.",
   "Next morning!", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='worried', pose='stand'), prop='fire'),
CP("Headlines said funds were hours from collapse, the press's own words. The Bank's letter put it more carefully. Different wording, same message: it was serious.",
   ("HEADLINES", ["Hours from collapse", "Press wording"], GRY), ("BANK'S LETTER", ["Funds likely to wind up", "The next morning"], RED_), top="TWO WAYS TO SAY IT", gap=1.3),
SC("So on Wednesday the twenty-eighth, the Bank of England stepped in. It would buy long-dated gilts, at whatever scale was needed to restore market functioning.",
   "Bank to the\nrescue", who='penny', mood='cheer' if False else 'happy', pose='cheer', other=dict(who='host', mood='worried', pose='point'), prop='bank'),
N("The result was dramatic. In one day, thirty-year gilt yields fell by more than a hundred basis points, the Bank reported.",
  "30-YEAR GILT YIELD, 28 SEPTEMBER", 100, 'over {:.0f} bp lower', "Bank of England letter, 5 October 2022", col=GRN, dur=2.2),
SC("Why buy gilts to fix a gilt problem? Buying lifts prices, which pushes yields down, which eases the margin calls that kept feeding the loop.",
   "Break the\nloop", who='penny', mood='think', pose='point', other=dict(who='host', mood='smug', pose='stand'), prop='bank'),
SC("Odd for a central bank that had planned to shrink its bond holdings. It put that plan on hold, and said the purchases would be temporary.",
   "U-turn on\nU-turn", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='bank'),
B("The Bank offered capacity for up to sixty-five billion pounds. In the end, between late September and the fourteenth of October, it bought about nineteen billion.",
  "BANK OF ENGLAND GILT PURCHASES", [("Capacity offered", 65, GLD), ("Actually bought", 19.3, GRN)], fmt='£{:.1f}', unit='bn', max=75, bot="28 Sep to 14 Oct 2022; Bank of England"),
SC("And the Bank insisted this wasn't about helping the government's plan or lowering its borrowing costs. It was about stopping a fire sale from spreading.",
   "Stop the\nfire sale", who='penny', mood='smug', pose='point', other=dict(who='host', mood='smug', pose='stand'), prop='fire'),
SC("Calm returned slowly. By the third of October, the pound was back near one dollar and fourteen cents. But the political damage was only starting.",
   "Calmer.\nNot fixed.", who='host', mood='worried', pose='shrug', other=dict(who='penny', mood='worried', pose='stand')),
# ---------------- political unwind
TL("Then the plan unraveled. October third, the top-rate cut was dropped. October fourteenth, the Chancellor was sacked. October seventeenth, a new Chancellor reversed most tax cuts.",
   [('3 OCT', 'Top-rate cut dropped', ORG), ('14 OCT', 'Kwarteng sacked', RED_), ('17 OCT', 'Hunt reverses most cuts', GLD), ('20 OCT', 'Truss says she will go', RED_), ('25 OCT', 'Sunak is PM', BLU)], gap=1.4),
SC("Kwasi Kwarteng lasted about thirty-eight days as Chancellor. His successor, Jeremy Hunt, tore up most of the tax plan within days.",
   "Plan A\nshredded", who='penny', mood='shocked', pose='shrug', other=dict(who='host', mood='think', pose='point'), prop='bills'),
SC("On October twentieth, Liz Truss said she would resign. Rishi Sunak took over on the twenty-fifth, ending the shortest premiership in British history.",
   "Shortest\never", who='host', mood='shocked', pose='point', other=dict(who='penny', mood='shocked', pose='stand')),
N("Forty-nine days, from the sixth of September to the twenty-fifth of October. That is the shortest premiership in British history.",
  "DAYS AS PRIME MINISTER (6 SEP TO 25 OCT 2022)", 49, '{:.0f} days', "the shortest premiership in British history", col=RED_, dur=2.2),
SC("So what caused the crisis? Experts still argue. Some say the plan broke trust. Others say fragile pension funds turned a wobble into a crisis.",
   "Who's\nto blame?", who='penny', mood='think', pose='shrug', other=dict(who='host', mood='think', pose='stand')),
CP("The Institute for Government said you wouldn't normally expect such policies to cause so large a reaction, and blamed the process as much as the policy.",
   ("THE PLAN", ["Unfunded tax cuts", "No official forecast", "Surprise timing"], RED_), ("THE PLUMBING", ["Leveraged pension funds", "Margin calls", "Forced selling"], BLU), top="WHAT BROKE?", gap=1.3),
SC("Truss later said the economic establishment blocked her plan. Critics replied that the plan's own design was the problem. Both views have supporters.",
   "Two\nstories", who='penny', mood='think', pose='shrug', other=dict(who='host', mood='think', pose='point')),
SC("The Bank later noted that the five biggest daily moves in the thirty-year inflation-linked gilt, in data back to two thousand, came right after the mini-budget.",
   "Record\nmoves", who='host', mood='shocked', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='bills'),
SL("Afterward, regulators pushed these funds to hold bigger safety buffers. Hidden leverage had turned a market move into a stability problem.",
   [("BIGGER", 130, WHT), ("SAFETY BUFFERS", 110, GLD)], gap=1.0),
ST("Three lessons people often draw. One: markets price trust. Two: don't fight your own central bank. Three: watch the hidden leverage.",
   "THREE LESSONS PEOPLE DRAW", ["Markets price trust", "Don't fight your central bank", "Hidden leverage bites"], num=True, gap=1.4),
SC("Lesson one. A government can say anything, but its lenders decide what it costs. If they doubt the plan, they ask for more.",
   "Lenders\nget a vote", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='bank'),
CP("Lesson two. When fiscal and monetary policy clash, markets get nervous. In twenty twenty-two the Bank was fighting inflation while the Treasury added stimulus.",
   ("BANK OF ENGLAND", ["Fighting inflation", "Raising rates", "Brake"], BLU), ("TREASURY", ["Cutting taxes", "Adding stimulus", "Gas"], ORG), top="TWO HANDS, ONE WHEEL", gap=1.2),
SC("Lesson three. Leverage hides in quiet places. Few people outside the pension industry watched LDI closely, until the day it suddenly mattered.",
   "Who was\nwatching?", who='host', mood='think', pose='shrug', other=dict(who='penny', mood='worried', pose='stand'), prop='debt'),
# ---------------- the mirror
SL("Now, back to America. Is today's story the same? Let's look at the numbers.",
   [("IS AMERICA", 110, WHT), ("THE NEXT", 110, WHT), ("BRITAIN?", 170, GLD)], gap=1.0),
M("The United States has big debts. According to the Peterson Foundation, gross national debt crossed forty trillion dollars on August eighteenth, twenty twenty-six.",
  (-98, 39, 5200), (-98, 39, 4300), marks=[(-77, 38.9, GLD, 1.0, 'WASHINGTON')], fills={'United States of America': ('2a5f4f', .3)}, year='2026'),
N("That's a bit over forty trillion dollars, and it keeps growing, because the government runs deficits of around two trillion a year.",
  "US GROSS NATIONAL DEBT, AUGUST 2026", 40, '${:.0f} trillion', "crossed $40 trillion on 18 Aug 2026 (PGPF)", col=ORG, dur=2.4),
B("Net interest costs passed one trillion dollars for the first time in fiscal twenty twenty-six: about one point oh five, up from nine seventy billion.",
  "US NET INTEREST COSTS, FISCAL YEARS", [("FY2025", 0.97, ORG), ("FY2026", 1.05, RED_)], fmt='${:.2f}', unit=' trillion', max=1.3, bot="Bloomberg Government, from Treasury data; PGPF says it passed $1 trillion"),
N("The Peterson Foundation says interest now eats up about nineteen and a half percent of federal revenue, above the previous high in nineteen ninety-one.",
  "US INTEREST COSTS AS A SHARE OF REVENUE", 19.5, '{:.1f}%', "higher than the 1991 peak (PGPF)", col=RED_, dur=2.2),
SC("And lenders pushed back. In late September, the ten-year Treasury yield passed five percent, the highest since two thousand and seven. Sources differ on the peak.",
   "Highest\nsince 2007", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='worried', pose='point'), prop='bills'),
ST("So there are echoes. High debt, high deficits, rising yields, and lots of attention on whether lenders will keep buying on today's terms.", "ECHOES OF 2022",
   ["High and growing debt", "Big deficits", "Yields at multi-year highs", "Nervous lenders?"], num=False, gap=1.0),
CP("But America isn't Britain. The dollar is the world's main reserve currency, and Treasuries are the deepest bond market on Earth.",
   ("ECHOES", ["High and growing debt", "Yields at multi-year highs", "A heavy interest bill"], ORG), ("DIFFERENCES", ["Dollar is the reserve currency", "Deepest bond market", "No surprise plan, so far"], GRN), top="BRITAIN 2022 VS THE US NOW", gap=1.3),
SC("Also remember what set off Britain's crisis: a surprise plan, with no forecast, plus leveraged pension funds. Those triggers don't automatically exist elsewhere.",
   "Different\ntrigger", who='penny', mood='think', pose='point', other=dict(who='host', mood='smug', pose='stand')),
ST("Still, analysts watch certain signals: how well Treasury auctions go, how big the deficits look in official forecasts, and how much borrowed money sits in markets.", "WHAT ANALYSTS WATCH",
   ["Treasury auction demand", "Official deficit forecasts", "Borrowed money in markets"], num=True, gap=1.4),
SC("What don't we know? Whether yields keep climbing, whether any trigger appears, and how the Fed and Congress respond. Nobody can forecast that.",
   "Honestly?\nUnknown.", who='penny', mood='shrug' if False else 'worried', pose='shrug', other=dict(who='host', mood='think', pose='shrug')),
SC("To be clear, this is not investment advice. It's an explanation of how bonds, pensions and politics collided once, so you can follow the news with context.",
   "Not advice!", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand')),
ST("Quick recap. A big unfunded plan, a falling pound, leveraged pension funds, a rescue by the Bank, and a government that didn't survive.", "WHAT HAPPENED IN 2022",
   ["Unfunded tax cuts", "Pound and gilts crash", "Pension funds squeezed", "Bank steps in", "Government falls"], num=True, gap=0.9),
SC("That's the story. If you enjoyed it, subscribe, and tell us in the comments which crisis you want us to draw next. See you soon.",
   "Thanks for\nwatching!", who='penny', mood='happy', pose='cheer', other=dict(who='host', mood='happy', pose='cheer'), prop='gold'),
])

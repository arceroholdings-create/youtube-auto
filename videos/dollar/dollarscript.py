import sys; sys.path.insert(0, '/root/fin'); sys.path.insert(0, '/root/emp')
from finhelp import *

# Facts (checked 31 Dec 2026). Sources (web search + page reads; US News page was robots-blocked and not used):
# Reuters via Zawya / JournalArta (data of Thu 24 Dec 2026): DXY 106.05 (-0.28% on the day), 'headed for a 7.9% gain this year', strongest year since 2022; euro $1.0708, on track for
#   an 8.8% loss in 2026, worst year since 2015; USD/JPY 161.85; sterling $1.2798; USD/CNY 6.682 (yuan +0.42%) after the US-China trade truce was extended by six months on Wed 23 Dec;
#   Norwegian crown +1.8% = only G10 currency up vs the dollar in 2026; oil up about 50% this year; markets price ~85% for a January Fed hike and two or three more hikes in 2027;
#   drivers named: AI investment, resilient growth, safe-haven bid during AI-related equity selloffs; LMAX: hawkishness 'looks fully priced', further dollar gains 'increasingly limited';
#   Beijing weighing retaliation for the US chip bill.
# 24/7 Wall St (26 Dec): DXY eight-week winning streak just ended (close 106.06 on 24 Dec, 'just missing' a ninth); Fed upper limit 3.75% (start 2026) -> 4% (Sep) -> 4.25% (9 Dec) citing FRED;
#   euro was $1.1223 on 9 Nov; Morgan Stanley's Serena Tang: 'out-of-consensus view is for a stronger dollar'; Tim Seymour expects a weaker dollar (oil surplus); watch core PCE and January earnings guidance.
# Babypips year-end review (21 Dec): DXY 98.24 on 31 Dec 2025; Jan 27 close 95.84 (intraday 2026 low 95.55); 13 Mar 100.46; 21 Aug 98.83; 18 Dec 106.47 (+8.39% YTD at that close);
#   US-Israeli strikes on Iran at end of Feb, dollar 'surged across the board', Brent briefly above $100, Hormuz 'effectively shut', US a net energy exporter; late-Aug rally began with a shift toward Fed hikes.
# Kitco (18 Dec, N. Christensen): DXY 'fresh 21-month high above 106' for the week, 10-year yield second week below 5%, BofA December fund-manager survey: long USD most crowded trade since Jan 2023
#   (via LPL's Adam Turnquist); spot gold $3,652.30, down 2% on the week; Fed raised rates 'last week'. BeInCrypto (14 Dec): DXY highest since March 2025 on Mon 14 Dec, seven straight weekly gains then;
#   WGC: a 2% dollar rise can knock ~3% off gold; Fed meets 27 Jan. Business Today MY (12 Dec): 71% odds of a January hike then; euro eighth weekly decline.
# Emerging markets: Reuters via Business Recorder (16 Dec): rupiah record low 18,440 per dollar, Singapore dollar 1.3008 (one-year low); UOB: 'another 50 basis points of rate hikes in 2027' pressuring Asia.
#   ING FX Daily via Disruption Banking (25 Nov): Colombian peso down close to 10% since 10 Nov; ING: dollar 'may not turn lower until the second quarter of next year'.
#   Finimize (10 Dec): MSCI EM currency index slipped only ~0.1% that day (pressure, not panic).
# Earlier videos in this channel (own research this week): Fed 9 Dec to 4-4.25%; ECB 17 Dec deposit rate 2.75%; BoE 17 Dec held at 4% (5-4); BoJ 18 Dec to 1.5% (31-year high); Iran war began 28 Feb 2026.
# OWN KNOWLEDGE (not searched, flagged in speech with 'as far as I know'): DXY = six-currency basket with the euro as largest weight; dollar's role in oil, loans and reserves; higher rates attract dollar
#   buying; dollar debts get heavier when local currency falls; oil priced in dollars; Danish krone pegged to the euro; strong dollar makes US travel/imports cheaper and US exports pricier.
# Disputed/uncertain: whether the dollar rally has further to run (LMAX/ING/Morgan Stanley/Seymour disagree); size of EM damage; annual gain varies by date (7.9% on 24 Dec, 8.4% on 18 Dec).

CH = dict(pts=[(0, 98.24), (27, 95.84), (72, 100.46), (233, 98.83), (352, 106.47)], xmin=0, xmax=365, ymin=90, ymax=110, yt=[90, 95, 100, 105, 110], fmt='{:.1f}',
          xt=[(0, '31 DEC 25'), (72, '13 MAR'), (233, '21 AUG'), (352, '18 DEC')], top='US DOLLAR INDEX (DXY), SELECTED DATES',
          notes=[(27, 'JAN 27: 95.8', GRY, -90, 20), (72, 'MAR 13: 100.5', CRM, 90, 0), (233, 'AUG 21: 98.8', GRY, -90, 0)],
          sub='closing levels on the dates shown, joined by a line; the axis starts at 90')
def LC(text, k0, k1, **kw): return LN(text, **dict(CH, k0=k0, k1=k1, **kw))

S = finish([
# ---------------- hook
SC("Last year, the dollar was heading for its worst year since twenty seventeen. This year, it's heading for its best year since twenty twenty-two.",
   "Wait,\nwhat?", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='smug', pose='point'), prop='bills'),
N("The dollar index is up about seven point nine percent this year, as of the twenty-fourth of December, according to Reuters.", "US DOLLAR INDEX, 2026 SO FAR", 7.9, '+{:.1f}%', "as of 24 Dec 2026 (Reuters)", col=RED_, dur=2.6),
SC("While the dollar climbs, the euro is on track for its worst year since twenty fifteen. So what happened?",
   "Who's\nwinning?", who='host', mood='think', pose='point', other=dict(who='penny', mood='shocked', pose='shrug'), prop='globe'),
SL("This is the story of the dollar's comeback, who it helps, who it hurts, and what nobody knows yet.",
   [("THE DOLLAR'S", 100, WHT), ("COMEBACK", 130, GLD), ("2026", 110, RED_)], gap=1.0),
SC("Quick note. This is an explanation of the news, not a forecast. Where sources disagree, I'll say so, and I'll flag what's my own knowledge.",
   "Facts, not\nforecasts", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand')),
ST("Here's the plan. What a strong dollar means, the year in one chart, why it's rising, the winners and losers, and what's still unknown.", "IN THIS VIDEO",
   ["What a strong dollar means", "The year in one chart", "Why it's rising", "Winners and losers", "What nobody knows"], num=True, gap=1.0),
# ---------------- what is a strong dollar
SC("First, what does a strong dollar even mean? It just means one dollar buys more of other currencies than before.",
   "More euros\nper dollar", who='penny', mood='happy', pose='cheer', other=dict(who='host', mood='happy', pose='stand'), prop='bills'),
SC("To track it, people use the dollar index, called D X Y. It compares the dollar with a basket of six major currencies.",
   "A basket\nof six", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='bag'),
ST("The euro, yen, pound, Canadian dollar, Swedish krona and Swiss franc. As far as I know, the euro is the biggest piece by far.", "THE DOLLAR INDEX BASKET",
   ["Euro", "Japanese yen", "British pound", "Canadian dollar", "Swedish krona", "Swiss franc"], num=False, gap=0.7),
FL("And the dollar isn't just America's money. As far as I know, it's the main currency for oil, for global loans, and for central bank reserves.",
   [('oil', 'OIL\ntrade', 330, 330, BLU), ('loan', 'GLOBAL\nLOANS', 330, 760, GRN), ('res', 'BANK\nRESERVES', 1590, 540, GLD), ('usd', 'THE\nDOLLAR', 960, 540, RED_)],
   [('oil', 'usd', 'priced in', 1.4, BLU, -30), ('loan', 'usd', 'borrowed in', 2.8, GRN, 30), ('res', 'usd', 'held in', 4.4, GLD, -30)], top="THE DOLLAR AT THE CENTER"),
SC("So when the dollar moves a lot, it's felt far beyond America. Let's look at this year.",
   "Everyone\nfeels it", who='host', mood='worried', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='globe'),
# ---------------- the year in one chart
LC("The index began this year at ninety-eight point two four. By the twenty-seventh of January it had slid to ninety-five point eight, a low for the year.", 0, 27),
SC("So at first, the dollar looked weak. Remember, twenty twenty-five had been its worst year since twenty seventeen, as far as I know.",
   "Still\nweak...", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='stand'), prop='bills'),
SC("Then came the war. On the twenty-eighth of February, American and Israeli strikes on Iran began, and oil prices jumped.",
   "Oil\njumps!", who='host', mood='shocked', pose='point', other=dict(who='penny', mood='shocked', pose='stand'), prop='oil'),
LC("The dollar surged across the board, according to the market review at Babypips. By the thirteenth of March, the index was above one hundred.", 27, 72),
SC("Why the dollar? When the world gets scary, money tends to run to it. And America is a big energy exporter, as far as I know.",
   "Safe\nharbor", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='oil'),
LC("But the surge faded. By the twenty-first of August, the index was back under ninety-nine. Then the second chapter began.", 72, 233),
SC("According to Babypips, the real rally started in late August, when markets began betting that the Fed would raise rates, not cut them.",
   "Hikes?\nNot cuts?", who='penny', mood='shocked', pose='stand', other=dict(who='host', mood='smug', pose='point'), prop='bank'),
LC("From there it climbed. On the eighteenth of December the index closed at one hundred six point five, near its highest since March twenty twenty-five.", 233, 352),
N("Kitco and BeInCrypto both called it a twenty-one-month high. The dollar hadn't been this strong since March of twenty twenty-five.", "DOLLAR INDEX: STRONGEST IN", 21, '{:.0f} months', "highest since March 2025 (Kitco, BeInCrypto)", col=RED_, dur=2.2),
# ---------------- the Fed
SC("So let's talk about the Fed. Its rate decisions are the engine under this whole story.",
   "The engine", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand'), prop='bank'),
B("The Fed's top rate began the year at three point seven five, rose to four in September, and to four point two five in December.", "FED FUNDS RATE, UPPER LIMIT",
  [("Start of 2026", 3.75, GRN), ("After September", 4.0, GLD), ("After 9 Dec", 4.25, RED_)], fmt='{:.2f}', unit='%', max=4.8, bot="Federal Reserve target range, top end"),
FL("Here's the logic, as far as I know. Higher US rates pay more on dollar assets. So investors buy dollars, and that lifts the dollar.",
   [('r', 'US RATES\nRISE', 330, 540, GLD), ('b', 'INVESTORS\nBUY DOLLARS', 960, 540, BLU), ('d', 'DOLLAR\nRISES', 1590, 540, RED_)],
   [('r', 'b', 'more pay', 1.4, GLD, -45), ('b', 'd', 'more demand', 3.0, BLU, -45)], top="WHY RATES MOVE CURRENCIES"),
SC("Think of it like any price. When more people want dollars, the price of a dollar, measured in other currencies, goes up. It's supply and demand.",
   "Supply and\ndemand", who='penny', mood='think', pose='stand', other=dict(who='host', mood='smug', pose='point'), prop='bills'),
B("Compare central banks. The Fed's top rate is four point two five. Britain's is four. The European Central Bank's is two point seven five.", "POLICY RATES, DEC 2026",
  [("US Fed", 4.25, RED_), ("Bank of England", 4.0, GLD), ("European Central Bank", 2.75, BLU), ("Bank of Japan", 1.5, GRN)], fmt='{:.2f}', unit='%', max=5, bot="top of Fed range; ECB deposit rate"),
SC("Japan raised its rate to one point five percent, a thirty-one-year high. Yet the yen is still weak, because that's far below US rates.",
   "Still not\nenough", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='point'), prop='bank'),
N("One dollar buys about one hundred sixty-two yen, per Reuters on the twenty-fourth of December. Traders are watching for Japanese intervention.", "YEN PER US DOLLAR, 24 DEC 2026", 161.85, '{:.1f}', "yen per dollar (Reuters)", col=ORG, dur=2.8),
SC("Japan has acted before. According to our earlier video, the US and Japan reportedly stepped in together in July to support the yen. It didn't last.",
   "Reportedly\ntried", who='host', mood='worried', pose='point', other=dict(who='penny', mood='worried', pose='shrug'), prop='bank'),
SC("And more may be coming. The next Fed meeting is on the twenty-seventh of January, and every inflation report moves the odds.",
   "Watch the\ncalendar", who='host', mood='worried', pose='point', other=dict(who='penny', mood='shocked', pose='stand'), prop='bank'),
N("Reuters says markets see roughly an eighty-five percent chance of a January Fed hike, and two or three more hikes in twenty twenty-seven.", "ODDS OF A JANUARY FED HIKE", 85, '{:.0f}%', "as of 24 Dec 2026 (Reuters)", col=RED_, dur=2.6),
B("Twelve days earlier, Business Today put the odds of a January hike at seventy-one percent. So the odds have been rising.", "ODDS OF A JANUARY FED HIKE",
  [("12 Dec", 71, GLD), ("24 Dec", 85, RED_)], fmt='{:.0f}', unit='%', max=100, bot="Business Today (12 Dec); Reuters (24 Dec)"),
SC("Nobody knows if that will happen. Markets can be wrong, and the Fed says it decides meeting by meeting, as far as I know.",
   "Priced in,\nnot proven", who='host', mood='think', pose='shrug', other=dict(who='penny', mood='think', pose='stand'), prop='bank'),
SC("Remember why the Fed is hiking: inflation. The oil shock from the Iran war pushed prices up, and we covered that in an earlier video.",
   "Inflation,\nagain", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='point'), prop='fire'),
N("The ten-year Treasury yield has hovered around five percent. Kitco noted it ended the week of the eighteenth below five. That's a lot of interest.", "US 10-YEAR TREASURY YIELD, MID-DEC 2026", 5, 'about {:.0f}%', "around 5%, just under it on 18 Dec (Kitco)", col=ORG, dur=2.0),
SC("Who leads the Fed matters too. Kevin Warsh is chair, according to BeInCrypto, and he said the December hike was independent of the White House.",
   "Independent,\nhe says", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='bank'),
# ---------------- other fuel
ST("So three forces are pushing the dollar up. Fed hikes, a safe-haven bid in scary moments, and a resilient American economy.", "THREE FORCES",
   ["Fed hikes", "Safe-haven demand", "A resilient US economy"], num=True, gap=1.0),
SC("The safe-haven habit: when stocks get shaky, people tend to move into dollars. Reuters says that happened during several selloffs tied to artificial intelligence stocks.",
   "Run to\ncash", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='point'), prop='bag'),
SC("And growth: Reuters points to the AI investment boom and a resilient American economy as reasons investors keep favoring US assets.",
   "US assets\nfavored", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand'), prop='chip'),
TL("Put the year together. A low in January, the Iran war in February, a late-summer shift to rate hikes, and two Fed hikes since September.",
   [('27 JAN', 'Year low, 95.8', GRY), ('28 FEB', 'Iran war begins', RED_), ('LATE AUG', 'Rally starts', GLD), ('SEPT', 'Fed hikes to 4%', GLD), ('9 DEC', 'Fed hikes to 4.25%', RED_)], gap=1.4),
SC("A note on numbers. The gain was seven point nine percent on the twenty-fourth, but eight point four on the eighteenth. It depends on the day.",
   "Depends\non the day", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='bills'),
SC("By the fourteenth of December, the index hit its highest level since March twenty twenty-five. It had risen seven weeks in a row, according to BeInCrypto.",
   "Seven in\na row", who='penny', mood='shocked', pose='cheer', other=dict(who='host', mood='smug', pose='point'), prop='bills'),
N("The streak reached eight weeks, then ended around Christmas, says Twenty-Four Seven Wall Street. A long run, but not a promise of what comes next.", "WEEKLY DOLLAR GAINS IN A ROW", 8, '{:.0f}', "ended around Christmas week", col=ORG, dur=2.2),
# ---------------- scoreboard
N("The euro is the biggest loser. Reuters says it's on track to lose about eight point eight percent this year, its worst since twenty fifteen.", "EURO VS DOLLAR, 2026", 8.8, '-{:.1f}%', "worst year since 2015 (Reuters, 24 Dec)", col=RED_, dur=2.6),
B("In early November, one euro bought one dollar twelve cents. By the twenty-fourth of December, it bought about one dollar seven.", "DOLLARS PER EURO",
  [("9 Nov", 1.1223, GRN), ("12 Dec", 1.078, GLD), ("24 Dec", 1.0708, RED_)], fmt='${:.3f}', max=1.3, bot="Twenty-Four Seven Wall St; Business Today; Reuters"),
SC("Every exchange rate has two sides. When the dollar rises against the euro, the euro falls against the dollar. It's one story told from two angles.",
   "Two sides", who='host', mood='smug', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='globe'),
B("In early November, a hundred-euro hotel bill cost an American about one hundred twelve dollars. By Christmas Eve it was about one hundred seven.", "A 100-EURO HOTEL BILL, IN DOLLARS",
  [("9 Nov", 112.23, GRN), ("24 Dec", 107.08, RED_)], fmt='${:.0f}', max=130, bot="my arithmetic from the euro rates above"),
SC("As far as I know, the Danish krone is pegged to the euro, so it has weakened along with it. Sterling slipped to about one dollar twenty-eight.",
   "Krone\ntoo", who='host', mood='think', pose='shrug', other=dict(who='penny', mood='worried', pose='stand'), prop='bills'),
SL("But the dollar isn't winning against everything. A few currencies are holding up, and one has oil behind it.",
   [("NOT AGAINST", 100, WHT), ("EVERYTHING", 130, GLD)], gap=1.0),
SC("Among big developed currencies, Reuters says only the Norwegian crown is up this year, by about one point eight percent. Oil is up about fifty percent.",
   "Oil\ncountry", who='penny', mood='happy', pose='stand', other=dict(who='host', mood='smug', pose='point'), prop='oil'),
N("On Christmas Eve, China's yuan gained about zero point four percent after the US and China extended their trade truce. Reuters says it remains fragile.", "CHINESE YUAN VS DOLLAR, 24 DEC", 0.42, '+{:.2f}%', "after the truce extension (Reuters)", col=GRN, dur=2.2),
# ---------------- who it hurts
SL("Now the other side of the story. A strong dollar doesn't help everyone, and for some it's a heavy weight.",
   [("THE OTHER", 110, WHT), ("SIDE", 130, GLD)], gap=1.0),
SC("Many countries and companies borrow in dollars. As far as I know, a rising dollar makes those debts heavier in local money.",
   "Heavier\ndebts", who='host', mood='worried', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='debt'),
FL("Picture a company that earns pesos but owes dollars. If the peso falls, each dollar payment costs more pesos. Same loan, bigger bill.",
   [('lend', 'LENDER\nwants dollars', 330, 540, BLU), ('co', 'COMPANY\nearns pesos', 960, 540, GLD), ('fx', 'PESO FALLS\nbill grows', 1590, 540, RED_)],
   [('lend', 'co', 'dollar loan', 1.4, BLU, 45), ('co', 'lend', 'pays in dollars', 2.8, GLD, 45), ('fx', 'co', 'costs more pesos', 4.4, RED_, -45)], top="WHY A STRONG DOLLAR HURTS BORROWERS"),
SC("This isn't new. As far as I know, the dollar also surged in the early nineteen eighties, and Latin America's debt crisis is often linked to it.",
   "Not the\nfirst time", who='penny', mood='think', pose='stand', other=dict(who='host', mood='think', pose='point'), prop='debt'),
N("In mid-December, Indonesia's rupiah hit a record low. Reuters reported eighteen thousand four hundred and forty rupiah per dollar.", "INDONESIAN RUPIAH PER US DOLLAR", 18440, '{:,.0f}', "a record low, mid-Dec 2026 (Reuters)", col=RED_, dur=2.8),
SC("The Singapore dollar hit a one-year low too. UOB analysts pointed to widening rate gaps and another half point of Fed hikes expected next year.",
   "Asia\nfeels it", who='host', mood='worried', pose='point', other=dict(who='penny', mood='shocked', pose='stand'), prop='globe'),
N("In Latin America, ING said the Colombian peso fell close to ten percent in the two weeks after the tenth of November.", "COLOMBIAN PESO VS DOLLAR, 10-25 NOV", 10, '-{:.0f}%', "close to 10% (ING FX Daily, 25 Nov)", col=RED_, dur=2.2),
SC("To be fair, damage isn't uniform. One report found an emerging-market currency index slipped just zero point one percent that day. Pressure, not panic.",
   "Pressure,\nnot panic", who='host', mood='think', pose='shrug', other=dict(who='penny', mood='think', pose='stand'), prop='globe'),
SC("So why not stop borrowing in dollars? Often it's hard. Lenders want dollars, and local bond markets can be small. That's my own summary.",
   "Not so\neasy", who='penny', mood='think', pose='shrug', other=dict(who='host', mood='think', pose='stand'), prop='debt'),
FL("Oil is priced in dollars, as far as I know. So a stronger dollar makes fuel costlier for importing countries, on top of the war's jump.",
   [('d', 'STRONGER\nDOLLAR', 330, 540, RED_), ('o', 'OIL COSTS MORE\nIN LOCAL MONEY', 960, 540, BLU), ('i', 'IMPORTERS\nPAY MORE', 1590, 540, GLD)],
   [('d', 'o', 'oil priced in $', 1.4, RED_, -45), ('o', 'i', 'bigger bills', 3.0, BLU, -45)], top="WHY OIL IMPORTERS FEEL IT"),
SC("It's also a dilemma for central banks abroad. A weak currency makes imports pricier and can push inflation up, even when growth is soft.",
   "Tough\ncall", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='shrug'), prop='bank'),
# ---------------- gold, winners and losers
N("Gold often moves the other way. Spot gold was about thirty-six fifty an ounce on the eighteenth of December, down two percent that week, Kitco reported.", "SPOT GOLD, 18 DEC 2026", 3652, '${:,.0f}', "per ounce, down 2% on the week (Kitco)", col=ORG, dur=2.6),
SC("The World Gold Council says a two percent dollar rise can knock around three percent off gold. That's a rule of thumb, not a law.",
   "Rule of\nthumb", who='penny', mood='think', pose='shrug', other=dict(who='host', mood='smug', pose='point'), prop='gold'),
CP("Overall, a strong dollar makes foreign trips and imports cheaper for Americans. But American exporters find their goods pricier abroad.",
   ("A STRONG DOLLAR HELPS", ["Americans traveling", "Importers", "Holders of dollars"], GRN), ("A STRONG DOLLAR HURTS", ["US exporters", "Dollar borrowers", "Oil importers"], RED_), top="WINNERS AND LOSERS, BROADLY", gap=1.2),
SC("Think of an American tractor maker. If the dollar rises, its tractors cost more in euros, so foreign buyers may look elsewhere. That's my own simple example.",
   "Pricey\ntractors", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='factory'),
SC("There's a flip side. A strong dollar can help cool inflation at home, as far as I know, because imported goods get cheaper. Economists weigh both effects.",
   "Cheaper\nimports", who='penny', mood='happy', pose='shrug', other=dict(who='host', mood='smug', pose='point'), prop='ship'),
SL("So a strong dollar is a mixed bag. Cheaper imports at home, pricier exports abroad, and heavier debts for borrowers.",
   [("A MIXED", 110, WHT), ("BAG", 140, GLD)], gap=1.0),
SC("Twenty-Four Seven Wall Street says January guidance from multinational companies will show how much it bites. That's one date to watch.",
   "Earnings\nwill tell", who='host', mood='think', pose='point', other=dict(who='penny', mood='think', pose='stand'), prop='factory'),
# ---------------- what nobody knows
SC("So where does the dollar go from here? Honestly, the professionals disagree.",
   "Nobody\nknows", who='penny', mood='think', pose='shrug', other=dict(who='host', mood='think', pose='stand'), prop='globe'),
CP("LMAX says the hawkish mood looks fully priced in. Morgan Stanley's Serena Tang calls a stronger dollar out-of-consensus, and Tim Seymour expects a weaker one.",
   ("MORE STRENGTH?", ["Morgan Stanley: Tang", "ING: not lower", "before Q2 2027"], GRN), ("LIMITED OR WEAKER?", ["LMAX: gains limited", "Seymour: weaker,", "oil surplus"], RED_), top="PROFESSIONALS DISAGREE", gap=1.3),
SC("There's another risk. Bank of America's December fund manager survey called being long the dollar the most crowded trade since January twenty twenty-three.",
   "Crowded\ntrade", who='host', mood='worried', pose='point', other=dict(who='penny', mood='shocked', pose='stand'), prop='bag'),
SC("Crowded trades can unwind fast. Or they can keep going for a long time. History shows both, and nobody knows which one this will be.",
   "Fast or\nslow?", who='penny', mood='worried', pose='shrug', other=dict(who='host', mood='think', pose='stand'), prop='bag'),
ST("Here's what to watch. The Fed's meeting on the twenty-seventh of January, the next inflation data, January company earnings, oil prices, and any move by Japan.", "WHAT TO WATCH",
   ["Fed meeting, 27 January", "Next inflation data", "January company earnings", "Oil prices", "Japan's next move"], num=False, gap=1.1),
SC("Why does it matter if you don't trade currencies? Because a strong dollar touches fuel prices, travel costs, company profits, and the debts of whole countries.",
   "It touches\neverything", who='host', mood='think', pose='point', other=dict(who='penny', mood='worried', pose='stand'), prop='globe'),
SC("It also ties together stories we've covered lately: Fed hikes, the weak yen, the squeezed euro. They're all parts of one big picture.",
   "One big\npicture", who='penny', mood='think', pose='stand', other=dict(who='host', mood='smug', pose='point'), prop='bank'),
CP("Here's the balance. The facts are clear: a big dollar year. The causes are partly known. The future isn't.",
   ("WHAT WE KNOW", ["Dollar up about 8%", "Euro down about 9%", "Fed hiked twice since Sept"], GRN), ("WHAT WE DON'T", ["If the Fed hikes more", "If the rally continues", "How badly debtors suffer"], GRY), top="KNOWN AND UNKNOWN", gap=1.3),
SC("To be clear, this is an explanation of the news, not investment advice and not a prediction. Nobody knows what happens next, including me.",
   "Not advice!", who='host', mood='smug', pose='point', other=dict(who='penny', mood='happy', pose='stand')),
ST("Quick recap. A weak start, an oil-shock surge, a Fed that turned to hikes, and a world that borrows in dollars.", "THE STORY IN FIVE LINES",
   ["Jan: dollar hits its 2026 low", "Feb: Iran war, dollar jumps", "Sept and Dec: Fed hikes", "Euro down about 9% for the year", "Debtors and exporters feel it"], num=True, gap=0.9),
SC("That's the story. If you enjoyed it, subscribe, and tell us in the comments which economic worry to draw next. See you soon.",
   "Thanks for\nwatching!", who='penny', mood='happy', pose='cheer', other=dict(who='host', mood='happy', pose='cheer'), prop='gold'),
])

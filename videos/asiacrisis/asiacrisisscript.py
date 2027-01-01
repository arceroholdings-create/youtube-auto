import sys; sys.path.insert(0, '/root/fin'); sys.path.insert(0, '/root/emp')
from finhelp import *

# Facts (checked 1 Jan 2027). Sources (web search + page reads):
# Goldman Sachs history page "1997 Asia financial crisis": private net inflows US$40.5bn (1994) -> US$93bn (1996); short-term external debt of banks/firms swelled; pegged exchange rates;
#   Thailand floated 2 Jul 1997, Philippines peso 12 Jul, Malaysia ringgit 14 Jul, Indonesia rupiah 14 Aug; by Jan 1998 vs Jul 1997: baht -56%, peso -41%, ringgit -46%, rupiah -81%;
#   won -55% by late Dec 1997; emergency support ~US$110bn; US pressed foreign banks to renew credits to Korea; Korea's first sovereign bond US$4bn Apr 1998 (raised reserves);
#   "production collapsed and unemployment spiked"; stabilisation only in 1999; causes: sudden reversal of expectations + weak governance/supervision + credit, stock and real-estate bubbles.
# Peinhardt, Open International Political Economy ch.14 (pressbooks): baht fell 16% on the day and over 50% in the following year; Thai reserves drawn down defending the dollar peg;
#   stock-market falls 1997-98: Indonesia 80%, Malaysia 74%, Philippines 54%, Thailand 42%, S.Korea 29% (Lairson & Skidmore); Korea poverty 3.0% (1997) -> 6.4% -> 7.5% (end 1998);
#   Indonesia inflation 58% in 1998; Thailand closed 50+ financial institutions, GDP growth nearly 4% in 1999; Korea back to growth 1999-2000; budgets mostly in surplus, inflation low, saving high;
#   causes disputed (mismanagement + speculation; cronyism/weak regulation; capital flight linked to IMF-urged liberalisation; "unregulated speculators").
# Federal Reserve History essay "Asian Financial Crisis" (2013): pressure on the baht, Thai reserves substantially depleted; risks of short-maturity foreign borrowing masked by pegs, firms' local-currency
#   debts jumped when pegs failed; Hong Kong survived several attacks on its dollar peg, first triggered global stock sell-offs; Korea short-term bank loans rollover meeting 24 Dec 1997 at NY Fed, restructuring done Apr 1998;
#   causes: rapid credit growth, weak supervision, overheating real estate; crisis "caught market participants and policymakers by surprise"; Brazil and Russia under pressure in 1998.
# RBA RDP 9805 (Goldstein & Hawkins, May 1998): baht forced to float 2 Jul after pressure intensified in May; Thai forward-market defence peaked at US$24bn; rupiah at one stage a fifth of June 1997 value;
#   won lost half its value by the low point; ringgit and peso down ~40% at lows; Thai stocks fell >60% from early-1994 peak before the crisis; Table 3 packages (total/IMF, US$bn): Thailand 17/3.9 (20 Aug 97),
#   Indonesia 35/9.9 (5 Nov 97), Korea 58/20.9 (4 Dec 97); Table 2 consensus 1998 growth forecasts June 1997 -> April 1998: Indonesia +7.6 -> -6.3, Thailand +5.9 -> -4.1, Korea +6.1 -> -1.6, "most severe of the 1990s";
#   Taiwan let its currency go 20 Oct 1997; tracking of the US dollar raised real exchange rates vs the yen, RBA calls the misalignment 'quite modest'; Mahathir threatened controls (not implemented as of May 1998).
# Today (from this channel's own research for the previous video, dollar, sources Reuters via Zawya/Business Recorder, Finimize): DXY +7.9% in 2026 as of 24 Dec 2026, best since 2022; rupiah record low 18,440 per dollar (16 Dec);
#   UOB: another 50bp of rate hikes in 2027 pressuring Asia; MSCI EM currency index slipped only ~0.1% on 10 Dec ('pressure, not panic'); LMAX: further dollar gains 'increasingly limited'; Morgan Stanley's Serena Tang: stronger dollar is the out-of-consensus view.
# OWN KNOWLEDGE (flagged in speech with 'as far as I know'): Suharto resigned May 1998; Indonesia's 1998 GDP fell roughly 13%; Russia defaulted Aug 1998; Malaysia imposed capital controls Sep 1998;
#   many Asian countries later built bigger reserves and float more; many global loans are in dollars; the baht was about 25 per dollar before the float (used only as a rounded example, not a claim).
# Disputed: causes (fundamentals vs panic vs IMF), effect of Malaysian controls, currency-fall sizes differ by source (GS vs RBA), comparison with today.

def C(text, say, w='penny', m='happy', p='stand', ow='host', om='think', op='point', prop=None, label=None):
    kw = dict(who=w, mood=m, pose=p, other=dict(who=ow, mood=om, pose=op))
    if prop: kw['prop'] = prop
    if label: kw['prop_label'] = label
    return SC(text, say, **kw)

S = finish([
# ---------------- hook
C("Almost thirty years ago, a run on one small currency became a crisis that swept across Asia. And today, the dollar is strong again.",
  "Uh oh.\nAgain?", w='penny', m='shocked', p='stand', ow='host', om='smug', op='point', prop='globe'),
N("In July nineteen ninety-seven, Thailand's currency, the baht, lost more than half its value within a year, according to one economics textbook.",
  "THE THAI BAHT, AFTER 2 JULY 1997", 50, 'over -{:.0f}%', "in the following year (Peinhardt, Open IPE)", col=RED_, dur=2.6),
C("Then the panic spread to Indonesia, South Korea, Malaysia and the Philippines. Production collapsed, and unemployment spiked.",
  "Domino\neffect", w='host', m='worried', p='point', ow='penny', om='shocked', op='shrug', prop='factory'),
SL("This is the story of Asia's currency crisis of nineteen ninety-seven, how it happened, and why people bring it up today.",
   [("ASIA'S", 110, WHT), ("CURRENCY CRASH", 120, GLD), ("1997", 120, RED_)], gap=1.0),
C("Quick note. This explains history. It's not a forecast, and where experts disagree, I'll say so. I'll also flag what comes from my own memory.",
  "History,\nnot advice", w='host', m='smug', p='point', ow='penny', om='happy', op='stand'),
ST("Here's the plan. The boom, the cracks, the day the baht broke, the domino effect, the rescue and the blame, and the echoes today.", "IN THIS VIDEO",
   ["The boom", "The cracks", "The day the baht broke", "The domino effect", "The rescue and the blame", "Echoes today"], num=True, gap=1.0),
# ---------------- primer
C("First, a quick refresher. An exchange rate is just the price of one currency in another.",
  "A price\ntag", w='penny', m='think', p='point', ow='host', om='smug', op='stand', prop='bills'),
C("Say one dollar buys twenty-five baht today, and fifty tomorrow. Same dollar, twice the baht. That means the baht has become weaker.",
  "Same dollar,\ntwice the baht", w='host', m='smug', p='point', ow='penny', om='think', op='stand'),
FL("A weaker currency makes imports and foreign debts cost more. But it can make exports cheaper. Remember both sides, because this story has both.",
   [('w', 'WEAKER\nCURRENCY', 330, 540, RED_), ('i', 'IMPORTS AND\nFOREIGN DEBTS\nCOST MORE', 1500, 330, ORG), ('e', 'EXPORTS\nGET CHEAPER', 1500, 750, GRN)],
   [('w', 'i', '', 1.3, RED_), ('w', 'e', '', 2.8, GRN)], top="WHAT A WEAKER CURRENCY DOES"),
# ---------------- the boom
C("Now picture Asia in the early nineteen nineties. Thailand, Indonesia, Malaysia and South Korea were booming. Factories, roads and skyscrapers were going up everywhere.",
  "Asian\ntigers!", w='penny', m='happy', p='cheer', ow='host', om='smug', op='point', prop='factory'),
C("Foreign investors loved it. They poured money in, hoping for better returns than at home. Local banks and companies happily borrowed it.",
  "Money,\nmoney!", w='host', m='smug', p='point', ow='penny', om='happy', op='cheer', prop='bag'),
B("Private money flowing into the region rose from about forty billion dollars in nineteen ninety-four to ninety-three billion in nineteen ninety-six, says Goldman Sachs.",
  "PRIVATE CAPITAL INFLOWS TO THE REGION", [("1994", 40.5, ORG), ("1996", 93, RED_)], fmt='${:.1f}', unit='bn', max=105, bot="US$ billion, net private inflows; Goldman Sachs"),
C("Investors called it the Asian miracle. Almost nobody asked how long it could last, or what it was built on.",
  "Miracle?", w='host', m='think', p='shrug', ow='penny', om='happy', op='cheer', prop='gold'),
FL("Here's the chain. Foreign lenders lend dollars to local banks. Local banks lend to property developers and factories. If the currency falls, the chain gets yanked.",
   [('f', 'FOREIGN\nLENDERS', 330, 540, BLU), ('b', 'LOCAL\nBANKS', 960, 540, GLD), ('d', 'PROPERTY AND\nFACTORIES', 1590, 540, GRN)],
   [('f', 'b', 'dollar loans', 1.3, BLU), ('b', 'd', 'local loans', 2.8, GLD)], top="HOW THE MONEY FLOWED"),
C("Much of that borrowing was foreign and short term. In Korea, banks often borrowed short to fund long industrial projects. That was the fuse.",
  "A short\nfuse", w='penny', m='worried', p='shrug', ow='host', om='worried', op='point', prop='debt'),
FL("The second ingredient was pegs. Many Asian governments tied their currencies to the US dollar, at a fixed rate.",
   [('c', 'LOCAL CURRENCY\nbaht, won, rupiah', 440, 540, GLD), ('d', 'US DOLLAR', 1500, 540, GRN)], [('c', 'd', 'fixed rate', 1.5, GLD, -45)], top="A PEG"),
C("Borrowers felt safe. A fixed rate seemed to remove the risk of borrowing dollars. The Federal Reserve later said the pegs had masked that risk.",
  "What could\ngo wrong?", w='penny', m='smug', p='cheer', ow='host', om='worried', op='point', prop='bank'),
C("Many of those currencies tracked the dollar, so when it rose against the yen, they rose too. That made Asian exports pricier.",
  "Pricey\nexports", w='host', m='think', p='shrug', ow='penny', om='think', op='stand', prop='ship'),
# ---------------- the cracks
SL("Australia's central bank judged that effect fairly modest, though. It was one ingredient among several, not the whole story. Still, export growth slowed, and deficits grew.",
   [("ONE INGREDIENT,", 100, WHT), ("NOT THE WHOLE STORY", 80, GLD)], gap=1.0),
N("Cracks appeared. In Thailand, stocks had already fallen over sixty percent from their early nineteen ninety-four peak, before the currency crisis even began.",
  "THAI STOCKS, EARLY 1994 PEAK TO 1997", 60, 'over -{:.0f}%', "before the currency crisis began (Reserve Bank of Australia)", col=RED_, dur=2.4),
C("Money had also flooded into property. The Fed later blamed rapid credit growth, weak supervision, and overheating real estate markets.",
  "Bubble\nvibes", w='host', m='worried', p='point', ow='penny', om='shocked', op='stand', prop='house'),
C("By spring nineteen ninety-seven, investors were betting against the baht. Pressure intensified in May. Thailand's central bank fought back.",
  "Bet against\nthe baht", w='penny', m='worried', p='stand', ow='host', om='think', op='point', prop='bank'),
SL("Traders smelled weakness. If the peg broke, the baht would drop, and anyone who had sold baht early would come out ahead. So many sold.",
   [("TRADERS SMELL", 90, WHT), ("WEAKNESS", 130, RED_)], gap=1.0),
FL("Here's how defending a peg works. Traders sell baht. The central bank must buy baht, using its dollar reserves. And the reserves keep shrinking.",
   [('t', 'TRADERS\nSELL BAHT', 500, 360, ORG), ('c', 'CENTRAL BANK\nBUYS BAHT', 1420, 360, BLU), ('r', 'DOLLAR\nRESERVES\nSHRINK', 1420, 760, RED_)],
   [('t', 'c', '', 1.3, ORG), ('c', 'r', 'spends dollars', 2.6, BLU), ('r', 't', 'pressure grows', 3.9, RED_)], top="DEFENDING A PEG"),
N("Including forward deals, Thailand's defence of the baht peaked at about twenty-four billion dollars, says the Reserve Bank of Australia.",
  "THAILAND'S DEFENCE OF THE PEG", 24, '${:.0f}bn', "peak forward-market position, US$ (Reserve Bank of Australia)", col=ORG, dur=2.4),
C("The Fed says Thailand's reserves ended up substantially depleted. Defending a peg is like holding a beach ball underwater. It works, until your arms give out.",
  "Arms\ngetting tired", w='host', m='think', p='shrug', ow='penny', om='worried', op='stand', prop='gold'),
# ---------------- the day the baht broke
C("On the second of July nineteen ninety-seven, Thailand gave up. It let the baht float, meaning the market, not the government, would now set its price.",
  "The peg\nsnaps!", w='penny', m='shocked', p='shrug', ow='host', om='worried', op='point', prop='bank'),
SL("That day the baht fell about sixteen percent. Over the following year, it lost more than half its value.",
   [("2 JULY 1997", 100, GLD), ("THE BAHT", 110, WHT), ("FALLS 16%", 120, RED_)], gap=1.0),
C("Think of a Thai family that day. Imported goods suddenly cost more, and any loan in dollars suddenly weighed more. All in one morning.",
  "Bad\nmorning", w='host', m='worried', p='shrug', ow='penny', om='shocked', op='stand', prop='debt'),
TL("Within weeks, the dominoes fell. The Philippine peso went on the twelfth of July, Malaysia's ringgit two days later, and Indonesia's rupiah in mid August.",
   [('MAY 1997', 'Pressure on the baht', ORG), ('2 JUL', 'Baht floats', RED_), ('12 JUL', 'Philippine peso', GLD), ('14 JUL', 'Malaysian ringgit', GLD), ('14 AUG', 'Indonesian rupiah', GLD)], gap=1.3),
FL("Why did it spread? Investors asked a scary question: who else looks like Thailand? Economists call that contagion.",
   [('t', 'THAILAND\nBREAKS', 330, 540, RED_), ('q', 'INVESTORS ASK:\nWHO IS NEXT?', 960, 540, GLD), ('s', 'SIMILAR\nCOUNTRIES\nGET SOLD', 1590, 540, ORG)],
   [('t', 'q', '', 1.3, RED_), ('q', 's', 'contagion', 2.8, GLD)], top="CONTAGION"),
C("South Korea came under heavy pressure that autumn. The won fell sharply in November and December, and by its low point had lost half its value.",
  "Korea's\nturn", w='host', m='worried', p='point', ow='penny', om='shocked', op='shrug', prop='factory'),
FL("Why does a falling currency hurt so much? Many firms owed dollars but earned local money, so a fall makes the debt bigger.",
   [('c', 'CURRENCY\nFALLS', 330, 540, RED_), ('d', 'DOLLAR DEBT\nGETS HEAVIER', 960, 540, ORG), ('f', 'FIRMS AND\nBANKS\nSTRUGGLE', 1590, 540, GLD)],
   [('c', 'd', '', 1.3, RED_), ('d', 'f', '', 2.8, ORG)], top="WHY A FALL HURTS"),
C("Here's an example. You borrowed one hundred dollars and earn baht. If the baht loses half its value, you need twice as many baht to repay.",
  "Same debt,\ntwice the pain", w='penny', m='worried', p='shrug', ow='host', om='think', op='point', prop='bills'),
B("At the lows, the rupiah was worth a fifth of its old value. The won and baht lost about half. The ringgit and peso, forty percent.",
  "CURRENCY FALL AT THE LOWS VS THE DOLLAR (APPROX.)", [("Rupiah", 80, RED_), ("Won", 50, ORG), ("Baht", 50, ORG), ("Ringgit", 40, GLD), ("Peso", 40, GLD)],
  fmt='-{:.0f}', unit='%', max=100, bot="Reserve Bank of Australia; Goldman Sachs gives slightly different figures"),
C("Hong Kong fought off several attacks on its peg to the dollar, and held. The first attack helped set off stock market sell-offs around the world.",
  "Hong Kong\nheld!", w='host', m='smug', p='point', ow='penny', om='cheer' if False else 'happy', op='cheer', prop='globe'),
# ---------------- the rescue
SL("Taiwan let its currency slide on the twentieth of October. The pressure kept moving from one country to the next.",
   [("TAIWAN", 110, WHT), ("20 OCTOBER 1997", 90, GLD), ("CURRENCY SLIDES", 90, RED_)], gap=1.0),
C("Countries turned to the International Monetary Fund, a kind of emergency lender for governments. Thailand's package, agreed in August, was seventeen billion dollars in total.",
  "Call the\nIMF", w='penny', m='worried', p='stand', ow='host', om='think', op='point', prop='bank'),
B("Indonesia's package, in November, was thirty-five billion. South Korea's, on the fourth of December, was fifty-eight billion. The IMF itself provided about twenty-one billion of that.",
  "RESCUE PACKAGES, US$ BILLION (TOTAL)", [("Thailand", 17, GLD), ("Indonesia", 35, ORG), ("South Korea", 58, RED_)], fmt='${:.0f}', unit='bn', max=65,
  bot="total incl. other lenders; IMF share 3.9 / 9.9 / 20.9 (Reserve Bank of Australia)"),
C("To keep investors from leaving, countries raised interest rates. That makes a currency more attractive. But it also makes loans pricier for firms that are already struggling.",
  "Rates up,\nouch", w='host', m='worried', p='shrug', ow='penny', om='worried', op='stand', prop='debt'),
CP("Aid came with conditions: higher rates, tighter budgets and bank reforms. Defenders said it restored trust. Critics said it deepened the slump.",
   ("WHAT SUPPORTERS SAID", ["Restore trust", "Fix weak banks", "Tighter budgets"], GRN), ("WHAT CRITICS SAID", ["Rates hurt firms", "Deeper slump", "Opening up backfired"], RED_), top="THE IMF DEBATE", gap=1.3),
C("Korea stabilized only after a deal. On the twenty-fourth of December, major banks agreed to roll over their short-term loans, after the United States pressed them to.",
  "Phew,\nfor now", w='penny', m='happy', p='cheer', ow='host', om='smug', op='point', prop='bank'),
C("Rolling over a loan just means the lender agrees to extend it, instead of demanding cash back. Without that, Korea's banks could have run short of dollars.",
  "Loan\nextension", w='host', m='think', p='point', ow='penny', om='think', op='stand', prop='debt'),
# ---------------- the damage
B("Stock markets crashed too. From nineteen ninety-seven to ninety-eight, Indonesia's fell about eighty percent, Malaysia's seventy-four, the Philippines' fifty-four, Thailand's forty-two, Korea's twenty-nine.",
  "STOCK MARKET FALLS, 1997-98", [("Indonesia", 80, RED_), ("Malaysia", 74, RED_), ("Philippines", 54, ORG), ("Thailand", 42, ORG), ("South Korea", 29, GLD)],
  fmt='-{:.0f}', unit='%', max=100, bot="Lairson and Skidmore, as cited in Peinhardt (Open IPE)"),
CP("Forecasters slashed their outlook for nineteen ninety-eight. Indonesia went from plus seven point six percent growth to minus six point three. Thailand and Korea were cut too.",
   ("JUNE 1997 FORECAST", ["Indonesia +7.6%", "Thailand +5.9%", "South Korea +6.1%"], GRN), ("APRIL 1998 FORECAST", ["Indonesia -6.3%", "Thailand -4.1%", "South Korea -1.6%"], RED_),
   top="GROWTH FORECASTS FOR 1998", gap=1.2),
C("The Reserve Bank of Australia called those cuts the most severe of the nineties. As far as I know, Indonesia's economy actually shrank about thirteen percent.",
  "Ouch.", w='penny', m='shocked', p='shrug', ow='host', om='worried', op='stand', prop='factory'),
N("In South Korea, the poverty rate more than doubled, from three percent in nineteen ninety-seven to seven and a half percent by the end of nineteen ninety-eight.",
  "SOUTH KOREA POVERTY RATE", 7.5, '{:.1f}%', "end of 1998; it was 3.0% in 1997 (Peinhardt, Open IPE)", col=RED_, dur=2.4),
N("In Indonesia, inflation hit fifty-eight percent in nineteen ninety-eight. When a currency collapses, imported goods get expensive fast.",
  "INDONESIA INFLATION, 1998", 58, '{:.0f}%', "per year (Peinhardt, Open IPE)", col=RED_, dur=2.4),
C("In Indonesia, the crisis turned political. President Suharto, in power for over thirty years, resigned in May nineteen ninety-eight, as far as I know.",
  "End of an\nera", w='host', m='think', p='point', ow='penny', om='shocked', op='stand', prop='bills'),
TL("Here's the rescue timeline. The baht floated in July. Korea's package came in December, its banks got relief, and it sold bonds in April.",
   [('2 JUL 97', 'Baht floats', RED_), ('4 DEC 97', 'Korea rescue agreed', GLD), ('24 DEC 97', 'Korean banks get relief', BLU), ('APR 98', 'Korea sells US$4bn bonds', GRN)], gap=1.4),
C("The shock didn't stay in Asia. The Fed says Brazil and Russia faced pressure in nineteen ninety-eight. As far as I know, Russia defaulted that August.",
  "Spreading\nfurther", w='penny', m='worried', p='stand', ow='host', om='worried', op='point', prop='globe'),
# ---------------- blame
C("So who's to blame? Economists still argue about it. Let's walk through the main views.",
  "Whodunit?", w='host', m='think', p='point', ow='penny', om='think', op='shrug'),
CP("One view says weak foundations: fast credit growth, weak bank supervision, cronyism. Another says sudden panic, with lenders and investors all rushing for the exit.",
   ("WEAK FOUNDATIONS", ["Rapid credit growth", "Weak bank supervision", "Cronyism, some say"], ORG), ("SUDDEN PANIC", ["Short-term loans pulled", "Everyone rushes out", "Speculative attacks"], RED_), top="TWO EXPLANATIONS", gap=1.3),
C("Here's the puzzle. Budgets were mostly in surplus, inflation was low and saving was high, says one textbook. The economies looked healthy, even as weaknesses built up.",
  "Healthy...\non paper", w='penny', m='think', p='shrug', ow='host', om='think', op='point', prop='bank'),
FL("Some economists compare it to a bank run on a whole country. If everyone expects others to leave, everyone rushes first, and the fear comes true.",
   [('f', 'FEAR:\nOTHERS WILL\nPULL OUT', 330, 540, ORG), ('r', 'EVERYONE\nRUSHES OUT', 960, 540, GLD), ('c', 'CRISIS\nARRIVES', 1590, 540, RED_)],
   [('f', 'r', '', 1.3, ORG), ('r', 'c', 'fear comes true', 2.8, GLD)], top="A RUN ON A COUNTRY"),
C("The IMF drew fire too. Critics blamed its push to open capital markets, and its high interest rates. Defenders say the reforms were needed.",
  "Two\nstories", w='host', m='think', p='shrug', ow='penny', om='think', op='shrug', prop='bank'),
SL("Both sides have evidence. Economists still argue about how much the rescue helped, and how much the harsh reforms hurt in the short run.",
   [("BOTH SIDES", 110, WHT), ("HAVE EVIDENCE", 110, GLD)], gap=1.0),
C("Malaysia took another path. Its prime minister, Mahathir, blamed speculators and threatened to impose controls on foreign exchange trading.",
  "Going\nsolo", w='penny', m='think', p='point', ow='host', om='think', op='stand', prop='gold'),
SL("As far as I know, Malaysia did impose capital controls in September nineteen ninety-eight. Whether that helped its recovery is still debated among economists.",
   [("MALAYSIA, 1998", 90, GRY), ("CAPITAL CONTROLS", 100, GLD), ("STILL DEBATED", 90, RED_)], gap=1.0),
# ---------------- recovery and lessons
C("Recovery came, slowly. Thailand closed over fifty financial institutions, reformed its rules, and grew nearly four percent in nineteen ninety-nine. ",
  "Back on\nits feet", w='penny', m='happy', p='cheer', ow='host', om='smug', op='point', prop='factory'),
SL("Korea returned to growth by nineteen ninety-nine or two thousand. Goldman Sachs says stability across the region only came in nineteen ninety-nine.",
   [("STABILITY", 110, WHT), ("ONLY IN 1999", 120, GLD)], gap=1.0),
C("Korea's government even sold four billion dollars of global bonds in April nineteen ninety-eight, its first ever, to rebuild its reserves.",
  "Rebuilding\nthe cushion", w='host', m='smug', p='point', ow='penny', om='happy', op='stand', prop='bag'),
ST("Three lessons people often draw. Short-term foreign debt is a fuse. Rigid pegs can hide risk. And, as far as I know, many countries built bigger reserves.", "LESSONS PEOPLE DRAW",
   ["Short-term foreign debt is a fuse", "Rigid pegs can hide risk", "Big reserves are a cushion"], num=True, gap=1.4),
SL("The big idea in one line. Borrowing in someone else's currency works fine, until the exchange rate moves.",
   [("BORROWING IN", 80, GRY), ("SOMEONE ELSE'S", 90, WHT), ("CURRENCY", 110, GLD), ("WORKS... UNTIL IT DOESN'T", 70, RED_)], gap=1.0),
# ---------------- today
C("Now, the mirror. In our last video, we saw the dollar index up about seven point nine percent this year, as of the twenty-fourth of December.",
  "Sound\nfamiliar?", w='penny', m='worried', p='point', ow='host', om='think', op='point', prop='bills'),
N("That's the dollar's best year since twenty twenty-two, says Reuters. Last year, it was heading for its worst year since twenty seventeen.",
  "US DOLLAR INDEX, 2026 SO FAR", 7.9, '+{:.1f}%', "as of 24 Dec 2026 (Reuters)", col=RED_, dur=2.4),
N("And in mid December, Indonesia's rupiah hit a record low, about eighteen thousand four hundred forty per dollar, Reuters reported.",
  "THE RUPIAH, RECORD LOW", 18440, '{:,.0f}', "rupiah per US dollar, mid-Dec 2026 (Reuters)", col=RED_, dur=2.4),
C("Bank UOB said another fifty basis points of rate hikes in twenty twenty-seven would keep the pressure on Asia. So, is this nineteen ninety-seven again?",
  "1997 2.0?", w='host', m='worried', p='point', ow='penny', om='shocked', op='shrug', prop='globe'),
CP("Echoes: a strong dollar, rising US rates, weaker Asian currencies. Differences: many countries now float, and reserves are bigger, as far as I know.",
   ("ECHOES", ["Strong dollar", "Rising US rates", "Weaker Asian currencies"], ORG), ("DIFFERENCES", ["Many now float", "Bigger reserves (my knowledge)", "Strain so far, not panic"], GRN), top="1997 VS NOW", gap=1.3),
N("So far, it looks like pressure, not panic. On the tenth of December, an emerging-market currency index slipped only zero point one percent, Finimize reported.",
  "EMERGING-MARKET CURRENCY INDEX, 10 DEC", 0.1, '-{:.1f}%', "one-day move (Finimize)", col=ORG, dur=2.0),
C("That is just one day, though. It says little about what comes next. Pressure can build slowly, and then show up fast.",
  "One day\nonly", w='host', m='worried', p='shrug', ow='penny', om='think', op='stand'),
FL("Many loans around the world are in dollars, as far as I know. So when the dollar rises, those debts get heavier. ",
   [('u', 'DOLLAR\nRISES', 330, 540, GRN), ('d', 'DOLLAR DEBTS\nGET HEAVIER', 960, 540, ORG), ('b', 'BORROWERS\nSTRAIN', 1590, 540, RED_)],
   [('u', 'd', '', 1.3, GRN), ('d', 'b', '', 2.8, ORG)], top="WHY A STRONG DOLLAR SQUEEZES"),
C("Countries borrowing mostly in their own currency face less of this risk. That's a big part of the difference from nineteen ninety-seven, as I understand it.",
  "Own-currency\ndebt", w='penny', m='think', p='point', ow='host', om='smug', op='stand', prop='bills'),
CP("Strategists disagree on what's next. LMAX says the dollar's further gains look increasingly limited. Morgan Stanley's Serena Tang called a stronger dollar the out-of-consensus view.",
   ("LMAX", ["Gains look limited", "Hawkishness priced in"], GLD), ("MORGAN STANLEY", ["Stronger dollar", "The out-of-consensus view"], BLU), top="STRATEGISTS DISAGREE", gap=1.3),
ST("What do analysts tend to watch in a currency squeeze? Currencies falling fast, reserves dropping, short-term dollar debts coming due, and lenders refusing to roll loans over.", "WHAT GETS WATCHED",
   ["Currencies falling fast", "Reserves dropping", "Short-term dollar debts due", "Lenders won't roll over"], num=False, gap=1.1),
C("And nobody knows. In nineteen ninety-seven, almost nobody saw it coming. The Fed says the crisis caught market participants and policymakers by surprise.",
  "Nobody\nsaw it", w='host', m='shocked', p='shrug', ow='penny', om='shocked', op='stand', prop='fire'),
SL("One last thing. This video explains history and the news. It's not investment advice, and I'm not telling anyone what to buy or sell.",
   [("NOT", 130, RED_), ("INVESTMENT ADVICE", 90, WHT)], gap=1.0),
C("That's the story. A small currency cracked, and a region shook. If you liked this, subscribe, and we'll explain the next big money worry.",
  "Subscribe!", w='penny', m='cheer' if False else 'happy', p='cheer', ow='host', om='happy', op='cheer', prop='globe'),
])

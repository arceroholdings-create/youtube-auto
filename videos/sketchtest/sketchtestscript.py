import sys; sys.path.insert(0, '/root/fin'); sys.path.insert(0, '/root/emp')
from finhelp import *
S = finish([
SC("For years, borrowing money in Japan was almost free. That made life easy for anyone with a loan.",
   say="Free money!\nMy favourite.", who='penny', mood='happy', pose='cheer', prop='bags' if False else 'bag'),
SC("On December eighteenth, the Bank of Japan raised its key rate to one and a half percent.",
   say="Party's over.", who='host', mood='think', prop='bank', prop_label='BANK OF JAPAN'),
N("That is the highest level in thirty-one years.", "BANK OF JAPAN POLICY RATE", 1.5, '{:.1f}%', "the highest since 1995", col=RED_, dur=2.0),
B("Prices are one reason. Core inflation was two point six percent in November, above the bank's two percent target.",
  "CORE INFLATION VS THE TARGET", [('Target', 2.0, BLU), ('October', 2.2, ORG), ('November', 2.6, RED_)], fmt='{:.1f}', unit='%'),
SC("So why should anyone outside Japan care? Because a lot of cheap yen ended up invested around the world.",
   say="Wait... that\nincludes me?", who='host', mood='shocked', pose='shrug', other={'who':'penny','mood':'worried'}, prop='globe'),
])

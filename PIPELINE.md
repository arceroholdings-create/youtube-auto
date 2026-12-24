# Daily Denmark video pipeline (notes for future runs)
Dirs: /root/emp (map engine eng.py, c50m.json/c10m.json, Empire video), /root/bt (Bluetooth video; bteng.py: scenes fort/rune/stone/net), /root/rm (Romer video; rmeng.py: scene orbit; copy of this layout = template). TTS models in /root/tts.
New video = copy /root/rm to /root/<new>, rewrite <new>script.py (S = list of (kind, params, narration); helpers M() map, SL() slam, O() orbit; kinds: map, slam, num, timeline, flag, fort, rune, stone, net, orbit; map shots auto-split at >25 words), edit render.py import line, then:
  python3 render.py tts            # kokoro bm_george speed 1.14 -> a/*.wav + meta.json (~6-10 min)
  python3 render.py 0 2 & python3 render.py 1 2   # parallel render of v/*.mp4 (~12 min)
  concat v.txt/a.txt, loudnorm I=-14, aac -> final mp4 (see earlier commands: ffmpeg concat demuxer -c copy, audio loudnorm, mux -c:v copy)
  python3 thumb.py ; python3 shorts.py   # shorts.py: SH dict of 3 segments via rg(startText,endText), adds title + SUBSCRIBE CTA
Rules: script file must not be called script.py (clashes with /root/long/script.py). Text near bottom is clamped at y~962 (captions area). Check contact sheets of mid-frames for overlapping labels before delivering (labels of nearby marks overlap -> drop labels).
Topics already done: seasons, pterosaur, empire, Harald Bluetooth, Ole Romer, windback (Denmark offshore wind comeback, 2026-12-19), fehmarn (Fehmarnbelt tunnel, construction status and 2029->2031 delay, 2026-12-21), greensand (Project Greensand, Denmark burying CO2 under the North Sea at the old Nini West oil field, pilot-to-commercial-launch status, 2026-12-22), droneshield (Denmark's homegrown counter-drone industry: Weibel radars, Terma's nationwide C2 system, MyDefence jammers, MODRIN/BLAZE interceptor trucks, built after the Sep 2025 Copenhagen Airport drone shutdown; export deals and open risks, 2026-12-23), novorisk (Novo Nordisk's 2025-2026 rollercoaster - CEO ouster, stock crash, 9,000 layoffs, Eli Lilly's oral pill race, the lost Metsera bid, the Foundation's voting-control structure, the Kalundborg factory buildout, and Dec 2026's Glemway approval - and what it means that one company now drives this much of Denmark's GDP, 2026-12-24). Channel = about Denmark; videos >10 min, new visual every <=10 s, English AI voice, 3 Shorts with subscribe CTA, thumbnail.

## Finance videos done (channel "finance", alternate history / news; newest last)
- southsea (history) 2026-12-19: The South Sea Bubble (1720).
- fedhike (news) 2026-12-20: The Fed's 9 Dec 2026 rate hike to 4-4.25% and why central banks are tightening. Next finance video: history.
- weimar (history) 2026-12-21: German hyperinflation of 1923 (reparations, Ruhr occupation, Rentenmark fix).
- bojhike (news) 2026-12-22: The Bank of Japan's 18 Dec 2026 hike to 1.5% (31-year high), weak yen, July joint US-Japan intervention, carry trade. Next finance video: history.
- dotcom (history) 2026-12-22: Is AI the next dot-com bubble? The 1999-2002 dot-com and telecom-fibre boom and bust (Nasdaq -78%, Global Crossing, Cisco) versus the 2026 big-tech AI capex plans. Next finance video: news.
- housefreeze (news) 2026-12-23: The frozen US housing market: November 2026 existing-home sales at 3.49M (lowest since July 2010), mortgage rates ~7.15%, the Fed's 9 Dec hike, and the lock-in effect of cheap old mortgages. Next finance video: history.
- gilts (history) 2026-12-24: The 2022 UK gilt crisis (Truss/Kwarteng mini-budget, LDI pension funds, Bank of England rescue of 28 Sep 2022) as a mirror of today's US debt/bond-yield worry ($40tn debt, $1.05tn interest, 10y yield above 5%). Next finance video: news.

Note 2026-12-22: the finance channel switched to the hand-drawn style (see TEMPLATE.md, "Finance channel"). Earlier finance videos used the old dark style; do not copy their scene mix.

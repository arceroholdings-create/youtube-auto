# How to make a new video (for the nightly Claude task)
1. `cp -r videos/romer videos/<slug>`; delete READY, LIMIT, and any generated dirs (a/ v/ shorts/ *.mp4 *.jpg meta.json).
2. Rename rmscript.py -> <slug>script.py and rmeng.py -> <slug>eng.py (never name a file script.py). Edit imports in render.py,
   shorts.py, thumb.py accordingly. Scene kinds already available: map, slam, num, timeline, flag (emp/eng.py),
   fort, rune, stone, net (bt/bteng.py), orbit (rmeng.py - copy only if needed). New scene kinds go in <slug>eng.py and are
   registered with `eng.V.update(name=func)`.
3. S = list of (kind, params, narration). Helpers M() map, SL() slam, O() orbit; copy the helper block from rmscript.py
   (including the CF country fill map and the _shift/_split tail). Map shots over 25 words are auto-split.
4. thumb.py -> "Thumbnail <slug>.jpg" (1280x720). shorts.py: SH dict of 3 segments via rg(startText,endText), each gets a title
   banner and a SUBSCRIBE end card. Outputs go in shorts/.
5. meta.md: title, description (with "Narrated with an AI voice" + sources), Shorts titles/descriptions.
6. Commit and push with a videos/<slug>/READY file: the workflow renders (60-90 min) and publishes to branch `out`.
   Optional videos/<slug>/LIMIT (a number) renders only the first N shots as a test and skips Shorts.
Paths: setup.sh symlinks /root/{long,emp,bt,real} to the repo and /root/rm to videos/<slug>, so scripts keep using /root/... paths.
7. YouTube upload: also write videos/<slug>/meta.json (the workflow uploads automatically once the YT_* secrets exist):
   {"channel":"denmark","title":"...","description":"... Narrated with an AI voice ...","tags":["..."],
    "shorts":[{"title":"...","description":"..."},{...},{...}]}   (shorts in the order of shorts/Short 1..3)
   Uploads from an unaudited API project end up PRIVATE; the user makes them public in YouTube Studio.

## Danish Future concept (from 2026-12-19)
Channel topic: Denmark's FUTURE - current engineering, technology, energy and infrastructure (energy islands, offshore wind, Fehmarn link, green hydrogen, robots, biotech, defence tech...), grounded in verified facts, no hype.
- Voice: kokoro `af_heart`, `speed=1.0`, `lang='en-us'` (change in render.py `k.create(...)`; the old history videos used bm_george 1.14). Narration should sound conversational and human: contractions, short sentences, a question now and then. Keep a new visual every ~10 s and over 10 minutes total.
- Thumbnail: use `youtube/aiface.py` (`from aiface import portrait`, add `sys.path.insert(0, '../../youtube')`) to get a free AI photo of a person (prompt it with the topic: e.g. engineer in hi-vis, researcher, worker, shocked/excited expression, cinematic light) as the background, then add short wild text, a starburst and the waving Dannebrog flag. Person on the right, text on the left, nothing important in the bottom 6 %. If portrait() returns None fall back to the old flag/graphic thumbnail.
- meta.json "channel" stays "denmark" (same Danish Future style channel) unless told otherwise.

NOTE (2026-12-19): render.py/assemble.sh must keep shot durations in `durs.json`, NOT `meta.json` (that name is reserved for the upload metadata; the old romer template overwrote it and crashed upload.py). Copy videos/windback instead of videos/romer for new videos.

## Descriptions (user rule, 2026-12-19)
meta.json "description" and every Short's description: 1-3 short sentences saying what the video is about and why to watch it. NO sources list, NO URLs, NO "no investment advice" line, and NO mention of AI, AI voice, AI-generated imagery or synthetic anything. Tags are fine. (This overrides any earlier instruction to write "Narrated with an AI voice".)

## Finance channel (from 2026-12-19) - separate channel, meta.json "channel":"finance"
Upload uses secret YT_REFRESH_TOKEN_FINANCE (youtube/upload.py picks the token from meta.json "channel"). Never create anything on YouTube by hand.
Concept (updated 2026-12-22): English explainers about MONEY, drawn like a cartoon, modelled on the FORMAT of @CasuallyFinance
(tense current-economy topics, hand-drawn explainer, simple charts). Take the format only: never copy their characters, thumbnails, titles or script.
TOPICS: the big economic worry of the moment (debt, AI spending boom, housing, markets, central banks, inflation, currencies, trade, jobs), with enough
history to explain how we got here. Videos still ALTERNATE: `news` = such a story from the last ~2 weeks; `history` = an older crash/bubble/crisis that
clearly mirrors a worry people have today (say the link in the hook). Verify every figure with web search; no stock tips.
TITLES: short, curious, a bit dramatic ("Nobody Wants to Pay This Bill", "Japan's Cheap Money Is Ending") but TRUE and backed by the video; no invented crisis.
Always explanations, NEVER investment advice (say so once, near the end of the video; NOT in the descriptions). Kind of the next video = the opposite of the
"kind" in the newest videos/*/meta.json with "channel":"finance" (see "Finance videos done" in PIPELINE.md).

### The drawn style (fin/sketch.py + fin/fineng.py)
- Cream paper, thick wobbly marker lines, two recurring characters of our own: `penny` (gold coin with face and red boots, reacts) and `host`
  (stick figure with green flat cap and square glasses, explains). Do not invent new recurring characters and do not add dark backgrounds.
- `SC(text, say=None, who=, mood=, pose=, other={'who','mood','pose'}, prop=, prop_label=, title=)` is the story scene. AT LEAST 40% of all shots must be SC,
  including the first shot and most transitions, so it plays like a cartoon and not a slideshow. `say` is a SHORT joke or reaction (max 2 lines of ~18
  characters, "\n" between), not a copy of the narration. moods: happy worried shocked think smug. poses: stand point pointl shrug cheer.
  props: bank house bag bills debt chip globe factory ship fire oil gold. A new prop may be added to Pen.prop() in fin/sketch.py if a topic needs it.
- Charts (LN, B, N) carry the facts: one simple chart, the key number in red. SL is for short headlines (use at most 1 in 6 shots).
- Colour names from fineng: WHT/CRM = black ink, GLD = amber (highlighter row in SL), RED_, GRN, BLU, GRY, ORG.
- Voice: kokoro `am_michael`, speed 1.0 (set in fin/fineng.py; Danish Future uses af_heart). Conversational, contractions, short sentences, numbers spelled out for TTS.
- Length: > 10:15 (render.py tts exits with FAIL otherwise; aim for ~11-12 min = about 1850-2000 words). One shot <= 26 words (~10 s) so a visual changes at least every 10 s.
- New video: `cp -r videos/finance_tpl videos/<slug>` (slug = one lowercase word, no hyphen), delete nothing else, then write 4 files in it:
  1. `<slug>script.py` (exactly one *script.py per folder): `from finhelp import *` then `S = finish([...shots...])`. Use videos/southsea/southseascript.py for the code structure only (it has no SC shots; you must add them).
     Shot helpers (fin/finhelp.py): SC story scene (see above), SL slam (big words), N number counter (gold=True = coins), B bars, LN/LC line chart (several shots can continue one chart via k0/k1),
     FL flow diagram, ST list that builds up, CP two cards, BB bubble (pop=seconds), TL timeline (<=5 events, short labels), M map (nodk is on by default).
     Keep slam rows short (<= ~18 characters at size 100). Mix kinds: never more than 2 identical kinds in a row where avoidable.
  2. `meta.json`: {"channel":"finance","kind":"history"|"news","title","description","tags","privacy":"public","category":"27","shorts":[3 x {"title","description"}]}
     description and Short descriptions: 1-3 SHORT sentences; NO sources, NO URLs, NO investment-advice line, NO mention of AI.
  3. `shorts.json`: 3 entries {"name":"1 ...","title":["ROW1","ROW2"] (<=14 chars per row),"from":"text in first shot","to":"text in last shot"}; each Short is a contiguous run of shots (30-60 s).
  4. `thumb.json` (hand-drawn, rendered identically in the sandbox, no AI images):
     {"lines":[["Who pays",210],["this bill?",210,"mark"]], "chart":{"type":"bars","title":"...","items":[["2024",0.1,"0.1%"],...]}, "who":"penny",
      "mood":"shocked","pose":"shrug", "second":{"who":"host","mood":"worried","pose":"point"}, "prop":null}
     Max ~6 words in large text; style "" | "mark" (yellow highlighter) | "red". A "line" chart takes {"type":"line","title","values":[...],"end":"$372T"}.
     Every chart value must be a REAL sourced number (never a made-up curve shape); use bars if you only have 2-4 real points. LOOK at the result: no overlaps.
  Do NOT edit render.py / shorts.py / thumb.py / assemble.sh unless fixing a bug (they are generic; shot durations stay in durs.json).
- Check before pushing: `python3 -c` import the script (prints words/min estimate), then locally (pip install cairocffi shapely soundfile kokoro-onnx; model files in /root/tts, symlinks as in setup.sh incl. /root/fin and /root/rm -> the video folder):
  `python3 render.py tts` (about 10 min; must print >= 10.25 min), then a contact sheet `python3 render.py sheet 0 32` etc. and LOOK at it for overlapping text.
- Publish: commit everything incl. an empty `READY` file in the LAST commit and push to main; the workflow renders (60-90 min), uploads when secrets exist, and publishes to branch `out`.
- Thumbnails are drawn by thumb.py from thumb.json: run `python3 thumb.py` locally and look at the jpg. (youtube/aiface.py is not used by this channel.)
- Font: fin/fonts/ComicRelief (SIL OFL); setup.sh installs it on the runner; locally copy it to ~/.fonts and run fc-cache.
- Finance outputs are published to branch `out-finance` (Denmark outputs stay on `out`), so the two nightly runs cannot overwrite each other. Commit message contains "outputs <slug>".

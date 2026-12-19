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

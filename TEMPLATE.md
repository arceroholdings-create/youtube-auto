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

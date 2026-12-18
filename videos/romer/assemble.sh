#!/bin/bash
# usage: assemble.sh "Final name.mp4"   (run inside the video dir after tts + render)
set -e
python3 - <<'PY'
import json
n=len(json.load(open('meta.json')))
open('v.txt','w').write(''.join(f"file 'v/{i:03d}.mp4'\n" for i in range(n)))
open('a.txt','w').write(''.join(f"file 'a/{i:03d}.wav'\n" for i in range(n)))
PY
ffmpeg -y -loglevel error -f concat -safe 0 -i v.txt -c copy vid.mp4
ffmpeg -y -loglevel error -f concat -safe 0 -i a.txt -af loudnorm=I=-14:TP=-1.5 -c:a aac -ar 48000 aud.m4a
ffmpeg -y -loglevel error -i vid.mp4 -i aud.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest "$1"

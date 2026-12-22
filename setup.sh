#!/bin/bash
# Recreates the /root layout the pipeline expects, inside a GitHub runner.
set -e
W=$(pwd)
sudo mkdir -p /root /root/tts; sudo chmod 755 /root; sudo chmod 777 /root/tts
for d in long emp bt real fin; do sudo ln -sfn "$W/$d" /root/$d; done
sudo ln -sfn "$W/videos/$1" /root/rm
sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg fonts-inter libcairo2 >/dev/null
pip install -q numpy opencv-python-headless cairocffi soundfile kokoro-onnx shapely pillow
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f /root/tts/kokoro-v1.0.onnx ] || curl -sL -o /root/tts/kokoro-v1.0.onnx $B/kokoro-v1.0.onnx
[ -f /root/tts/voices-v1.0.bin ] || curl -sL -o /root/tts/voices-v1.0.bin $B/voices-v1.0.bin
# hand-drawn font for the finance channel
mkdir -p "$HOME/.fonts" && cp "$W"/fin/fonts/*.ttf "$HOME/.fonts/" && fc-cache -f >/dev/null

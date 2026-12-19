"""Free AI portrait for thumbnails (Pollinations flux, no key, no credits). Runs on the GitHub runner (open internet).
usage in thumb.py:  from aiface import portrait ; im = portrait("prompt", seed=3)   # PIL RGB 1280x720 or None on failure
The service stamps a small watermark bottom-right: we crop the bottom 44 px away, so never place important content there."""
import io, time, urllib.parse, urllib.request
from PIL import Image

def portrait(prompt, seed=1, tries=4):
    url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) +
           f"?width=1280&height=720&model=flux&nologo=true&seed={seed}")
    for i in range(tries):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read()
            im = Image.open(io.BytesIO(data)).convert("RGB")
            if im.width < 400: raise ValueError("too small")
            w, h = im.size
            im = im.crop((0, 0, w, h - int(h * 0.077)))          # drop watermark strip
            s = max(1280 / im.width, 720 / im.height)
            im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
            l, t = (im.width - 1280) // 2, (im.height - 720) // 2
            return im.crop((l, t, l + 1280, t + 720))
        except Exception as e:
            print("portrait try", i, e); time.sleep(8 * (i + 1))
    return None

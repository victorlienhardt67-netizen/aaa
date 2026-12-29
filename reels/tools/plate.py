# Crop a 16:9 generated plate to a 9:16 1080x1920 background (centre crop, upscaled).
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB"); w, h = im.size
cw = int(h * 9 / 16); x0 = (w - cw) // 2 + int(sys.argv[3]) if len(sys.argv) > 3 else (w - cw) // 2
im.crop((x0, 0, x0 + cw, h)).resize((1080, 1920), Image.LANCZOS).save(sys.argv[2], quality=92)

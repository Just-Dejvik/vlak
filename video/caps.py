# Titulky ve stylu „viral": Montserrat Black, malá písmena, bílá s tlustým černým obrysem a měkkým stínem.
# caps.render(chunks, L, out_dir) → pro každý kus průhledné PNG; caps.draw(frame, chunks, t) je složí s vyskočením.
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
def font(size):
    f = ImageFont.truetype(f"{D}/fonts/mont.ttf", size); f.set_variation_by_axes([860]); return f
def make(txt, size=132, maxw=920):
    while True:
        f = font(size); st = round(size*.105); b = f.getbbox(txt, stroke_width=st)
        if b[2]-b[0] <= maxw: break
        size -= 4
    P = 60; W, H = b[2]-b[0]+2*P, round(size*1.5)+2*P; y = P+round(size*1.12)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).text((P-b[0], y+9), txt, font=f, fill=215, anchor="ls", stroke_width=st+2, stroke_fill=215)
    sh = sh.filter(ImageFilter.GaussianBlur(13))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.putalpha(sh)
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    d.text((P-b[0], y), txt, font=f, fill=(0, 0, 0, 255), anchor="ls", stroke_width=st, stroke_fill=(0, 0, 0, 255))
    d.text((P-b[0], y), txt, font=f, fill=(255, 255, 255, 255), anchor="ls")
    a = np.asarray(Image.alpha_composite(im, top)).astype(np.float32)/255
    a[..., :3] *= a[..., 3:]; return a[..., [2, 1, 0, 3]]          # přednásobené BGRA
def scale(q):       # rychlé vyskočení s lehkým přestřelením
    K = [(0, .62), (.034, .9), (.067, 1.09), (.1, 1.045), (.15, .99), (.2, 1)]
    for (a, x), (b, y) in zip(K, K[1:]):
        if q < b: return x+(y-x)*(q-a)/(b-a)
    return 1
def draw(fr, im, q, cy):
    s = scale(q); h, w = im.shape[:2]; m = cv2.resize(im, (round(w*s), round(h*s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR) if abs(s-1) > .002 else im
    al = min(1, .55+q/.05); h, w = m.shape[:2]; x = (1080-w)//2; y = round(cy-h/2); x0 = max(0, x); x1 = min(1080, x+w)
    m = m[:, x0-x:x1-x]*al; r = fr[y:y+h, x0:x1].astype(np.float32); fr[y:y+h, x0:x1] = np.clip(r*(1-m[..., 3:])+m[..., :3]*255, 0, 255).astype(np.uint8)

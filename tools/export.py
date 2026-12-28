"""Exporta los PNG generados a WebP optimizado. Uso: export.py <carpeta-png> site/assets/img"""
import sys
from PIL import Image
src, out = sys.argv[1:3]
def cut(n):
    im = Image.open(f'{src}/{n}.png').convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox())
def save(im, w, name, q=80):
    r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); r.save(f'{out}/{name}.webp', quality=q, alpha_quality=85, method=6); print(name, r.size)
v = cut('vest')
for w in (600, 900, 1250): save(v, w, f'hero-{w}', 40)
for n in ('ball', 'cherries', 'granny'): save(cut(n), 400, f'sticker-{n}', 62)
for n in ('tile1', 'tile2'): save(cut(n), 480, n, 50)

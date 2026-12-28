"""Vectoriza el lettering original (PNG) sin redibujarlo. Uso: trace_logo.py logo.png salida.svg
Descarta los restos del claim recortado y redondea los destellos, que en el PNG vienen cortados por arriba."""
import sys, numpy as np, potrace
from PIL import Image
from PIL import ImageFilter
im = Image.open(sys.argv[1]).convert('RGBA'); K = 6
a = np.array(im); px = a[(a[..., 3] > 250) & (a[..., 2] > 120)]
print('color medio', '#%02X%02X%02X' % tuple(int(v) for v in np.median(px[:, :3], 0)))
al = im.getchannel('A')
al = np.array(al.resize((im.width * K, im.height * K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4))) > 127
curves = potrace.Bitmap(~al).trace(turdsize=1500, alphamax=1.25, opttolerance=2.5)
f = lambda p: f'{p.x / K:.1f} {p.y / K:.1f}'
d = ''
for c in curves:
    xs = [s.end_point.x / K for s in c.segments]; ys = [s.end_point.y / K for s in c.segments]
    if min(ys) > 130 or (min(xs) > 612 and max(ys) < 52): continue  # claim recortado y destellos (van como trazos)
    d += 'M' + f(c.start_point)
    for s in c.segments:
        d += ('L' + f(s.c) + 'L' + f(s.end_point)) if s.is_corner else 'C' + ' '.join(map(f, (s.c1, s.c2, s.end_point)))
    d += 'Z'
open(sys.argv[2], 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 0 680 150" role="img" aria-label="Casa Manolita"><path fill="#8A56AB" fill-rule="evenodd" d="{d}"/><path fill="none" stroke="#B48CCB" stroke-width="8.4" stroke-linecap="round" d="M621 24L624.500 8M637 31L653 10.500M647 47L669 38"/></svg>''')

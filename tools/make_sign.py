"""The main menu's blank sign: the game's plank and bark textures in the shape of the sign, pointing right.

Usage (needs numpy and pillow): make_sign.py <archive>/02-images/menu2/top_guide.png <archive>/02-images/menu2/top_pole_00.png docs/assets/img/misc/sign.webp"""
import sys, numpy as np
from PIL import Image, ImageFilter
plank, bark, out = sys.argv[1:4]
W, H, R = 1200, 420, 34                       # drawn large, saved at a third
P = [(8, 8), (985, 8), (1186, 196), (1186, 224), (985, 412), (8, 412)]
y, x = np.mgrid[0:H, 0:W].astype(float)
dist, nx, ny = np.full((H, W), 1e9), np.zeros((H, W)), np.zeros((H, W))
for (ax, ay), (bx, by) in zip(P, P[1:] + P[:1]):   # distance to the nearest edge, and which way it faces
    l = np.hypot(bx - ax, by - ay); ex, ey = (by - ay) / l, -(bx - ax) / l
    d = -((x - ax) * ex + (y - ay) * ey); near = d < dist
    dist[near], nx[near], ny[near] = d[near], ex, ey
rough = np.asarray(Image.fromarray((np.random.default_rng(4).random((H // 12, W // 12)) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)) / 255.
load = lambda f, b: np.asarray(Image.open(f).convert('RGB').crop(b).resize((W, H) if b[3] < 200 else (W, H * 2), Image.LANCZOS)).astype(float)[:H]
wood = load(plank, (20, 18, 236, 78)); rim = np.asarray(Image.open(bark).convert('RGB').rotate(90, expand=True).resize((W, W // 2), Image.LANCZOS)).astype(float)[:H]
lit = 1.0 - .38 * ny - .12 * nx                # light from above
bevel = np.where(dist < R * .55, .72, 1.12) * lit
img = rim * bevel[..., None] * 1.05
edge = dist - R - (rough - .5) * 12
inner = np.clip(edge / 3, 0, 1)[..., None]
glow = np.clip(1 - edge / 26, 0, 1)[..., None] # reddish cut edge, as on the plank
shadow = np.clip(1 - edge / 12, 0, 1)[..., None] * np.clip(-ny, 0, 1)[..., None]
face = (wood * (1 - .55 * glow) + np.array([176, 92, 58]) * .55 * glow) * (1 - .35 * shadow)
img = img * (1 - inner) + face * inner
im = Image.fromarray(np.dstack([img.clip(0, 255), np.clip(dist + .5, 0, 1) * 255]).astype('uint8'), 'RGBA')
im.resize((W // 3, H // 3), Image.LANCZOS).save(out, quality=90, method=6) if out.endswith('webp') else im.resize((W // 3, H // 3), Image.LANCZOS).save(out)

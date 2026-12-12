"""يرسم storyboard.png من scene.spec.json: ٨ لقطات، رسم مبسط. بيحتاج Pillow (raqm للعربي)."""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
here = pathlib.Path(__file__).resolve().parent
spec = json.load(open(here / 'scene.spec.json', encoding='utf-8'))
font_path = here.parent.parent / 'pipelines/stickman/fonts/NotoSansArabic-Bold.ttf'
F = lambda n: ImageFont.truetype(str(font_path), n)
FL = lambda n: ImageFont.truetype(str(font_path.parent / 'DejaVuSans-Bold.ttf'), n)
W, H = 270, 480
BG, LINE = spec['palette']['background'], spec['palette']['figure_line']
RED, YEL, BLU = spec['palette']['accents'][:3]

def star(d, cx, cy, r, col):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=LINE)

def bibo(d, cx, base, pose='stand', look=False):
    hy = base - 190
    d.line([(cx, base - 120), (cx, base - 50)], fill=LINE, width=7)          # جسم
    d.line([(cx, base - 50), (cx - 28, base)], fill=LINE, width=7)
    d.line([(cx, base - 50), (cx + 28, base)], fill=LINE, width=7)
    arm_up = pose in ('wave', 'point')
    d.line([(cx, base - 105), (cx - 32, base - 70)], fill=LINE, width=6)
    d.line([(cx, base - 105), (cx + 38, base - 150 if arm_up else base - 70)], fill=LINE, width=6)
    d.ellipse([cx - 42, hy - 42, cx + 42, hy + 42], fill='#FFF', outline=LINE, width=5)  # راس كبيرة
    d.pieslice([cx - 44, hy - 50, cx + 44, hy + 20], 180, 360, fill=RED, outline=LINE, width=3)  # قبعة
    ex = 0 if look else 5
    d.ellipse([cx - 18 + ex, hy - 8, cx - 8 + ex, hy + 4], fill=LINE)
    d.ellipse([cx + 8 + ex, hy - 8, cx + 18 + ex, hy + 4], fill=LINE)
    d.arc([cx - 14, hy + 4, cx + 14, hy + 24], 20, 160, fill=LINE, width=3)

def balloon(d, x, y, col):
    d.line([(x, y + 28), (x - 6, y + 70)], fill=LINE, width=2)
    d.ellipse([x - 22, y - 28, x + 22, y + 30], fill=col, outline=LINE, width=3)

def panel(s):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 110, W, H], fill='#D9F0C2')
    base = H - 130
    i = s['id']
    if i == 's1':
        bibo(d, W // 2, base - 40, 'wave')
        d.arc([60, base - 20, 210, base + 20], 0, 180, fill=LINE, width=2)
    if i in ('s2', 's3', 's4', 's5'):
        bibo(d, 95, base, 'point' if i != 's5' else 'stand', look=(i == 's5'))
        cols = {'s2': [RED], 's3': [RED, YEL], 's4': [RED, YEL, BLU], 's5': [RED, YEL, BLU]}[i]
        for k, c in enumerate(cols):
            balloon(d, 160 + k * 38, 150 + (k % 2) * 25, c)
    if i == 's6':
        bibo(d, W // 2, base - 30, 'wave')
        for k, c in enumerate([RED, YEL, BLU]):
            star(d, 45 + k * 90, 70 - (k % 2) * 30, 24, c)
    if i == 's7':
        bibo(d, 80, base, 'point')
        for k, c in enumerate([RED, YEL, BLU]):
            star(d, 150 + k * 40, 230 + (k % 2) * 40, 22, c)
    if i == 's8':
        bibo(d, W // 2, base, 'wave')
        for k, c in enumerate([RED, YEL, BLU]):
            star(d, 55 + k * 80, 70 + k * 15, 16, c)
    return im

sheet = Image.new('RGB', (W * 4 + 50, (H + 70) * 2 + 30), '#FFFFFF')
d = ImageDraw.Draw(sheet)
for n, s in enumerate(spec['shots']):
    x, y = 10 + (n % 4) * (W + 10), 10 + (n // 4) * (H + 80)
    sheet.paste(panel(s), (x, y))
    t0, t1 = s['frames'][0] / spec['fps'], s['frames'][1] / spec['fps']
    cap = s['captions'][0]['text'] if s['captions'] else ''
    d.text((x, y + H + 4), f"{s['id']}  {t0:.1f}-{t1:.1f}s", fill='#222', font=FL(15))
    d.text((x + W, y + H + 28), cap, fill='#111', font=F(22), anchor='ra', direction='rtl', language='ar')
sheet.save(here / 'storyboard.png')
print('saved', here / 'storyboard.png')

"""Dead Hang icon: dark square, orange pull-up bar, two hands and arms. Needs Pillow. Usage: python make_icon.py"""
from PIL import Image, ImageDraw
SS = 4
def make(size):
    s = size * SS
    img = Image.new('RGB', (s, s))
    d = ImageDraw.Draw(img)
    for y in range(s):  # dark to slightly warm gradient
        t = y / s
        d.line([(0, y), (s, y)], fill=(int(40 + 30 * t), int(42 + 14 * t), int(48 + 4 * t)))
    P = lambda *v: [x * s for x in v]
    white = (255, 255, 255); orange = (255, 138, 76)
    d.rounded_rectangle(P(.12, .22, .88, .30), radius=.04 * s, fill=orange)       # bar
    for cx in (.34, .66):
        d.rounded_rectangle(P(cx - .07, .17, cx + .07, .36), radius=.06 * s, fill=white)  # hands
        d.rounded_rectangle(P(cx - .035, .34, cx + .035, .78), radius=.035 * s, fill=white)  # arms hanging
    img = img.resize((size, size), Image.LANCZOS)
    return img
for n in (180, 192, 512):
    make(n).save('icon-%d.png' % n)

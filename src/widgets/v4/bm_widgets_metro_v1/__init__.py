"""Source-derived BM-016 candidates. Production reuse is not approved."""
from .artwork import coach
from PIL import Image, ImageDraw, ImageColor
from functools import lru_cache
from types import SimpleNamespace
import math
W,H=1080,1920
def clamp(q):
    return min(1, max(0, q))
def ease(q):
    return 1 - (1 - clamp(q)) ** 3
def mix(a, b, q):
    return '#' + ''.join((f'{round(int(a[i:i + 2], 16) * (1 - q) + int(b[i:i + 2], 16) * q):02x}' for i in (1, 3, 5)))
b=SimpleNamespace(mix=mix,ease=ease,B={'primary':'#E8752E','ivory':'#FFF7EB'})
def clamp(a):
    return min(1, max(0, a))
def pass_x(t, d, w, n, step, i, left=0, right=W):
    return left - w + (right - left + w + (n - 1) * step) * clamp(t / d) - step * i
def spline(seq):
    out = []
    q = [seq[0]] + seq + [seq[-1]]
    for j in range(len(seq) - 1):
        a, b, c, d = q[j:j + 4]
        for k in range(21):
            t = k / 20
            out.append(tuple((0.5 * (2 * y + (-x + z) * t + (2 * x - 5 * y + 4 * z - w) * t * t + (-x + 3 * y - 3 * z + w) * t * t * t) for x, y, z, w in zip(a, b, c, d))))
    return out
PHASES = 8
OPENING = (395, 3)
DRIVERLESS = (405, 2)
@lru_cache(maxsize=4)
def trainset(width, count):
    """Native side profile with closely coupled cars and shared motion."""
    pitch = width - 7
    cab = coach(width, 'cab')
    out = Image.new('RGBA', (width + (count - 1) * pitch, cab.height))
    d = ImageDraw.Draw(out)
    for j in range(1, count):
        x = j * pitch
        y = round(cab.height * 0.77)
        d.rounded_rectangle((x - 6, y, x + 16, y + 13), radius=2, fill='#3F555D', outline='#879C9B', width=1)
        for q in range(x - 2, x + 16, 3):
            d.line([(q, y + 2), (q, y + 11)], fill='#AFC1BF', width=1)
    for j in range(count):
        im = cab.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if j == 0 else cab if j == count - 1 else coach(width, 'trailer')
        out.alpha_composite(im, (j * pitch, 0))
    return out
@lru_cache(maxsize=24)
def shifted_set(width, count, phase):
    im = trainset(width, count)
    padded = Image.new('RGBA', (im.width + 4, im.height))
    padded.alpha_composite(im, (2, 0))
    if not phase:
        return padded
    return padded.transform(padded.size, Image.Transform.AFFINE, (1, 0, -phase / PHASES, 0, 1, 0), Image.Resampling.BICUBIC)
def consist_motion(seconds, duration, width, count):
    total = width + (count - 1) * (width - 7)
    ideal = pass_x(seconds, duration, total, 1, 0, 0)
    x, phase = divmod(round(ideal * PHASES), PHASES)
    return (ideal, x, phase)
class Frame:
    def __init__(self,k=0,theme='ivory'):
        self.t=0
        self.dark=theme=='midnight'
        self.bg,self.teal=('#0B1018','#70D3CC') if self.dark else ('#FFF7EB','#117A7A')
        self.im=Image.new('RGBA',(W,H))
        self.d=ImageDraw.Draw(self.im)
    def line(self, xy, ink, w=3):
        self.d.line(xy, fill=ink, width=w, joint='curve')
    def dot(self, x, y, r, ink):
        self.d.ellipse((x - r, y - r, x + r, y + r), fill=ink)
    def pill(self, box, ink, r=10):
        self.d.rounded_rectangle(box, radius=r, fill=ink)
    def u(self, delay=0, duration=0.8):
        return b.ease((self.t - delay) / duration)
    def layer(self, v, paint):
        if v <= 0:
            return
        if v >= 0.999:
            paint()
            return
        original = self.im
        self.im = Image.new('RGBA', (W, H))
        self.d = ImageDraw.Draw(self.im)
        paint()
        box = self.im.getbbox()
        if box:
            tile = self.im.crop(box)
            tile.putalpha(tile.getchannel('A').point(lambda a: round(a * v)))
            original.alpha_composite(tile, box[:2])
        self.im = original
        self.d = ImageDraw.Draw(original)
    def steel_track(self, y, t=0):
        c1 = '#66888b' if self.dark else '#536a70'
        c2 = '#a0babe' if self.dark else '#9daab1'
        d = self.d
        ground = b.mix(self.bg, self.teal, 0.19)
        self.line([(-2, y + 24), (W + 2, y + 24)], ground, 36)
        for x in range(-33, W + 65, 46):
            d.polygon([(x, y + 29), (x + 22, y - 1), (x + 33, y - 1), (x + 12, y + 29)], fill=ground)
            self.line([(x + 4, y + 29), (x + 25, y)], c1, 2)
        self.line([(0, y + 24), (W, y + 24)], c1, 7)
        self.line([(0, y + 21), (W, y + 21)], c2, 2)
        self.line([(0, y + 1), (W, y + 1)], c1, 7)
        self.line([(0, y), (W, y)], c2, 2)
        self.line([(0, y + 44), (W, y + 44)], ground, 2)
    def actor(self, xx, rail_y, w=395, kind='cab'):
        im = coach(w, kind)
        x = round(xx)
        if x < -w or x >= W:
            return
        self.im.alpha_composite(im, (x, rail_y - im.height + 1))
    def roll_set(self, seconds, duration, width, count, rail_y):
        ideal, x, phase = consist_motion(seconds, duration, width, count)
        im = shifted_set(width, count, phase)
        if x + im.width < 0 or x >= W + 2:
            return
        self.im.alpha_composite(im, (x - 2, rail_y - im.height + 1))
    @staticmethod
    def tangent(pts, j):
        x0, y0 = pts[max(0, j - 2)]
        x1, y1 = pts[min(len(pts) - 1, j + 2)]
        dx, dy = (x1 - x0, y1 - y0)
        n = math.hypot(dx, dy)
        return (dx / n, dy / n)
    def iso_support(self, x, y, dx, dy, scale=1):
        vx, vy = (0.63, 0.5)
    
        def p(a, c, z):
            return (x + scale * (dx * a + vx * c), y + scale * (dy * a + vy * c + z))
        D = self.d
        D.polygon([p(-11, 0, 8), p(11, 0, 8), p(11, 11, 8), p(-11, 11, 8)], fill='#B6C9BC')
        D.polygon([p(-11, 11, 8), p(11, 11, 8), p(7, 9, 20), p(-7, 9, 20)], fill='#91ADA2')
        D.polygon([p(-7, 1, 19), p(-7, 10, 19), p(-6, 9, 68), p(-6, 2, 68)], fill='#CAE0CC')
        D.polygon([p(-7, 10, 19), p(7, 10, 19), p(6, 9, 68), p(-6, 9, 68)], fill='#ABCCC0')
        D.polygon([p(7, 10, 19), p(7, 1, 19), p(6, 2, 68), p(6, 9, 68)], fill='#789F96')
        D.polygon([p(-9, -1, 66), p(9, -1, 66), p(9, 13, 66), p(-9, 13, 66)], fill='#C1D3C5')
        D.polygon([p(-9, 13, 66), p(9, 13, 66), p(9, 13, 72), p(-9, 13, 72)], fill='#9DB7AB')
    def iso_station(self, x, y, dx, dy):
        """Original station in elevated three-quarter projection; U follows rail."""
        vx, vy = (0.69, 0.55)
    
        def q(u, v, h=0):
            return (x + dx * u + vx * v, y + dy * u + vy * v - h)
    
        def panel(coords, fill, outline=None):
            self.d.polygon([q(*a) for a in coords], fill=fill, outline=outline)
    
        def line(coords, c, w=2):
            self.line([q(*a) for a in coords], c, w)
        for side in (-51, 48):
            px, py = q(side, 17)
            self.iso_support(px, py, dx, dy, 1.2)
        panel([(-100, -20, 0), (98, -20, 0), (98, 31, 0), (-100, 31, 0)], '#C5D8C9', '#254D54')
        panel([(-100, 31, 0), (98, 31, 0), (98, 31, -9), (-100, 31, -9)], '#356166')
        panel([(98, -20, 0), (98, 31, 0), (98, 31, -9), (98, -20, -9)], '#25464C')
        line([(-97, 27, 1), (95, 27, 1)], '#E8C58B', 3)
        line([(-108, -1, 1), (-95, -1, 1), (-77, 6, 1), (77, 6, 1), (98, 0, 1), (106, 0, 1)], '#25474B', 3)
        line([(-104, 13, 1), (104, 13, 1)], '#497879', 2)
        for i in range(-90, 94, 13):
            line([(i, 4, 1), (i, 15, 1)], '#55807D', 1)
        panel([(-84, -14, 7), (-84, 22, 7), (-84, 22, 38), (-84, -14, 38)], '#49797E', '#2B555B')
        panel([(-84, 22, 7), (84, 22, 7), (84, 22, 38), (-84, 22, 38)], '#4D777D', '#254B56')
        for i in range(-76, 78, 17):
            panel([(i, 23, 10), (i + 13, 23, 10), (i + 13, 23, 33), (i, 23, 33)], '#8CAFA9', '#294F58')
            line([(i + 2, 23, 30), (i + 11, 23, 17)], '#A9C9BB', 1)
        for i in (-86, -42, 42, 84):
            line([(i, 23, 7), (i, 23, 39)], '#CCDDD0', 2)
        panel([(-94, 30, 41), (94, 30, 41), (94, 30, 34), (-94, 30, 34)], '#335A60')
        panel([(-94, -24, 41), (-94, 30, 41), (-94, 30, 34), (-94, -24, 34)], '#26474F')
        panel([(-94, -24, 41), (94, -24, 41), (94, 30, 41), (-94, 30, 41)], '#7AA8A1', '#29555C')
        panel([(-90, -21, 42), (90, -21, 42), (90, 10, 42), (-90, 10, 42)], '#A6C7B4')
        panel([(-76, -9, 43), (76, -9, 43), (76, 4, 43), (-76, 4, 43)], '#3B7479')
        for i in range(-74, 76, 13):
            line([(i, -8, 43), (i, 3, 43)], '#A6C7B4', 1)
        line([(-91, 28, 42), (91, 28, 42)], '#D3E5CF', 2)
        px, py = q(-91, 20, 2)
        self.dot(px, py, 5, b.B['primary'])
    def opening(self):
        y = 1025
        u = self.u(0.02, 0.52)
        self.layer(u, lambda: self.steel_track(y))
        if not u:
            return
        self.roll_set(self.t, 7, *OPENING, y)
    def chart(self):
        y = 1088
        hi = 735
        left = 56
        right = 1024
        d = self.d
        metal = '#4D6C6E'
        dark = '#1E3C43'
        pale = '#C5D1CC'
        m = '#789698'
        amber = '#E8752E'
    
        def hall():
            d = self.d
            self.d.polygon([(left, 810), (199, hi), (885, hi), (right, 810), (right, 1134), (left, 1134)], fill='#C5D2CF')
            self.d.rectangle((left, 852, right, 1128), fill='#A1B5B4')
            for j in range(12):
                cy = 850 + round(j * 23)
                g = b.mix('#789696', '#D7DFD6', j / 13)
                self.d.rectangle((left, cy, right, cy + 23), fill=g)
            for x in range(103, 1000, 101):
                self.d.rectangle((x, 838, x + 17, 1116), fill=m)
                self.line([(x + 4, 840), (x + 4, 1116)], '#E1E6DB', 2)
                self.d.rectangle((x + 29, 873, x + 71, 929), fill='#56777E')
                self.line([(x + 29, 890), (x + 71, 890)], '#9FC0BC', 2)
                self.line([(x + 50, 873), (x + 50, 928)], '#AFC3BF', 2)
            self.d.rectangle((left, 1013, left + 35, 1127), fill=dark)
            self.d.rectangle((right - 35, 1013, right, 1127), fill=dark)
            self.line([(left, 810), (199, hi), (885, hi), (right, 810)], dark, 8)
            self.line([(left + 7, 813), (207, 750), (877, 750), (right - 7, 813)], pale, 3)
            self.line([(left, 826), (right, 826)], dark, 12)
            self.line([(left, 821), (right, 821)], '#F2E7CE', 3)
            for j in range(8):
                x = left + j * 121
                self.line([(x, 825), (min(x + 61, right), 779), (min(x + 121, right), 825)], metal, 3)
            for x in range(140, 1000, 159):
                self.pill((x, 836, x + 90, 842), '#F2EDCC', 3)
            self.line([(left, 1133), (right, 1133)], dark, 5)
            for x in range(left + 11, right - 10, 61):
                self.line([(x, 1126), (x + 15, 1106)], '#E7C699', 2)
        self.layer(self.u(0.1, 0.95), hall)
        self.layer(self.u(0.22, 0.9), lambda: self.steel_track(y))
        if self.t < 0.06:
            return
        pos = [pass_x(self.t, 9, 332, 4, 400, i) for i in range(4)]
    
        def wagons():
            for i, x in enumerate(pos):
                self.actor(x, y, 332, 'trailer' if i in (1, 2) else 'cab')
            self.im.paste((0, 0, 0, 0), (0, 0, left, H))
            self.im.paste((0, 0, 0, 0), (right, 0, W, H))
        self.layer(0.998, wagons)
        for i, x in enumerate((259, 533, 808)):
            a = self.u(0.4 + i * 0.2, 0.72)
            if not a:
                continue
            targets = [max(q + 55, min(x + 48, q + 277)) for q in pos if q + 45 < x + 80 and q + 300 > x - 90]
            tick = 0.5 - 0.5 * math.cos(self.t * math.tau * 0.68 + i * 1.4)
            tip = (round(targets[0]), y - round(332 * 165 / 500) + 20 + round((1 - tick) * 13)) if targets else (x + 58, 913 + round(tick * 35))
            elbow = (x + (-41 if i % 2 else 49), 883 + round(9 * math.sin(self.t * 2 + i)))
    
            def arm():
                self.pill((x - 33, 811, x + 33, 849), dark, 5)
                self.pill((x - 19, 824, x + 19, 841), amber, 3)
                self.line([(x, 840), elbow, tip], dark, 22)
                self.line([(x, 840), elbow, tip], amber, 13)
                self.line([(x + 4, 840), (elbow[0] + 6, elbow[1]), (tip[0] + 4, tip[1] - 1)], '#F2B189', 3)
                self.dot(*elbow, 11, dark)
                self.dot(*elbow, 5, '#F5D3A6')
                self.pill((tip[0] - 6, tip[1] - 4, tip[0] + 7, tip[1] + 11), dark, 2)
                if targets and tick > 0.82:
                    for j in range(4):
                        aa = -2.9 + j * 0.36
                        l = 7 + (round(self.t * 60) + j * 4) % 12
                        self.line([(tip[0], tip[1] + 10), (tip[0] + l * math.cos(aa), tip[1] + 10 + l * math.sin(aa))], '#FFD588', 2)
            self.layer(a, arm)
        for x in (left, right - 13):
            self.pill((x, 818, x + 13, 1134), dark, 2)
            self.line([(x + 2, 835), (x + 2, 1127)], '#CCD7CF', 2)
ROUTE = spline([(117, 1221), (279, 1160), (423, 1080), (595, 1135), (747, 1094), (961, 1018)])
GUIDE_BOX = (83, 923, 1031, 1345)
GUIDE_SCALE = 3
class ScaledPen:
    """Draw closing art on a local supersampled layer without rounding its vectors early."""

    def __init__(self, im, alpha=1):
        self.d = ImageDraw.Draw(im)
        self.alpha = alpha

    def point(self, p):
        return tuple(((float(k) - GUIDE_BOX[i]) * GUIDE_SCALE for i, k in enumerate(p)))

    def bounds(self, q):
        return self.point(q[:2]) + self.point(q[2:])

    def ink(self, c):
        if c is None:
            return None
        r, g, b, a = ImageColor.getcolor(c, 'RGBA') if isinstance(c, str) else (*c, 255) if len(c) == 3 else c
        return (r, g, b, round(a * self.alpha))

    def line(self, xy, fill=None, width=1, joint=None):
        self.d.line([self.point(p) for p in xy], fill=self.ink(fill), width=width * GUIDE_SCALE, joint=joint)

    def ellipse(self, xy, fill=None, outline=None, width=1):
        self.d.ellipse(self.bounds(xy), fill=self.ink(fill), outline=self.ink(outline), width=width * GUIDE_SCALE)

    def polygon(self, xy, fill=None, outline=None, width=1):
        self.d.polygon([self.point(p) for p in xy], fill=self.ink(fill), outline=self.ink(outline), width=width * GUIDE_SCALE)

    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(self.bounds(xy), radius=radius * GUIDE_SCALE, fill=self.ink(fill), outline=self.ink(outline), width=width * GUIDE_SCALE)
@lru_cache(maxsize=22)
def guide_layer(n):
    w, h = (GUIDE_BOX[2] - GUIDE_BOX[0], GUIDE_BOX[3] - GUIDE_BOX[1])
    out = Image.new('RGBA', (w * GUIDE_SCALE, h * GUIDE_SCALE))
    f = Frame(36 * 60)
    f.d = ScaledPen(out)
    pts = ROUTE
    line = pts[:n]
    if n > 1:
        for j in range(14, n, 22):
            x, y = pts[j]
            if not 760 < x < 918:
                dx, dy = f.tangent(pts, j)
                f.d.alpha = clamp((n - j) / 9)
                f.iso_support(x, y, dx, dy)
        f.d.alpha = 1
        f.line([(x, y + 25) for x, y in line], b.mix(f.bg, f.teal, 0.19), 13)
        f.line(line, '#1D5860', 19)
        f.line(line, '#368A82', 13)
        f.line([(x, y - 3) for x, y in line], '#9FC6AB', 2)
        j = min(range(len(pts)), key=lambda k: abs(pts[k][0] - 843))
        if n > j + 3:
            x, y = pts[j]
            dx, dy = f.tangent(pts, j)
            fading = clamp((n - j - 3) / 9)
            if fading == 1:
                f.iso_station(x, y, dx, dy)
            else:
                ov = Image.new('RGBA', out.size)
                f.d = ScaledPen(ov)
                f.iso_station(x, y, dx, dy)
                ov.putalpha(ov.getchannel('A').point(lambda a: round(a * fading)))
                out.alpha_composite(ov)
                f.d = ScaledPen(out)
        for j in (3, 27, 49, 75):
            if j < n:
                x, y = pts[j]
                f.dot(x, y, 10, '#1D5860')
                f.dot(x, y, 6, b.B['ivory'])
        x, y = line[-1]
        f.dot(x, y, 11, b.B['primary'])
    return out.resize((w, h), Image.Resampling.LANCZOS)

MODELS={
 'coupled_metro_pass':('midnight',7,(0,877,1080,1090)),
 'factory_assembly':('ivory',9,(0,710,1080,1154)),
 'elevated_station_guideway':('ivory',9,GUIDE_BOX),
}
def native(entry,t):
    theme,d,box=MODELS[entry]
    if not 0<=t<=d: raise ValueError('time outside tested origin window')
    f=Frame(theme=theme); f.t=t
    if entry=='coupled_metro_pass':f.opening()
    elif entry=='factory_assembly':f.chart()
    else:
        if t>=.28:
            n=max(1,int(len(ROUTE)*f.u(.32,2.75)))
            f.im.alpha_composite(guide_layer(n),GUIDE_BOX[:2])
    alpha=f.im.getchannel('A'); bb=alpha.getbbox()
    if bb: assert bb[0]>=box[0] and bb[1]>=box[1] and bb[2]<=box[2] and bb[3]<=box[3],(entry,bb,box)
    return f.im.crop(box)

def render(entry,time,tokens,theme):
    expected,seconds,_=MODELS[entry]
    if theme!=expected or not 0<=time<8:
        raise ValueError('Only tested review theme/time is supported')
    assert tokens['brand']['primary']==b.B['primary'] and tokens['brand']['ivory']==b.B['ivory']
    return native(entry,time*seconds/8)

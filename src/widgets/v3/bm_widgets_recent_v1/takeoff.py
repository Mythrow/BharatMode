"""Opening takeoff revision. A side-profile jet flies behind the terminal."""
from math import atan2, degrees
from .airport_base import g, p, r, l, el

def pose(t, duration):
    # Keep the jet out of view while the terminal fades into the foreground.
    u = max(0.0, min(1.0, (t - .48) / (duration - .48)))
    x = 325 + 545*u
    y = 815 - 155*u - 30*u*u
    pitch = degrees(atan2(-155 - 60*u, 545))
    return x, y, pitch, .64 - .06*u

def opening_jet(t, duration, b):
    if t < .48:
        return '', None
    x, y, pitch, scale = pose(t, duration)
    white, dark, teal = b['ivory'], b['graphite'], b['teal']
    pale, mint = b['tealSoft'], b['tealOnDark']
    # The silhouette faces right. A receding wing sits behind the fuselage;
    # the visible swept wing and engine are drawn in front.
    art = p('M8 -3L-33 -37Q-36 -40 -42 -40H-50L-18 2Z', pale, dark, 2)
    art += p('M-81 -8L-106 -45H-120L-110 -6Z', teal, dark, 2)
    art += p('M-110 -4Q-96 -12 -68 -13L80 -13Q96 -13 104 -7L121 0Q126 5 119 8Q106 13 87 13H-45Q-85 12 -113 2Q-117 -1 -110 -4Z', white, dark, 2.6)
    art += p('M-105 0Q-77 8 -48 9H97Q110 9 120 5', stroke=teal, w=3)
    art += p('M83 -10Q94 -9 101 -5L105 -2H85Z', dark)
    for v in range(-68, 76, 10):
        art += r(v, -7, 4.2, 4.5, dark, 1.5)
    art += p('M-76 -2L-113 14H-98L-59 4Z', pale, dark, 1.8)
    art += p('M25 3L-17 37Q-22 41 -31 41H-51L-23 7L-8 3Z', pale, dark, 2)
    art += l(12, 7, -42, 37, mint, 2)
    art += p('M-9 14H17Q27 14 27 22Q27 29 17 29H-6Q-14 26 -14 22Q-14 17 -9 14Z', white, dark, 2)
    art += el(19, 21.5, 5, 5.5, dark)
    return g(art, x, y, scale, pitch), (x-82, y-64, x+83, y+65)

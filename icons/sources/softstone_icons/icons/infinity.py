"""Two loops whose lines cross in the middle. A loop eases from a small arc into a wider one, then runs straight."""
from softstone_icons.parts import *

LUCIDE = 'infinity'
CATEGORY = 'signs'
TAGS = 'endless, unlimited, forever, loop'
STATUS = 'approved'
CURVE = 'the line runs on without a stop, a squircle stops it'


def draw():
    far, r, wide, ease = 5.8, 3.8, 5, 70    # middle and size of a loop, its wider arc and where that begins
    x = far - (wide - r) * math.cos(math.radians(ease))     # the middle of the wider arcs, one above and one below
    y = (wide - r) * math.sin(math.radians(ease))
    # the wider arc ends where its straight line points to the middle of the icon
    last = math.degrees(math.acos(-wide / math.hypot(x, y)) - math.atan2(y, x))
    rounds = [
        arc(12 + x, 12 + y, wide, -last, -ease),
        arc(12 + far, 12, r, -ease, ease),
        arc(12 + x, 12 - y, wide, ease, last),
    ]
    (px, py), (qx, qy) = rounds[0].way(-last), rounds[2].way(last)
    loop = [(12 - .7 * px, 12 - .7 * py), *rounds, (12 + .7 * qx, 12 + .7 * qy)]
    return Icon(line(*loop), line(*turn(loop, 180)), sign=True)

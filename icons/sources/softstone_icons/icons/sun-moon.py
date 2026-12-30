"""The moon of moon, smaller, and a whole small sun in its bite, with three rays."""
from softstone_icons.parts import *

LUCIDE = 'sun-moon'
CATEGORY = 'things'
TAGS = 'theme, light, dark mode, appearance'
STATUS = 'approved'
CURVE = 'the moon is round, a squircle with a bite is a tile'


def horned(r, bite, back, up):
    """a circle of size r without one of size bite. The arcs end `back` and `up` degrees before they cross"""
    x, y, u, v = 9, 15, 14.2, 9.8      # the two middles, on a slant of 45 degrees
    apart = math.dist((x, y), (u, v))
    a = math.degrees(math.acos((r * r + apart * apart - bite * bite) / (2 * r * apart))) + back
    b = math.degrees(math.acos((bite * bite + apart * apart - r * r) / (2 * bite * apart))) - up
    outer, inner = arc(x, y, r, a - 45, 315 - a), arc(u, v, bite, 135 + b, 135 - b)
    return [outer, tip(outer, inner), inner, tip(inner, outer)] if back else [outer, inner]


def tip(one, two):
    """where the straight run after one arc meets the straight run before the other"""
    (px, py), (qx, qy), (a, b), (c, d) = one.last, two.first, one.way(one.end), two.way(two.start)
    far = ((qx - px) * d - (qy - py) * c) / (a * d - b * c)
    return px + a * far, py + b * far, .9


def draw():
    return Icon(
        body(horned(8, 6.2, 9, 12), white=horned(8 - LINE, 6.2 + LINE, 0, 0)),
        body(round_form(14.2, 9.8, 3.7)),
        [line(*turn([(14.2, 1), (14.2, 4.3)], 90 * k, 14.2, 9.8)) for k in (0, 1)],
        line(*turn([(14.2, .7), (14.2, 3.8)], 45, 14.2, 9.8)),
    )

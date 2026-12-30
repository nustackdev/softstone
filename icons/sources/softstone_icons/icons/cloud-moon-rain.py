"""The moon of cloud-moon behind a smaller cloud with two drops."""
from softstone_icons.parts import *

LUCIDE = 'cloud-moon-rain'
CATEGORY = 'things'
TAGS = 'night rain, weather, shower, forecast'
STATUS = 'approved'
CURVE = 'lobes and moon are round, ours made eight sides of a lobe and a tile of the moon'


def horned(r, bite, back, up):
    """a circle of size r without one of size bite. The arcs end `back` and `up` degrees before they cross"""
    x, y, u, v = 16.4, 7.6, 19.5, 4.5      # the two middles, on a slant of 45 degrees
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
    k, x, y = 0.58, 0.42, 5.88        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (.8, .4)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(horned(6.5, 4.05, 9, 12), white=horned(6.5 - LINE, 4.05 + LINE, 0, 0)),
        clear([(8, 8.2), (11.9, 8.2), (13.2, 11), (8, 11)]),      # a square end beside the cloud
        over(body(lobes)),
        line((5, 19.6), (5, 23)), line((9.8, 19.6), (9.8, 23)),
    )

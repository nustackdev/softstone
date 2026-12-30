"""The moon of moon and a small star with four points in its bite."""
from softstone_icons.parts import *

LUCIDE = 'moon-star'
CATEGORY = 'things'
TAGS = 'night, sleep, do not disturb, clear sky'
STATUS = 'approved'
CURVE = 'the moon is round, a squircle with a bite is a tile'


def horned(r, bite, back, up):
    """a circle of size r without one of size bite. The arcs end `back` and `up` degrees before they cross"""
    x, y, u, v = 11.6, 12.4, 16.7, 7.3      # the two middles, on a slant of 45 degrees
    apart = math.dist((x, y), (u, v))
    a = math.degrees(math.acos((r * r + apart * apart - bite * bite) / (2 * r * apart))) + back
    b = math.degrees(math.acos((bite * bite + apart * apart - r * r) / (2 * bite * apart))) - up
    outer, inner = arc(x, y, r, a - 45, 315 - a), arc(u, v, bite, 135 + b, 135 - b)
    return [outer, tip(outer, inner), inner, tip(inner, outer)] if back else [outer, inner]


def tip(one, two):
    """where the straight run after one arc meets the straight run before the other"""
    (px, py), (qx, qy), (a, b), (c, d) = one.last, two.first, one.way(one.end), two.way(two.start)
    far = ((qx - px) * d - (qy - py) * c) / (a * d - b * c)
    return px + a * far, py + b * far, 1.4


def draw():
    x, y = 18.4, 5.6
    star = dot(x, y, ink=True)      # solid in both states, it is too small for a line inside
    star.points = []
    for k in range(4):
        star.points += turn([(x, y - 6.6, .5), (x + 1.8, y - 1.8, 1.2)], 90 * k, x, y)
    for k in (6, 4, 2, 0):
        star.points = blunt(star.points, k, 2.2, .7)
    return Icon(body(horned(10.6, 6.6, 8, 12), white=horned(10.6 - LINE, 6.6 + LINE, 0, 0)), star)

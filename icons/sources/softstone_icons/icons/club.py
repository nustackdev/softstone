"""The suit of a playing card: three round leaves on a flared foot."""
from softstone_icons.parts import *

LUCIDE = 'club'
CATEGORY = 'things'
TAGS = 'cards, suit, poker, game'
STATUS = 'approved'
CURVE = 'three round leaves, with our curve they are boxes'


def lobes(circles, trim=13):
    """round lobes joined to one form, clockwise. Where two meet, a soft inside corner"""
    n, meet = len(circles), []
    for k, (x, y, r) in enumerate(circles):
        x2, y2, r2 = circles[(k + 1) % n]
        d, a = math.dist((x, y), (x2, y2)), math.atan2(y2 - y, x2 - x)
        a -= math.acos((r * r - r2 * r2 + d * d) / (2 * d * r))
        meet.append((x + r * math.cos(a), y + r * math.sin(a)))
    out = []
    for k, (x, y, r) in enumerate(circles):
        first, last = (math.degrees(math.atan2(q[1] - y, q[0] - x)) for q in (meet[k - 1], meet[k]))
        out += [arc(x, y, r, first + trim, first + (last - first) % 360 - trim),
                (*meet[k], r * math.sin(math.radians(trim)))]
    return out


def draw():
    foot = dot(12, 20)
    foot.points = [(11, 14, .4), (13, 14, .4), (13.1, 20, 1.4), (15.8, 22.9, 1), (8.2, 22.9, 1), (10.9, 20, 1.4)]
    return Icon(foot, body(lobes([(12, 6.6, 5.4), (17.3, 14, 5.4), (6.7, 14, 5.4)])))

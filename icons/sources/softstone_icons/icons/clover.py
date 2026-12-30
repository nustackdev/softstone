"""Four leaves shaped like hearts, and a stem to the lower left."""
from softstone_icons.parts import *

LUCIDE = 'clover'
CATEGORY = 'things'
TAGS = 'luck, lucky, four leaf, shamrock, plant'
STATUS = 'approved'
CURVE = 'eight round lobes, with our curve it is a maltese cross'
ALLOWED = {'thick': 'the stem runs into the notch between two leaves'}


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
    leaf = [(9.1, 4.8), (14.9, 4.8)]
    return Icon(
        body(lobes([(*p, 3.4) for k in range(4) for p in turn(leaf, 90 * k)])),
        line((2, 22), (7.2, 16.8), ink=True),
        line((17.4, 6.6), (6.6, 17.4), filled=((17.4, 6.6), (8.3, 15.7))), line((6.6, 6.6), (17.4, 17.4)),
    )

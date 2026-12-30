"""A lettuce leaf: a wavy edge and a long vein that runs out as the stem."""
from softstone_icons.parts import *

LUCIDE = 'leafy-green'
CATEGORY = 'things'
TAGS = 'lettuce, salad, vegetable, kale, spinach, leaf'
STATUS = 'approved'
CURVE = 'a ruffled edge is round lobes, with our curve it is a crumpled sheet'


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
    right = [(15, 4.8, 3.8), (17.2, 10.6, 4), (15.8, 17, 4.1)]
    left = [(24 - x, y, r) for x, y, r in right[::-1]]
    edge = lobes(right + left)
    edge[4:7] = [arc(15.8, 17, 4.1, edge[4].start, 62), (12, 25, 1.4), arc(8.2, 17, 4.1, 118, edge[6].end)]
    vein, top = (12, 22), (12, 5.6)
    return Icon(body(turn(edge, 45)), line(*turn([(12, 26.8), vein], 45), ink=True),
                line(*turn([vein, top], 45), ink=False, filled=turn([(12, 19.4), top], 45)))

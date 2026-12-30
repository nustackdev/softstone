"""Three rows, and the way back round of rotate-ccw beside the two short ones."""
from softstone_icons.parts import *

LUCIDE = 'list-restart'
CATEGORY = 'signs'
TAGS = 'reset list, start over, replay, queue'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner, as in rotate-ccw'}


def draw():
    x, y, r, wing = 16.1, 16, 5.6, 4.2
    tip = x - r, y - r * (math.sqrt(2) - 1)     # on the tangent of the end of the arc
    parts = [line((2.5, row), (end, row)) for row, end in ((5, 21.5), (12, 7.2), (19, 7.2))] + [
        line(arc(x, y, r, 165, -135), (tip[0] + .3, tip[1] - .3)),
        line((tip[0], tip[1] - wing), (*tip, .8), (tip[0] + wing, tip[1])),
    ]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)

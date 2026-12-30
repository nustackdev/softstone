"""A calendar with the two arrows of `folder-sync` in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'calendar-sync'
CATEGORY = 'people'
TAGS = 'refresh calendar, synchronise, update, recurring'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner, as in refresh-cw'}


def draw():
    x, y, r, wing = 16.9, 16.9, 4.9, 3.9
    tip = x + r, y - r * (math.sqrt(2) - 1)     # on the tangent of the end of the arc
    half = [line(arc(x, y, r, 195, 315), (tip[0] - .2, tip[1] - .2), ink=True),
            line((tip[0], tip[1] - wing), (*tip, .8), (tip[0] - wing, tip[1]), ink=True)]
    other = [line(*turn(p.points, 180, x, y), ink=True) for p in half]
    return Icon(month(), clear(box(9, 9, 27, 27, 0)), half, other)

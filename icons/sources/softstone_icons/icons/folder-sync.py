"""A folder, and the two arrows of refresh-cw over its lower left corner, in a larger field than other tools."""
from softstone_icons.parts import *

LUCIDE = 'folder-sync'
CATEGORY = 'files'
TAGS = 'refresh folder, synchronise, update, backup'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner, as in refresh-cw'}


def draw():
    x, y, r, wing = 7.3, 16.2, 5.2, 4.1
    tip = x + r, y - r * (math.sqrt(2) - 1)     # on the tangent of the end of the arc
    half = [line(arc(x, y, r, 195, 315), (tip[0] - .2, tip[1] - .2), ink=True),
            line((tip[0], tip[1] - wing), (*tip, .8), (tip[0] - wing, tip[1]), ink=True)]
    other = [line(*turn(p.points, 180, x, y), ink=True) for p in half]
    return Icon(folder(seams=False), clear(box(-1, 8.3, 15.3, 27, 0, 3, 0, 0)), half, other)

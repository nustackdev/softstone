"""Off: the two arrows of refresh-cw struck through. What lies below the slash leans on it, the white runs along
its upper side only, or the arcs would fall into crumbs."""
from softstone_icons.parts import *

LUCIDE = 'refresh-cw-off'
CATEGORY = 'arrows'
TAGS = 'no sync, stop reload, no update, disabled'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    half = turning(180, clockwise=True)
    other = [line(*turn(p.points, 180), **p.more) for p in turning(176, clockwise=True)]
    return Icon(half, other, clear([(0, 0), (24, 24), (26, 22), (2, -2)]),
                line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True)

"""Two arrows that chase each other round one circle, the other way round than refresh-cw."""
from softstone_icons.parts import *

LUCIDE = 'refresh-ccw'
CATEGORY = 'arrows'
TAGS = 'reload, sync, update, again'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    half = turning(0)
    return Icon(half, [line(*turn(p.points, 180), **p.more) for p in half], sign=True)

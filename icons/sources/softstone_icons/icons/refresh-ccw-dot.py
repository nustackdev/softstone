"""The two arrows of refresh-ccw round a dot."""
from softstone_icons.parts import *

LUCIDE = 'refresh-ccw-dot'
CATEGORY = 'arrows'
TAGS = 'reload, sync, update, live'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    half = turning(0)
    return Icon(half, [line(*turn(p.points, 180), **p.more) for p in half], dot(12, 12, 1.9), sign=True)

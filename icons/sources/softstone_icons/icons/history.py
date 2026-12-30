"""The way back round a clock: the turning arrow and two hands."""
from softstone_icons.parts import *

LUCIDE = 'history'
CATEGORY = 'people'
TAGS = 'recent, past, undo, versions'
STATUS = 'approved'
CURVE = 'the way back turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    return Icon(turning(180), line((12.4, 6.8), (12.4, 12.6, 1.2), (16.2, 14.6), heavy=2.4), sign=True)

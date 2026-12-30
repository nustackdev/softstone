"""One round line, open on the left, that runs into its head."""
from softstone_icons.parts import *

LUCIDE = 'rotate-ccw'
CATEGORY = 'arrows'
TAGS = 'restart, reset, undo, turn back'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    return Icon(turning(180), sign=True)

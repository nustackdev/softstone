"""One round line, open on the right, that runs into its head."""
from softstone_icons.parts import *

LUCIDE = 'rotate-cw'
CATEGORY = 'arrows'
TAGS = 'reload, turn, again, restart'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    return Icon(turning(0, clockwise=True), sign=True)

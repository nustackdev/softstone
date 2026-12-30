"""A round turn to the right that runs out into an arrow to the left. It is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'iteration-cw'
CATEGORY = 'arrows'
TAGS = 'loop, sprint, cycle, repeat, agile'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'


def draw():
    x, y, r = 12.8, 10.4, 8
    return Icon(line(arc(x, y, r, 180, 450), (3.4, y + r), heavy=2.4),
                line((7, y + r - 4), (3, y + r, 2.4), (7, y + r + 4), heavy=2.4), sign=True)

"""One round turn to the left that runs out into an arrow to the right. The mirror image of iteration-cw."""
from softstone_icons.parts import *

LUCIDE = 'iteration-ccw'
CATEGORY = 'arrows'
TAGS = 'loop, sprint, cycle, repeat, agile'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'


def draw():
    x, y, r = 11.2, 10.4, 8
    return Icon(line(arc(x, y, r, 0, -270), (20.6, y + r), heavy=2.4),
                line((17, y + r - 4), (21, y + r, 2.4), (17, y + r + 4), heavy=2.4), sign=True)

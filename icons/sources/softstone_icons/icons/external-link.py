"""A sheet whose corner is open for an arrow that leaves it."""
from softstone_icons.parts import *

LUCIDE = 'external-link'
CATEGORY = 'arrows'
TAGS = 'open, new window, leave'
STATUS = 'approved'


def draw():
    parts = arrow(-45, 17, 7, 11.8, 5.4, 2.4)
    for part in parts:      # it grows inwards
        part.more.update(ink=True, heavy=2.4, filled=move(part.points, -.1, .1))
    return Icon(body(box(1.5, 4, 20, 22.5, FIRM, FIRM, BIG, FIRM)), clear(box(10.6, 0, 24, 13.4, 0, 0, 0, 3)), parts)

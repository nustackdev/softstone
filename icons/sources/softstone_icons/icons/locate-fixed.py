"""The ring of locate with a dot in the middle: found."""
from softstone_icons.parts import *

LUCIDE = 'locate-fixed'
CATEGORY = 'things'
TAGS = 'my position, gps on, found, target'
STATUS = 'approved'


def draw():
    ticks = [line(*turn([(12, 1), (12, 5.4)], 90 * k), heavy=2.4) for k in range(4)]
    ring = line(*round_form(12, 12, 6.8), closed=True, heavy=2.4)
    return Icon(ring, ticks, dot(12, 12, 2.6), sign=True)

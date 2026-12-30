"""Three equal waves, one above the other."""
from softstone_icons.parts import *

LUCIDE = 'waves'
CATEGORY = 'things'
TAGS = 'water, sea, ocean, swim, pool'
STATUS = 'approved'


def wave(y):
    """two crests and two troughs around the height y"""
    return [(1.7, y), (4.5, y + 2.2, 2.4), (9.5, y - 2.2, 2.6), (14.5, y + 2.2, 2.6), (19.5, y - 2.2, 2.4), (22.3, y)]


def draw():
    return Icon([line(*wave(y)) for y in (5.4, 12, 18.6)], sign=True)

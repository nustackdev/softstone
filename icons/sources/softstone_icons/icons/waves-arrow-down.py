"""Two waves and an arrow that points down above them."""
from softstone_icons.parts import *

LUCIDE = 'waves-arrow-down'
CATEGORY = 'things'
TAGS = 'low tide, water level, sink, depth'
STATUS = 'approved'


def wave(y):
    """two crests and two troughs around the height y"""
    return [(1.7, y), (4.5, y + 2.2, 2.4), (9.5, y - 2.2, 2.6), (14.5, y + 2.2, 2.6), (19.5, y - 2.2, 2.4), (22.3, y)]


def draw():
    return Icon([line(*wave(y), heavy=2.4) for y in (14.5, 20.2)],
                [line(*p.points, heavy=2.4) for p in arrow(90, 12, 5.85, 8.8, 4.4, 2.6)], sign=True)

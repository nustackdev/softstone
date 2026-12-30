"""A hull with a window, two fins that end level with the tail and a flame, on its way to the upper right."""
from softstone_icons.parts import *

LUCIDE = 'rocket'
CATEGORY = 'things'
TAGS = 'launch, start, deploy, fast'
STATUS = 'approved'


def slanted(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 11.8, 12.2), 45, 11.8, 12.2)


def draw():
    hull = slanted(mirror([(-3.8, 5, .8), (-5.2, -1.6, (3.6, 4)), (-4.8, -8.8, (3.2, 5)), (0, -15.9, 2.6)], 0))
    fin = [(-2.6, 4.5, .3), (-8.4, 7.4, 1.4), (-9.6, .2, 3), (-3, -4.6, .3)]
    other = [(-x, y, bend) for x, y, bend in reversed(fin)]
    flame = dot(12, 12)     # solid in both states: too small for a white inside
    flame.points = slanted([(-2.2, 7, .8), (2.2, 7, .8), (1, 13.6, 1), (-1, 13.6, 1)])
    return Icon(
        body(slanted(fin)), body(slanted(other)), clear(hull), body(hull),
        dot(*slanted([(0, -4)])[0], 1.4),
        flame,
    )

"""An open jaw to the upper right on a straight handle."""
from softstone_icons.parts import *

LUCIDE = 'wrench'
CATEGORY = 'things'
TAGS = 'tool, repair, fix, settings'
STATUS = 'approved'


def slanted(half):
    """one half drawn standing around x = 0, then the whole laid to the upper right"""
    return turn(move(mirror(half, 0), 11.7, 12.3), 45, 11.7, 12.3)


def draw():
    foot = [(-3, 13, 2.6), (-3, 1, 2), (-7.5, -2.8, 2.8)]
    slot = (-1.8, -5.6, 1)
    shape = slanted([*foot, (-7.5, -8.3, 2.6), (-3.9, -12.1, 1.2), (-1.8, -12.1, 1), slot])
    white = grow(slanted([*foot, (-7.5, -8.3, 2.6), (-1.8, -13, 1.4), slot]), -LINE)    # no white in the flat tips
    return Icon(body(shape, white=white))

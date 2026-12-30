"""The corners of scan around the heart, drawn smaller."""
from softstone_icons.parts import *

LUCIDE = 'scan-heart'
CATEGORY = 'layout'
TAGS = 'health, pulse, measure, favourite'
STATUS = 'approved'


def draw():
    s = .6      # the heart as it is, around the middle
    half = [(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)]
    pairs = [(x, y, bend if isinstance(bend, tuple) else (bend, bend)) for x, y, bend in half]
    small = [(12 + (x - 12) * s, 12.2 + (y - 12) * s, (a * s, b * s)) for x, y, (a, b) in pairs]
    return Icon(corners(3, 4, 3.4), body(mirror(small)), sign=True)

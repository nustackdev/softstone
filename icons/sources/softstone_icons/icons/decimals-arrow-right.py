"""A point, the 0 of softstone display twice and an arrow to the right: one place more."""
from softstone_icons.parts import *

LUCIDE = 'decimals-arrow-right'
CATEGORY = 'signs'
TAGS = 'more decimals, precision, number format'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    def zero(x):
        return line(*round_form(x, 6.1, 2.4, 3.8), closed=True, heavy=2.4)
    hand = [line(*p.points, heavy=2.4) for p in arrow(0, 15.6, 17.8, 13, 4.4, 2)]
    return Icon(dot(2.9, 9.55), zero(9.1), zero(18.3), hand, sign=True)

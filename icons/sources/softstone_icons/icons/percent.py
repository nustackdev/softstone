"""The percent sign of softstone display: a slant between two narrow rings."""
from softstone_icons.parts import *

LUCIDE = 'percent'
CATEGORY = 'signs'
TAGS = 'rate, share, discount, ratio'
STATUS = 'approved'


def draw():
    parts = ([line(*round_form(x, y, 2.7, 3.3), closed=True) for x, y in ((5.7, 6.3), (18.3, 17.7))]
             + [line((18.8, 3), (5.2, 21))])
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)

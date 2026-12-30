"""The & of softstone display, one line: from the foot up the long slant, round the loop and through the bowl."""
from softstone_icons.parts import *

LUCIDE = 'ampersand'
CATEGORY = 'writing'
TAGS = 'and, symbol, character, join'
STATUS = 'approved'


def draw():
    return Icon(
        line((21, 20.8), (6.8, 8, 1.8), (6.8, 3, 3), (15.4, 3, 3), (15.4, 8.8, 2.2), (3.8, 13.2, 2.4), (3.8, 20.8, 3.7),
             (14.6, 20.8, 3.7), (20.4, 13)),
        sign=True,
    )

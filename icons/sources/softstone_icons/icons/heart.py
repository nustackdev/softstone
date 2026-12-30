"""One bend for each shoulder, a long bend into each side."""
from softstone_icons.parts import *

LUCIDE = 'heart'
CATEGORY = 'things'
TAGS = 'like, love, favourite'
STATUS = 'approved'


def draw():
    return Icon(body(mirror([
        (12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9),
    ])))

"""The sign pi in a plain sheet: a bar on two legs, the right one ends in a small foot."""
from softstone_icons.parts import *

LUCIDE = 'square-pi'
CATEGORY = 'status'
TAGS = 'math, constant, number, formula'
STATUS = 'approved'


def draw():
    return Icon(
        square(), line((6.8, 7.6), (17.2, 7.6)), line((9.4, 7.6), (9.4, 17)),
        line((14.2, 7.6), (14.2, 16, 2), (17, 16)),
    )

"""Two ways that become one and go up."""
from softstone_icons.parts import *

LUCIDE = 'merge'
CATEGORY = 'arrows'
TAGS = 'join, combine, unite, branch'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 2.4), (12, 13.4, 3.6), (3.6, 21.8)),
        line((7, 6.8), (12, 1.8, 2.6), (17, 6.8)),
        line((14.2, 15.6), (20.4, 21.8)),
        sign=True,
    )

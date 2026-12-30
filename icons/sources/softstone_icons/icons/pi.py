"""The sign of `square-pi` on its own: a bar on two legs, the right one ends in a small foot."""
from softstone_icons.parts import *

LUCIDE = 'pi'
CATEGORY = 'writing'
TAGS = 'math, constant, number, greek'
STATUS = 'approved'


def draw():
    return Icon(
        line((3, 4.5), (21, 4.5)), line((7.7, 4.5), (7.7, 20.5)), line((15.6, 4.5), (15.6, 19.5, 3), (20.4, 19.5)),
        sign=True,
    )

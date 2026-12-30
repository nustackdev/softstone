"""The P of `circle-parking` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-parking'
CATEGORY = 'status'
TAGS = 'car, garage, lot, sign'
STATUS = 'approved'


def draw():
    return Icon(
        square(), line((9.2, 17), (9.2, 7.2, .8), (15.6, 7.2, (3.8, 2.85)), (15.6, 12.9, (2.85, 3.8)), (9.2, 12.9)),
    )

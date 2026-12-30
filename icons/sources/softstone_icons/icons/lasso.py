"""A rope laid in a wide loop, its knot, and its short loose end. The knot stands inside the corner of the loop and
keeps its eye when filled, so it is no message."""
from softstone_icons.parts import *

LUCIDE = 'lasso'
CATEGORY = 'layout'
TAGS = 'select, free form, rope, catch'
STATUS = 'approved'


def draw():
    x, y = 7.4, 15.8
    return Icon(
        line(*round_form(12, 8.9, 8.8, 6.9), closed=True, heavy=2.6),
        line((x, y), (x, 19.6, 2.4), (10.5, 21.8), heavy=2.6),
        clear(round_form(x, y, 3.4)), line(*round_form(x, y, 2.4), closed=True, heavy=2.4),
        sign=True,
    )

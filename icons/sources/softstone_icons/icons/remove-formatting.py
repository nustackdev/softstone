"""A leaning T between its bars, and an x beside its foot. The x stays 2 when filled, or it is a blot."""
from softstone_icons.parts import *

LUCIDE = 'remove-formatting'
CATEGORY = 'writing'
TAGS = 'clear styles, plain text, unformat, reset'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 6.6), (2.5, 3, 1.4), (19.5, 3, 1.4), (19.5, 6.6)), line((11.6, 3), (7.4, 20)),
        line((3, 20), (11.6, 20)), [line(*p.points, heavy=LINE) for p in x_mark(18.6, 18, 3.4)],
        sign=True,
    )

"""subscript with the 2 above: the same x and the same 2."""
from softstone_icons.parts import *

LUCIDE = 'superscript'
CATEGORY = 'writing'
TAGS = 'power, exponent, above, squared'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.1, 7.8), (12.1, 22.4), heavy=2.5), line((12.1, 7.8), (2.1, 22.4), heavy=2.5),
        clear(box(-3, 4.8, 14, 9.2, 0)), clear(box(-3, 21.0, 14, 25.4, 0)),
        line((16.4, 3), (21, 3, 2.7), (21, 5.9, 1.5), (14.6, 11.6), heavy=2.3),
        line((15.9, 10.2), (22.2, 10.2), heavy=2.3),
        clear(box(13.6, 11.2, 24, 13.2, 0)), clear(box(13.2, 6.8, 15.6, 13.2, 0)),
        sign=True,
    )

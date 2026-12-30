"""An arrow down, beside it the 0 of softstone display over its 1, as high as the letters of arrow-down-a-z.

Filled they are 2.4."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-0-1'
CATEGORY = 'arrows'
TAGS = 'sort ascending, numerical, order, numbers'
STATUS = 'approved'


def draw():
    zero = line(*round_form(18.6, 6.45, 2.3, 3.55), closed=True)
    one = [line((19.6, 13.1), (19.6, 22.2)), line((16.2, 16.6), (19.5, 14.7))]
    for part in [zero, *one]:
        part.more['heavy'] = 2.4
    return Icon(zero, one, arrow(90, x=7, y=12.1, long=20, wing=5, bend=2.6), sign=True)

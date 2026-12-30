"""An arrow up, beside it the 0 of softstone display over its 1, as high as the letters of arrow-up-a-z.

Filled they are 2.4."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-0-1'
CATEGORY = 'arrows'
TAGS = 'sort descending, numerical, order, numbers'
STATUS = 'approved'


def draw():
    zero = line(*round_form(18.6, 6.45, 2.3, 3.55), closed=True)
    one = [line((19.6, 13.1), (19.6, 22.2)), line((16.2, 16.6), (19.5, 14.7))]
    for part in [zero, *one]:
        part.more['heavy'] = 2.4
    return Icon(zero, one, arrow(270, x=7, y=11.9, long=20, wing=5, bend=2.6), sign=True)

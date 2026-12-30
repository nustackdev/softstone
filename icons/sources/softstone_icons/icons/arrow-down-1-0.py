"""An arrow down, beside it the 1 of softstone display over its 0, as high as the letters of arrow-down-a-z.

Filled they are 2.4."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-1-0'
CATEGORY = 'arrows'
TAGS = 'sort descending, numerical, order, numbers'
STATUS = 'approved'


def draw():
    zero = line(*round_form(18.6, 17.65, 2.3, 3.55), closed=True)
    one = [line((19.6, 1.9), (19.6, 11)), line((16.2, 5.4), (19.5, 3.5))]
    for part in [zero, *one]:
        part.more['heavy'] = 2.4
    return Icon(zero, one, arrow(90, x=7, y=12.1, long=20, wing=5, bend=2.6), sign=True)

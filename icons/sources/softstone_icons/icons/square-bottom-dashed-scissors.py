"""The scissors of `square-scissors` in the sheet of `square-dashed-bottom`."""
from softstone_icons.parts import *

LUCIDE = 'square-bottom-dashed-scissors'
CATEGORY = 'status'
TAGS = 'cut here, coupon, trim, snip'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2)), [opening(box(x, 20, x + 3, 24, 0)) for x in (6, 15)],
        [clear(box(x, 21, x + 3, 24, 0)) for x in (6, 15)],      # not as deep: the black under the ring stays 2
        [line(*round_form(8.1, y, 2.1), closed=True) for y in (8.1, 15.9)],
        line((9.6, 9.6), (17, 17)), line((9.6, 14.4), (17, 7)),
    )

"""The scissors, smaller, and the dashed line they cut along."""
from softstone_icons.parts import *

LUCIDE = 'scissors-line-dashed'
CATEGORY = 'layout'
TAGS = 'cut here, coupon, tear off, trim'
STATUS = 'approved'


def draw():
    r = 2.6
    edge = r * REACH / math.sqrt(2)
    return Icon(
        [line(*round_form(4.6, y, r), closed=True, heavy=2.4) for y in (6.2, 17.8)],
        line((4.6 + edge, 6.2 + edge), (15, 16.6), heavy=2.4), line((4.6 + edge, 17.8 - edge), (15, 7.4), heavy=2.4),
        line((15.4, 12), (18, 12), heavy=2.4), line((20.2, 12), (22.8, 12), heavy=2.4), sign=True,
    )

"""A ring, open at the upper right, and the hand of `gauge` that points out of it."""
from softstone_icons.parts import *

LUCIDE = 'circle-gauge'
CATEGORY = 'status'
TAGS = 'speed, dashboard, meter, performance, dial'
STATUS = 'approved'


def draw():
    return Icon(
        line(*round_form(12, 12, 9.5), closed=True),
        clear(box(15, 0, 24, 9, 0)),
        dot(12, 12, 2.4),
        line((12, 12), (19.2, 4.8)),
        sign=True,
    )

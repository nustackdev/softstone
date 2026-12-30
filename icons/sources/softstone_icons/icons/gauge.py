"""A dial of our round form, open below in both states, and a hand that starts at its middle."""
from softstone_icons.parts import *

LUCIDE = 'gauge'
CATEGORY = 'media'
TAGS = 'speed, dashboard, meter, performance'
STATUS = 'approved'


def draw():
    return Icon(
        line(*round_form(12, 12.6, 9.6), closed=True),
        clear([(12, 12.6), (24, 22.4), (24, 26), (0, 26), (0, 22.4)]),
        dot(12, 13.4, 1.9),
        line((12, 13.4), (16.7, 8.7)),
        sign=True,
    )

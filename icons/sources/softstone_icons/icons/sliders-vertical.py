"""The three tracks of sliders-horizontal, standing."""
from softstone_icons.parts import *

LUCIDE = 'sliders-vertical'
CATEGORY = 'layout'
TAGS = 'filter, settings, controls, adjust, mixer'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 2), (5.5, 10.4)), line((5.5, 14), (5.5, 22)), line((2.5, 14), (8.5, 14), heavy=4),
        line((12, 2), (12, 8)), line((12, 11.6), (12, 22)), line((9, 8), (15, 8), heavy=4),
        line((18.5, 2), (18.5, 12.4)), line((18.5, 16), (18.5, 22)), line((15.5, 16), (21.5, 16), heavy=4),
    )

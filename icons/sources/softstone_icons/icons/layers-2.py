"""A sheet seen from above, and the front edge of one more. With two there is room for a taller sheet."""
from softstone_icons.parts import *

LUCIDE = 'layers-2'
CATEGORY = 'layout'
TAGS = 'stack, levels, two sheets, overlay'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, .9, 3.6), (24, 8.4, 3), (12, 15.9, 3.6), (0, 8.4, 3)]),
        line((1.9, 14.4), (12, 20.72, 3.6), (22.1, 14.4)),
    )

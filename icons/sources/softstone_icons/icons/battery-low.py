"""The cell of battery with one bar of three."""
from softstone_icons.parts import *

LUCIDE = 'battery-low'
CATEGORY = 'media'
TAGS = 'power, empty, charge, energy'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 5.5, 18.5, 18.5, FIRM, FIRM, 4, FIRM)), line((21.7, 9.5), (21.7, 14.5), heavy=2.4),
        line((6.25, 9.5), (6.25, 14.5)),
    )

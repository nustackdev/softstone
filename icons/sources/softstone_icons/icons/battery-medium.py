"""The cell of battery with two bars of three."""
from softstone_icons.parts import *

LUCIDE = 'battery-medium'
CATEGORY = 'media'
TAGS = 'power, half, charge, energy'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 5.5, 18.5, 18.5, FIRM, FIRM, 4, FIRM)), line((21.7, 9.5), (21.7, 14.5), heavy=2.4),
        [line((x, 9.5), (x, 14.5)) for x in (6.25, 10)],
    )

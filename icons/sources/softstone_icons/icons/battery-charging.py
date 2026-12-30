"""The cell of battery with the bolt of cloud-lightning. When outlined the cell opens for it."""
from softstone_icons.parts import *

LUCIDE = 'battery-charging'
CATEGORY = 'media'
TAGS = 'power, plugged in, energy, bolt'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 5.5, 18.5, 18.5, FIRM, FIRM, 4, FIRM)), line((21.7, 9.5), (21.7, 14.5), heavy=2.4),
        opening(box(8, 4, 14.8, 9, 0)), opening(box(5.2, 15, 12, 20, 0)),
        line((11.1, 7.7), (7.3, 12, .8), (12.7, 12, .8), (8.9, 16.3)),
    )

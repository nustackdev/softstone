"""A tall chip with three pins on each side and three lines on its face."""
from softstone_icons.parts import *

LUCIDE = 'microchip'
CATEGORY = 'code'
TAGS = 'processor, chip, ic, hardware, semiconductor'
STATUS = 'approved'


def draw():
    rows = 6, 12, 18
    return Icon(
        [line((x, y), (x + 5, y), ink=True) for x in (1.2, 17.8) for y in rows],
        body(box(5.7, 1.3, 18.3, 22.7, 3.2, 3.2, 3.2, 3.2)),
        [line((9.3, y), (14.7, y)) for y in rows],
    )

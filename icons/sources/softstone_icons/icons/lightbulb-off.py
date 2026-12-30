"""Off: the bulb of lightbulb, struck through. The lower part leans on the slash, the white runs along its
upper side only."""
from softstone_icons.parts import *

LUCIDE = 'lightbulb-off'
CATEGORY = 'things'
TAGS = 'no idea, no tips, hint off, light off'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(8, 18.2, 1.4), (8, 14.8, 1.8), (3.3, 11.2, (3.3, 3.8)), (4.5, 1, (6.4, 7.5))])),
        opening([(11.4, 13), (14.9, 16.5), (11.4, 16.2)]),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((8.6, 21.9), (15.4, 21.9), filled=((8.6, 21.6), (15.4, 21.6)), heavy=2.8),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )

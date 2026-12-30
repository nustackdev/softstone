"""Off: the acorn, struck through. The lower half leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'nut-off'
CATEGORY = 'things'
TAGS = 'nut free, allergy, acorn, no nuts'
STATUS = 'approved'


def nut():
    return [
        line((12, 1.2), (12, 4.4), ink=True),
        body(mirror([(12, 23.2, 1.2), (9, 21.8, 1.6), (4, 20.4, (3.4, 6.4)), (4, 10, .6)])),
        body(mirror([(1.4, 12, 2), (1.8, 3.2, (6.4, 7))])),
        seam((4, 13), (20, 13)),
    ]


def draw():
    return Icon(
        nut(), clear(box(16.6, 12, 24, 17.4, 0)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )

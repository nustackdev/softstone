"""The face of `frown` under two brows that fall to the middle."""
from softstone_icons.parts import *

LUCIDE = 'angry'
CATEGORY = 'people'
TAGS = 'emoji, mad, upset, face, reaction'
STATUS = 'approved'


def draw():
    return Icon(
        circle(), dot(8.6, 10.6), dot(15.4, 10.6),
        line((6.2, 7.4), (10.4, 9.6)), line((17.8, 7.4), (13.6, 9.6)),
        line((7, 17.8), (12, 13, 6.8), (17, 17.8)),
    )

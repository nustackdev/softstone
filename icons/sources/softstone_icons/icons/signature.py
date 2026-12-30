"""A stroke that swings down from its hook, loops at the foot and runs on in a wave, over a line."""
from softstone_icons.parts import *

LUCIDE = 'signature'
CATEGORY = 'writing'
TAGS = 'sign, autograph, contract, handwriting'
STATUS = 'approved'


def draw():
    return Icon(
        line((17.4, 6.8), (17.4, 2.2, (3, 2.6)), (11.8, 2.2, (2.8, 4)), (8.6, 16, (5, 3)), (2.4, 16, (2.8, 2.7)),
             (2.4, 10.4, (2.7, 3)), (13, 10.4, (5, 3)), (14.4, 16, (2.4, 1.8)), (17.8, 16, (1.6, 1.8)),
             (18.8, 12, (1.8, 1.4)), (22, 12), heavy=2.4),
        line((2.5, 21), (21.5, 21), heavy=2.4),
        sign=True,
    )

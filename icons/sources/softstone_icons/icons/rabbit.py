"""The full head of `cat` and `dog` under two long ears."""
from softstone_icons.parts import *

LUCIDE = 'rabbit'
CATEGORY = 'life'
TAGS = 'bunny, animal, fast, pet'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(2.6, 22.8, (9, 9.4)), (2.6, 9.9, (3.6, 2.2)), (5.6, 9.2, .8), (4, 1, (3, 2.6)),
                     (10.4, 1, (2.6, 4)), (10.9, 8.4, 1)])),
        dot(8.6, 14), dot(15.4, 14),
        dot(12, 18, 1.5, 1.2),
    )

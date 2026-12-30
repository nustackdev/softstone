"""The heart with a plus in the lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'heart-plus'
CATEGORY = 'things'
TAGS = 'add favourite, like, health, donate'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])),
        badge('plus'),
        opening([(11.6, 17), (14.6, 17), (14.6, 23), (11.6, 20)]),      # a square end beside the point
    )

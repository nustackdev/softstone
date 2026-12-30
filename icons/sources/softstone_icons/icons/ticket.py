"""A card with a round bite in each side and a line to tear along."""
from softstone_icons.parts import *

LUCIDE = 'ticket'
CATEGORY = 'life'
TAGS = 'event, admission, coupon, pass, entry'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 3.8, 3.4), (22.5, 3.8, 3.4), (22.5, 9.9, .6), (20.2, 9.9, (1.7, 2.1)), (20.2, 14.1, (2.1, 1.7)),
              (22.5, 14.1, .6), (22.5, 20.2, 3.4), (1.5, 20.2, 3.4), (1.5, 14.1, .6), (3.8, 14.1, (1.7, 2.1)),
              (3.8, 9.9, (2.1, 1.7)), (1.5, 9.9, .6)]),
        line((14, 7.5), (14, 11)), line((14, 13), (14, 16.5)),
    )

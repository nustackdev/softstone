"""A bent arm: a fist, the forearm, and the round muscle above the elbow."""
from softstone_icons.parts import *

LUCIDE = 'biceps-flexed'
CATEGORY = 'people'
TAGS = 'strong, muscle, gym, power, fitness'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 22.6, (4, 4)), (3.6, 1.4, (8, 3.6)), (13.6, 1.4, 3), (13.6, 7.4, 2.4), (8.8, 7.8, 1.4),
              (9, 14.4, 1.6),
              (14.6, 9, (3.4, 4)), (23, 9, (5, 6.6)), (23, 22.6, (6.6, 9))]),
        line((11.2, 18.6), (13.8, 15.8, 2.4), (17.6, 16)),
    )

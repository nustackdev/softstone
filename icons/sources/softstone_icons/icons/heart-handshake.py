"""The heart and in it the grip of handshake: a thumb that goes round and two fingers."""
from softstone_icons.parts import *

LUCIDE = 'heart-handshake'
CATEGORY = 'things'
TAGS = 'care, charity, help, support, partner'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])),
        line((12.2, 5.8), (7.6, 10.2, 2), (10.4, 13, 1.8), (14.2, 9.4, 1.6), (19.1, 14.3),
             filled=((11.5, 5.3), (7.2, 9.9, 2), (10.4, 13, 1.8), (14.2, 9.4, 1.6), (19.1, 14.3))),
        line((14.2, 14.4), (16.7, 16.9), heavy=1.6),
        line((12.8, 17.8), (14.3, 19.3), heavy=1.6),
    )

"""The heart with a crack that runs down from its cleft."""
from softstone_icons.parts import *

LUCIDE = 'heart-crack'
CATEGORY = 'things'
TAGS = 'broken heart, breakup, sad, dislike'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])),
        line((12, 6.4), (9.2, 9.5, .8), (13.4, 12.7, .8), (10.8, 16.5),
             filled=((11.6, 5.3), (8.9, 8.6, .8), (13.4, 12.6, .8), (10.8, 16.5))),  # flush with the cleft
    )

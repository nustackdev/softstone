"""The foam stands in the mug: a round head over the rim, and a wave where foam and beer meet."""
from nuglyph.parts import *

LUCIDE = 'beer'
CATEGORY = 'life'
TAGS = 'drink, bar, pub, mug, cheers'
STATUS = 'approved'


def draw():
    return Icon(
        body([(2.6, 1.2, (8, 6.6)), (17.4, 1.2, (6.6, 8)), (17.4, 22.6, 4.4), (2.6, 22.6, 4.4)]),
        line((16.4, 12.8), (21.4, 12.8, 3), (21.4, 19, 3), (16.4, 19), ink=True),
        line((2.6, 9.4), (6.3, 7.2, 1.8), (10, 10, 1.8), (13.7, 7.2, 1.8), (17.4, 9.4)),
    )

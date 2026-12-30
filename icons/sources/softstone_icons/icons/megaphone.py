"""A horn that opens to the right, with a cuff at its narrow end and a handle below."""
from softstone_icons.parts import *

LUCIDE = 'megaphone'
CATEGORY = 'people'
TAGS = 'announce, news, campaign, marketing, speaker'
STATUS = 'approved'


def draw():
    return Icon(
        body([(7.8, 13.1, .3), (13.5, 13.6, .3), (15.1, 22.7, 2.6), (9, 22.7, 2.6)]),
        body([(1.2, 6, 3), (12.6, 6, (2.4, 4)), (19.6, 1.6, 1.4), (22.8, 1.6, 1.6),
              (22.8, 19.4, 1.6), (19.6, 19.4, 1.4), (12.6, 15, (4, 2.4)), (1.2, 15, 3)]),
        line((7, 6), (7, 15)),
    )

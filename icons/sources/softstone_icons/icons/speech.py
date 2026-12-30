"""A head from the side with nose and chin, and two waves from its mouth."""
from softstone_icons.parts import *

LUCIDE = 'speech'
CATEGORY = 'people'
TAGS = 'talk, speak, voice, say, accessibility'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.6, 22.8, 1.4), (2.4, 15.6, 2), (1.1, 12, 2), (1.1, 1.4, (6, 6.6)), (13, 1.4, (6.4, 5.4)), (13, 8, 1),
              (14.8, 12, 1), (13, 12.8, .8), (13, 18, 2.6), (9.4, 18, 1), (9.4, 22.8, 1.4)]),
        line((16.6, 9.8), (18.3, 13.4, 4), (16.6, 17), heavy=2.2),
        line((19.5, 6.4), (22.7, 13.4, 7), (19.5, 20.4), heavy=2.2),
    )

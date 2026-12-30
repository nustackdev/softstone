"""Off: the flag, struck through. The lower part leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'flag-off'
CATEGORY = 'things'
TAGS = 'unmark, no report, remove flag'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 3.6, 1.6), (8, 1.2, 3.6), (15.4, 5, 3.6), (22, 3.2, 2.2),
              (22, 14.2, 2.4), (15.6, 17, 3.6), (8, 13.2, 3.4), (3, 15.4, .3)]),
        opening([(8.7, 8.7), (24, 24), (8.7, 24)]),      # this end would run into the slash side by side
        line((4, 4.5), (4, 22.7), ink=True),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )

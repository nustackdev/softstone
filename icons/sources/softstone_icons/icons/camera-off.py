"""Off: half of the lens looks out behind the slash, in the same place in both states."""
from softstone_icons.parts import *

LUCIDE = 'camera-off'
CATEGORY = 'media'
TAGS = 'no photo, disabled, hidden, off'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 21, 5), (1.5, 6, FIRM), (6.4, 6, 1.4), (8.6, 2.5, 1.8)])),
        [seam(*round_form(12, 12.8, r), closed=True) for r in (3.6, 1.8)],      # a white disc
        clear(box(0, 0, 5, 8.05, 0)),
        clear(box(5, 0, 9.4, 6, 0)),
        slash(),
        # the visible half of the ring ends in the slash. When filled it hides there
        line((10, 9.4), (8.8, 10.6, 1.6), (8.8, 16, 3.7), (14.2, 16, 1.6), (15.4, 14.8),
             ink=True, filled=((9, 9), (15, 15))),
    )

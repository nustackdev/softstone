"""The clock of `alarm-clock` with the slash. The bell and the foot that lie on the slash go, the hand comes out from
under it, as in `timer-off`."""
from softstone_icons.parts import *

LUCIDE = 'alarm-clock-off'
CATEGORY = 'people'
TAGS = 'no alarm, silent, disabled'
STATUS = 'approved'


def draw():
    return Icon(
        line((6, 19.4), (3.2, 22.2), ink=True), body(round_form(12, 13.4, 8.7)),
        line((18.6, 2), (22, 5.4), heavy=2.4),
        seam((13.9, 11.9), (16.2, 9.6), longer=0),
        [opening(box(*b, 0)) for b in
         ((8, 4, 10.6, 8), (18, 14.8, 22, 18), (2.6, 6, 6, 9.2), (16.2, 19.4, 20, 23))],
        slash(),
        line((12.9, 12.9), (16.2, 9.6), ink=True, filled=((11, 11), (13, 13))),  # filled, the seam is the hand
    )

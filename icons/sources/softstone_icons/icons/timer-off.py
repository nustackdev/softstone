"""The body and button of `timer` with the slash. The hand of `timer` comes out from under it."""
from softstone_icons.parts import *

LUCIDE = 'timer-off'
CATEGORY = 'people'
TAGS = 'no limit, stop countdown, disabled'
STATUS = 'approved'


def draw():
    return Icon(
        line((8.6, 2.1), (15.4, 2.1)), body(round_form(12, 13.8, 9.2)),
        seam((13.9, 11.9), (16.5, 9.3), longer=0),
        [opening(box(*b, 0)) for b in
         ((7, 3.3, 10.4, 7), (18.6, 15.4, 22, 19), (2, 5, 5.4, 8.6), (17.2, 20.4, 21, 24))],
        slash(),
        line((12.9, 12.9), (16.5, 9.3), ink=True, filled=((11, 11), (13, 13))),  # filled, the seam is the hand
    )

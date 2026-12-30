"""A round body that the check cuts open: it runs out at the upper right."""
from softstone_icons.parts import *

LUCIDE = 'circle-check-big'
CATEGORY = 'status'
TAGS = 'done, complete, success, confirmed'
STATUS = 'approved'


def draw():
    check = (7.7, 10.9), (11.1, 14.3, 1.8)
    return Icon(
        circle(),
        opening([(14.2, 9.2), (16.9, 0), (24, 0), (24, 7.7)]),
        line(*check, (21.6, 3.8), filled=(*check, (24.4, 1))),
    )

"""The two peaks of mountain. A bent line parts the snow from the rock."""
from softstone_icons.parts import *

LUCIDE = 'mountain-snow'
CATEGORY = 'things'
TAGS = 'alps, winter, ski, peak, summit, cold'
STATUS = 'approved'


def draw():
    return Icon(
        body([(.2, 21.8, 4), (8.3, .8, 2.6), (12.8, 10.4, 1.2), (16.2, 6.6, 2.4), (24, 21.8, 4)]),
        line((4.1, 12.8), (13.2, 17.4, 4), (20.5, 13.6)),
    )

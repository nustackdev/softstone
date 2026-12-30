"""A round body with a button on top and one hand."""
from softstone_icons.parts import *

LUCIDE = 'timer'
CATEGORY = 'people'
TAGS = 'stopwatch, countdown, duration'
STATUS = 'approved'


def draw():
    return Icon(
        line((8.6, 2.1), (15.4, 2.1)),
        body(round_form(12, 13.8, 9.2)),
        line((10.6, 15.2), (16, 9.8)),
    )

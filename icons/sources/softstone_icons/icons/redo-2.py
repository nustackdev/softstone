"""An arrow to the right whose line comes round from below."""
from softstone_icons.parts import *

LUCIDE = 'redo-2'
CATEGORY = 'arrows'
TAGS = 'repeat, again, step forward'
STATUS = 'approved'


def draw():
    return Icon(
        line((20.6, 8.5), (3, 8.5, (6.2, 6)), (3, 20.5, (6, 6.2)), (13.5, 20.5)),
        line((15.2, 2.7), (21, 8.5, 2.6), (15.2, 14.3)),
        sign=True,
    )

"""One swing over the top that ends in a head at the lower right."""
from softstone_icons.parts import *

LUCIDE = 'redo'
CATEGORY = 'arrows'
TAGS = 'repeat, again, step forward'
STATUS = 'approved'
ALLOWED = {'thick': 'the swing and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line((2.6, 19.3), (2.6, 7.4, (8, 8)), (15, 7.4, 3.6), (21, 13.4)),
        line((21.4, 6.2), (21.4, 13.8, .8), (13.8, 13.8)),
        sign=True,
    )

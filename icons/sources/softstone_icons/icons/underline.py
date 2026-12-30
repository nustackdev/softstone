"""The U of softstone display, one bend and one firm corner, over a line."""
from softstone_icons.parts import *

LUCIDE = 'underline'
CATEGORY = 'writing'
TAGS = 'text, format, emphasis, font'
STATUS = 'approved'


def draw():
    return Icon(
        line((6.2, 3), (6.2, 16.5, (6.4, 5.8)), (17.8, 16.5, .8), (17.8, 3)),
        line((3, 21.5), (21, 21.5)),
        sign=True,
    )

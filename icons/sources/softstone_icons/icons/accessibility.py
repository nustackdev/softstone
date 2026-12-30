"""The same person, with a true round wheel."""
from softstone_icons.parts import *

LUCIDE = 'accessibility'
CATEGORY = 'life'
TAGS = 'wheelchair, disabled, a11y, inclusive, access'
STATUS = 'approved'
CURVE = 'the wheel turns, with our curve it is a tub'


def draw():
    return Icon(
        dot(10.2, 3.2, 2),
        line((10.2, 7.2), (10.2, 15.3, 2), (17, 15.3, 2), (20.2, 21.8)),
        line((10.2, 10.9), (16.2, 10.9)),
        line(arc(8, 16, 5.6, -106, -332)),
        sign=True,
    )

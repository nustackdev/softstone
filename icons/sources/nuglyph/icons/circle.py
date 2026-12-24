"""A true circle: the one icon that shows the shape it is named after. All others are round with our curve."""
from nuglyph.icon import disc
from nuglyph.parts import *

LUCIDE = 'circle'
CATEGORY = 'status'
TAGS = 'round, shape, empty, radio'
STATUS = 'approved'
ALLOWED = {'circle': 'the icon is the shape it is named after'}


def draw():
    return Icon(disc(12, 12, 10.75))

"""Four equal firm corners and no big bend: the icon shows the shape it is named after."""
from softstone_icons.parts import *

LUCIDE = 'square'
CATEGORY = 'status'
TAGS = 'shape, empty, checkbox, stop'
STATUS = 'approved'


def draw():
    return Icon(square(FIRM))

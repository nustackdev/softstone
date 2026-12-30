"""A plain sheet with a low bar above."""
from nuglyph.parts import *

LUCIDE = 'panel-top'
CATEGORY = 'layout'
TAGS = 'header, toolbar, top bar, layout'
STATUS = 'approved'


def draw():
    return Icon(square(), line((2.5, 8.5), (21.5, 8.5)))

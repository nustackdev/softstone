"""A tall board, and a circle that lies over the middle of its right side."""
from nuglyph.parts import *

LUCIDE = 'rectangle-circle'
CATEGORY = 'status'
TAGS = 'shapes, overlap, figma, mask'
STATUS = 'draft'
CURVE = 'the icon is named after a circle, with our curve it is a tile on a board'


def draw():
    return Icon(body(box(1.5, 2.6, 17.2, 21.4, 3.4)), over(body(wheel(17.2, 12, 5.7))))

"""A board, and a round form that lies over one half of it."""
from nuglyph.parts import *

LUCIDE = 'rectangle-circle'
CATEGORY = 'status'
TAGS = 'shapes, overlap, figma, mask'
STATUS = 'draft'


def draw():
    return Icon(body(box(1.3, 4.2, 14.9, 19.8, 3, 0, 0, 3)), over(body(round_form(14.9, 12, 7.8))))

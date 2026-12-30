"""A tall rectangle, all four corners alike."""
from softstone_icons.parts import *

LUCIDE = 'rectangle-vertical'
CATEGORY = 'status'
TAGS = 'shape, portrait, aspect ratio, tall'
STATUS = 'approved'


def draw():
    return Icon(body(box(4.5, 1.5, 19.5, 22.5)))

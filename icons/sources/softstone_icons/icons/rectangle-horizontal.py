"""A wide rectangle, all four corners alike."""
from softstone_icons.parts import *

LUCIDE = 'rectangle-horizontal'
CATEGORY = 'status'
TAGS = 'shape, landscape, aspect ratio, wide'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 4.5, 22.5, 19.5)))

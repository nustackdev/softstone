"""Six equal corners, one of them on top. Its upright sides stand on whole pixels at 16."""
from softstone_icons.parts import *

LUCIDE = 'hexagon'
CATEGORY = 'status'
TAGS = 'shape, geometry, polygon, node'
STATUS = 'approved'


def draw():
    half = [(12, 23.56, 2.6), (1.5, 17.5, 2.6), (1.5, 6.5, 2.6), (12, .44, 2.6)]
    return Icon(body(mirror(half)))

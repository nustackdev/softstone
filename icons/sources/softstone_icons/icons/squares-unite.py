"""Two squares that became one form."""
from softstone_icons.parts import *

LUCIDE = 'squares-unite'
CATEGORY = 'status'
TAGS = 'union, boolean, path, shape, merge, add'
STATUS = 'approved'


def draw():
    half = [(8, 16, .8), (1.5, 16, 2.8), (1.5, 1.5, 3.4), (16, 1.5, 2.8)]
    return Icon(body(half + turn(half, 180)))

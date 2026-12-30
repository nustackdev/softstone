"""The stop square of `circle-stop` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-stop'
CATEGORY = 'status'
TAGS = 'halt, end, media, abort'
STATUS = 'approved'


def draw():
    return Icon(square(), hole(box(7.5, 7.5, 16.5, 16.5, 1.8)))

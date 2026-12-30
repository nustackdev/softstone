"""The line of `sigma` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-sigma'
CATEGORY = 'status'
TAGS = 'sum, total, math, formula'
STATUS = 'approved'


def draw():
    half = [(16.4, 9.6), (16.4, 7, 1.4), (7.6, 7, .7)]
    return Icon(square(), line(*half, (11.8, 12, 1.4), *[(x, 24 - y, *b) for x, y, *b in half[::-1]]))

"""One line: two bars, and the point between them that looks to the right."""
from softstone_icons.parts import *

LUCIDE = 'sigma'
CATEGORY = 'code'
TAGS = 'sum, total, math, formula'
STATUS = 'approved'


def draw():
    half = [(18.8, 7.4), (18.8, 3, 2.6), (4.6, 3, 1.6)]
    return Icon(line(*half, (12.4, 12, 2.2), *[(x, 24 - y, *b) for x, y, *b in half[::-1]]), sign=True)

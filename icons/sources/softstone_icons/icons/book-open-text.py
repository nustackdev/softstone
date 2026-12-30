"""The open book with two short lines on each page."""
from softstone_icons.parts import *

LUCIDE = 'book-open-text'
CATEGORY = 'writing'
TAGS = 'read, docs, article, story'
STATUS = 'approved'


def draw():
    page = [(1.5, 3, FIRM), (13, 3, (6.4, 6.4)), (13, 21.7, .3), (11, 21.7, 1), (8.4, 20, 1.6), (1.5, 20, FIRM)]
    other = [(24 - x, y, bend[::-1] if isinstance(bend, tuple) else bend) for x, y, bend in page][::-1]
    rows = [line((x, y), (x + 3.4, y)) for y in (9.2, 13.8) for x in (5.4, 15.2)]
    return Icon(body(page), body(other), seam((12, 6), (12, 18.6), longer=(3, 0)), rows)

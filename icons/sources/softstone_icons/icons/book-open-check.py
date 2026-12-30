"""The open book with a check in the clear corner of the right page."""
from softstone_icons.parts import *

LUCIDE = 'book-open-check'
CATEGORY = 'writing'
TAGS = 'read, finished, lesson done, course'
STATUS = 'approved'


def draw():
    page = [(1.5, 3, FIRM), (13, 3, (6.4, 6.4)), (13, 21.7, .3), (11, 21.7, 1), (8.4, 20, 1.6), (1.5, 20, FIRM)]
    other = [(24 - x, y, bend[::-1] if isinstance(bend, tuple) else bend) for x, y, bend in page][::-1]
    return Icon(body(page), body(other), seam((12, 6), (12, 21), longer=(3, 3)), clear(box(13, 12.6, 27, 27, 0)),
                check_mark(18.6, 18.6, 3.7))

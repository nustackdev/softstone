"""The closed book, smaller, and the edge of the one behind it, as in `copy`."""
from softstone_icons.parts import *

LUCIDE = 'book-copy'
CATEGORY = 'writing'
TAGS = 'duplicate book, copies, series, library'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(6, 1.5, 22, 18.5, 5, 3.4, 1.3, 5)),
        line((22, 13), (7, 13, 3), (7, 16), filled=((22, 13), (9.5, 13))),
        opening(box(19.2, 14, 25, 16.5, 0)),
        line((3, 6), (3, 21.5, 5), (18, 21.5)),
    )

"""The closed book with the arrow of `folder-down` on its cover."""
from softstone_icons.parts import *

LUCIDE = 'book-down'
CATEGORY = 'writing'
TAGS = 'download book, save, borrow'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        arrow(90, y=8.9, long=6.6, wing=4.4, bend=1.2),
    )

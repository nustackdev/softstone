"""The closed book with an arrow and a second head above it. Outlined, the cover opens for them."""
from softstone_icons.parts import *

LUCIDE = 'book-up-2'
CATEGORY = 'writing'
TAGS = 'upload book, publish, send up, promote'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        opening(box(9.4, 0, 14.6, 4, 0)),
        line((8.8, 7.4), (12, 4.2, 1.1), (15.2, 7.4)),
        line((12, 9.8), (12, 14.4)), line((8.8, 12.4), (12, 9.2, 1.1), (15.2, 12.4)),
    )

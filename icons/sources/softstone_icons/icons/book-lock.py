"""The closed book with the lock of `folder-lock` over its upper right corner. The foot with the pages stays whole."""
from softstone_icons.parts import *

LUCIDE = 'book-lock'
CATEGORY = 'writing'
TAGS = 'private book, diary, locked, secret'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        clear(box(11.4, -3, 27, 12.6, 0, 0, 0, 5)),
        body(box(13.4, 4.7, 22.6, 11, 1.6, 1.6, 2.4, 2.4)),
        line((15.7, 5.2), (15.7, 2, (2.4, 2.2)), (20.3, 2, (2.2, 2.4)), (20.3, 5.2), ink=True),
    )

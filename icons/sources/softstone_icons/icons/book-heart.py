"""The closed book with a small `heart` on its cover."""
from softstone_icons.parts import *

LUCIDE = 'book-heart'
CATEGORY = 'writing'
TAGS = 'favourite book, love, romance, diary'
STATUS = 'approved'


def draw():
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 5.6, .9)])
    size = .45
    small = [(12 + (x - 12) * size, 9.6 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        hole(small),
    )

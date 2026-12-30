"""The closed book with the sun and the hill of `file-image` on its cover. The hill is solid in both states."""
from softstone_icons.parts import *

LUCIDE = 'book-image'
CATEGORY = 'writing'
TAGS = 'photo album, picture book, comic'
STATUS = 'approved'


def draw():
    hill = dot(12, 10)
    hill.points = [(6.8, 13.9, 1.8), (13.2, 6.9, 1.8), (17.2, 13.9, 1.8)]
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        dot(8.6, 6.6, 1.6), hill,
    )

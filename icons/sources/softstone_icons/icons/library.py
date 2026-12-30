"""A thick book, a thin one, and one that leans on them."""
from softstone_icons.parts import *

LUCIDE = 'library'
CATEGORY = 'writing'
TAGS = 'books, shelf, collection, catalogue'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 7.5, 22.5, 2.4, 2.4, 2, 2)),
        line((10.3, 6), (10.3, 22.5), heavy=2.8, filled=((10.4, 6), (10.4, 22.5))),
        body(turn(box(15.1, 4, 21.1, 22, 2.4, 2.4, 2, 2), -13, 18, 13)),
    )

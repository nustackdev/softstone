"""The round person of `user-round-plus` with the mark of `user-minus` in the same place."""
from softstone_icons.parts import *

LUCIDE = 'user-round-minus'
CATEGORY = 'people'
TAGS = 'remove person, leave, delete member'
STATUS = 'approved'


def draw():
    return Icon(
        head(8.3, 6.5, 4.9, 4.9), body(mirror([(1, 22.8, 1.5), (2.3, 13.2, (7.2, 6))], 8.3)),
        opening([(3.4, 19.8), (13.2, 19.8), (13.9, 25), (2.7, 25)]),
        minus_mark(19.8, 17.4, 3),
    )

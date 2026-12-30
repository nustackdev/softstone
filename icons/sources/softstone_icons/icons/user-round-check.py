"""The round person of `user-round-plus` with the mark of `user-check` in the same place."""
from softstone_icons.parts import *

LUCIDE = 'user-round-check'
CATEGORY = 'people'
TAGS = 'verified person, accept, approved member'
STATUS = 'approved'


def draw():
    return Icon(
        head(8.3, 6.5, 4.9, 4.9), body(mirror([(1, 22.8, 1.5), (2.3, 13.2, (7.2, 6))], 8.3)),
        opening([(3.4, 19.8), (13.2, 19.8), (13.9, 25), (2.7, 25)]),
        line((17.3, 17.4), (19.2, 19.5, 1.1), (22.4, 14.7)),
    )

"""Off: the lower half leans on the slash. Behind it, with white between, the head, the side of the back and one leg go
on. No feelers, they would be crumbs."""
from softstone_icons.parts import *

LUCIDE = 'bug-off'
CATEGORY = 'code'
TAGS = 'no debug, fixed, disabled, insect'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.2, 14.9), (7, 14.9)), line((17, 14.1), (22.8, 14.1)),
        line((2.5, 22.6), (2.5, 19.1, 2.8), (7, 19.1)),
        body(box(8, 2.2, 16, 10, (4.8, 4), (4, 4.8), 0, 0)),
        body(box(5.8, 8.25, 18.2, 22.5, 3, 3, (7, 6.2), (6.2, 7))),
        line((12, 12), (12, 21.6), ink=True),
        clear([(0, 0), (24, 24), (25.8, 22.2), (1.8, -1.8)]),
        opening([(9, 7.5), (14, 7.5), (14, 9.1), (15.2, 10.3), (9, 10.3)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )

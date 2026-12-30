"""columns-4, turned: a plain sheet in four rows. The cuts move when filled."""
from softstone_icons.parts import *

LUCIDE = 'rows-4'
CATEGORY = 'layout'
TAGS = 'split, four, stacked, lanes'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, (2.4, 3.4), (3.4, 2.4), (2.6, 4.2), (3.4, 2.4))),
        [line((2.5, y), (21.5, y), filled=((2.5, far), (21.5, far)))
         for y, far in ((7.1, 6.4), (12, 12), (16.9, 17.6))],
    )

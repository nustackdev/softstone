"""A plain sheet in four columns. The cuts move when filled. Its corners are narrow, so every column keeps a foot."""
from softstone_icons.parts import *

LUCIDE = 'columns-4'
CATEGORY = 'layout'
TAGS = 'split, four, side by side, board'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, (3.4, 2.4), (2.4, 3.4), (4.2, 2.6), (2.4, 3.4))),
        [line((x, 2.5), (x, 21.5), filled=((far, 2.5), (far, 21.5)))
         for x, far in ((7.1, 6.4), (12, 12), (16.9, 17.6))],
    )

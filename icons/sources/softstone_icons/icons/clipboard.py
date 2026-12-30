"""A board and its clip. Filled, white around the clip keeps it."""
from softstone_icons.parts import *

LUCIDE = 'clipboard'
CATEGORY = 'files'
TAGS = 'paste, copy, board, form'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
    )

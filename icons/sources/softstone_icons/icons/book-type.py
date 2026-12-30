"""The closed book with the T of `type` on its cover."""
from softstone_icons.parts import *

LUCIDE = 'book-type'
CATEGORY = 'writing'
TAGS = 'typography, font, style guide, text'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        line((8, 6), (16, 6)), line((12, 6), (12, 13.6)),
    )

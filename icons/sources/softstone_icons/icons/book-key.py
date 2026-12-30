"""The closed book with a slanted key over its upper right corner."""
from softstone_icons.parts import *

LUCIDE = 'book-key'
CATEGORY = 'writing'
TAGS = 'secret, access, password book, private'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        clear(box(9, -3, 27, 14.2, 0, 0, 0, 5)),
        line(*round_form(14.6, 9, 2.7), closed=True, ink=True),
        line((16.5, 7.1), (21.9, 1.7), ink=True), line((19.3, 4.3), (21.9, 6.9), ink=True),
    )

"""The closed book with the key of `user-key` over its upper right corner, a little shorter."""
from nuglyph.parts import *

LUCIDE = 'book-key'
CATEGORY = 'writing'
TAGS = 'secret, access, password book, private'
STATUS = 'draft'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        clear(box(11.4, -3, 27, 14, 0, 0, 0, 5)),
        line(*round_form(17, 8.9, 2.6), closed=True, ink=True),
        line((17, 6.3), (17, 2, .5), (21, 2), ink=True),
    )

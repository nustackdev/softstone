"""The closed book with the lens of `file-search` over its upper right corner."""
from softstone_icons.parts import *

LUCIDE = 'book-search'
CATEGORY = 'writing'
TAGS = 'find book, look up, research, library'
STATUS = 'approved'


def draw():
    x, y, r = 17, 5.2, 3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        clear(box(11.4, -3, 27, 12.6, 0, 0, 0, 5)),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 5.4, y + 5.4), ink=True),
    )

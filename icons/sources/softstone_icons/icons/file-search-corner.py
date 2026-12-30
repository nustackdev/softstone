"""A page, and the lens of file-search over its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'file-search-corner'
CATEGORY = 'files'
TAGS = 'find in page, look up, inspect document'
STATUS = 'approved'


def draw():
    x, y, r = 16.4, 17.7, 3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        page(), clear(box(10.7, 12.2, 27, 27, 5, 0, 0, 0)),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 4.7, y + 4.7), ink=True),
    )

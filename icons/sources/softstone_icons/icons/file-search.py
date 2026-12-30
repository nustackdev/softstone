"""A page, and the lens of search over its lower left corner: inside the page it is a spot."""
from softstone_icons.parts import *

LUCIDE = 'file-search'
CATEGORY = 'files'
TAGS = 'find in page, look up, inspect document'
STATUS = 'approved'


def draw():
    x, y, r = 5.3, 16.7, 3.3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        page(), clear(box(-1, y - 5.9, 12.5, 27, 0, 6, 0, 0)),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 5.2, y + 5.2), ink=True),
    )

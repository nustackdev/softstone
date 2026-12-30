"""A folder, and the lens of search over its lower left corner, as in file-search."""
from softstone_icons.parts import *

LUCIDE = 'folder-search'
CATEGORY = 'files'
TAGS = 'find in folder, look up, browse project'
STATUS = 'approved'


def draw():
    x, y, r = 5.3, 15.0, 3.3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        folder(seams=False), clear(box(-1, y - 5.9, 12.5, 27, 0, 6, 0, 0)),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 5.2, y + 5.2), ink=True),
    )

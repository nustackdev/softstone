"""The board of clipboard, open at the right for an arrow that comes in. Filled, it goes on in white."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-copy'
CATEGORY = 'files'
TAGS = 'copy to clipboard, duplicate'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 14.8, 8.8, 3.6
    head = [(tip + wing, y - wing), (tip, y, 1.2), (tip + wing, y + wing)]
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)), opening(box(18, y - 2.6, 24, y + 2.6, 0)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
        line((23, y), (tip + .6, y), ink=True, filled=[(23, y), (20, y)]),
        line(*head, ink=True, filled=[(18.6, y), (19, y)]),
        seam((19.4, y), (tip + .6, y), longer=0), seam(*head, longer=0),
    )

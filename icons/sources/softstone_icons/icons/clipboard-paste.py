"""The arrow of clipboard-copy turned: it leaves the board. Filled, it is white, its tip outside dark."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-paste'
CATEGORY = 'files'
TAGS = 'paste, insert, from clipboard'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 14.8, 22.1, 3.6
    head = [(tip - wing, y - wing), (tip, y, 1.2), (tip - wing, y + wing)]
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)), opening(box(18.6, 9, 27, 27, 0)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
        line((8, y), (tip - .6, y), ink=True, filled=[(18.6, y), (19, y)]),
        line(*head, ink=True, filled=[(tip - 2.4, y - 2.4), (tip, y, 1.2), (tip - 2.4, y + 2.4)]),
        seam((7.4, y), (17, y), longer=0), seam(*move(head, 17.8 - tip, 0), longer=0),
    )

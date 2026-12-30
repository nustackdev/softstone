"""The page of file-input with the arrow turned: it leaves the page. Filled, it is white, its tip outside dark."""
from softstone_icons.parts import *

LUCIDE = 'file-output'
CATEGORY = 'files'
TAGS = 'export, save as, send out, from document'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 14.8, 1.9, 3.6
    head = [(tip + wing, y - wing), (tip, y, 1.2), (tip + wing, y + wing)]
    sheet = page()
    sheet[0].points[4] = (3, 22.7, 2.2)     # smaller than FIRM: a piece of the edge stands under the arrow
    return Icon(
        sheet, opening(box(-3, 9, 5.6, 20.6, 0)),
        line((15, y), (tip + .6, y), ink=True, filled=[(5.4, y), (5, y)]),
        line(*head, ink=True, filled=[(tip + 2.4, y - 2.4), (tip, y, 1.2), (tip + 2.4, y + 2.4)]),
        seam((15.6, y), (7, y), longer=0), seam(*move(head, 6.2 - tip, 0), longer=0),
    )

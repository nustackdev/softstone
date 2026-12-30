"""The arrow of `folder-input` turned: it leaves the folder at the left. Filled, it is white inside the folder."""
from softstone_icons.parts import *

LUCIDE = 'folder-output'
CATEGORY = 'files'
TAGS = 'export, move out, take from folder'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 13.2, 2.4, 3.5
    head = [(tip + wing, y - wing), (tip, y, 1.2), (tip + wing, y + wing)]
    return Icon(
        folder(seams=False), opening(box(0, y - 4.3, 5, y + 4.2, 0)),
        line((tip + .6, y), (13.4, y), ink=True, filled=[(1.8, y), (3, y)]),
        line(*head, ink=True, filled=[(1.8, y), (3, y)]),
        seam((5.6, y), (15.6, y), longer=0), seam(*move(head, 3, 0), longer=0),
    )

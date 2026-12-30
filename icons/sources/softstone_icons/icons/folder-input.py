"""A folder whose left edge is open for the arrow of `file-input`. Filled, the arrow is white inside the folder."""
from softstone_icons.parts import *

LUCIDE = 'folder-input'
CATEGORY = 'files'
TAGS = 'import, move into, put in folder'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 13.2, 13.4, 3.5
    head = [(tip - wing, y - wing), (tip, y, 1.2), (tip - wing, y + wing)]
    return Icon(
        folder(seams=False), opening(box(0, y - 3, 6, y + 3, 0)),
        line((1.5, y), (tip - .6, y), ink=True, filled=[(1.8, y), (3, y)]),
        line(*head, ink=True, filled=[(1.8, y), (3, y)]),
        seam((3.6, y), (tip - .6, y), longer=0), seam(*head, longer=0),
    )

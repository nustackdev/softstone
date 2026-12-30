"""A folder with a way that comes up from its lower left corner and turns into it."""
from softstone_icons.parts import *

LUCIDE = 'folder-symlink'
CATEGORY = 'files'
TAGS = 'link, shortcut, alias, reference'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 13.2, 13.2, 3.8
    head = [(tip - wing, y - wing), (tip, y, 1.2), (tip - wing, y + wing)]
    return Icon(
        folder(seams=False), opening(box(0, 9.4, 6, 16.4, 0)),
        line((2.5, 16.9), (2.5, y, 3), (tip - .6, y), ink=True, filled=[(1.8, y), (3, y)]),
        line(*head, ink=True, filled=[(1.8, y), (3, y)]),
        seam((5.4, 18), (5.4, y, 2.6), (tip + 1.4, y), longer=0), seam(*move(head, 2, 0), longer=0),
    )

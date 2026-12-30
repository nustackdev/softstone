"""A page whose left edge turns in and becomes an arrow. Filled, the arrow is white."""
from softstone_icons.parts import *

LUCIDE = 'file-symlink'
CATEGORY = 'files'
TAGS = 'shortcut, link, alias, points to document'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 15.3, 15, 3.6
    head = [(tip - wing, y - wing), (tip, y, 1.2), (tip - wing, y + wing)]
    way = [(8, 19.4), (8, y, 2.4), (tip - .6, y)]
    return Icon(
        page(), opening(box(0, 9.4, 6, 18.2, 0)),
        line((4, 18.7), (4, y, 2.8), (tip - .6, y), ink=True, filled=[(8, y), (9, y)]),
        line(*head, ink=True, filled=[(8, y), (9, y)]),
        seam(*way, longer=0), seam(*head, longer=0),
    )

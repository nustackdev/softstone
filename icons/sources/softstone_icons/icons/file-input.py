"""A page whose left edge is open for an arrow that goes in. Filled, the arrow goes on in white inside the page."""
from softstone_icons.parts import *

LUCIDE = 'file-input'
CATEGORY = 'files'
TAGS = 'import, load, insert, into document'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    y, tip, wing = 14.8, 13.6, 3.8
    head = [(tip - wing, y - wing), (tip, y, 1.2), (tip - wing, y + wing)]
    return Icon(
        page(), opening(box(0, y - 3, 6, y + 3, 0)),
        line((1, y), (tip - .6, y), ink=True, filled=[(1, y), (4, y)]), line(*head, ink=True, filled=[(8, y), (9, y)]),
        seam((4.6, y), (tip - .6, y), longer=0), seam(*head, longer=0),
    )

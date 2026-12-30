"""A box whose upper side is open for an arrow that comes in. Filled, the arrow goes on in white inside the box."""
from softstone_icons.parts import *

LUCIDE = 'import'
CATEGORY = 'arrows'
TAGS = 'load, bring in, insert, download'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    tip, wing = 16.4, 4.2
    head = [(12 + wing, tip - wing), (12, tip, 1.4), (12 - wing, tip - wing)]
    return Icon(
        body(box(1.5, 4.5, 22.5, 21, FIRM, FIRM, 5.4, 5.4)), opening(box(8, 3, 16, 8, 0)),
        line((12, 1.3), (12, tip - .6), ink=True, filled=[(12, 1.3), (12, 4.8)]),
        line(*head, ink=True, filled=[(12, 1.4), (12, 2.4)]),
        seam((12, 5), (12, tip - .6), longer=0), seam(*head, longer=0),
    )

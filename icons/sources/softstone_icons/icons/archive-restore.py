"""The box of archive, open below for an arrow that comes out of it."""
from softstone_icons.parts import *

LUCIDE = 'archive-restore'
CATEGORY = 'files'
TAGS = 'unarchive, take out, bring back, undo'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body(box(3, 7, 21, 22.5, 0, 0, 4, 4)),
        body(box(1.5, 3, 22.5, 9, FIRM, FIRM, 1.6, 1.6)),
        seam((3, 10), (21, 10)),
        opening(box(8.9, 19, 15.1, 25, 0)),
        arrow(270, y=18, long=9, wing=4.2, bend=1.2),
    )

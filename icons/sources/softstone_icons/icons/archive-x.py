"""The box of archive with an x in place of the slot."""
from softstone_icons.parts import *

LUCIDE = 'archive-x'
CATEGORY = 'files'
TAGS = 'delete archive, remove, discard, box'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 7, 21, 22.5, 0, 0, 4.5, 4.5)),
        body(box(1.5, 3, 22.5, 9, 3, 3, 1.3, 1.3)),
        seam((3, 10), (21, 10)),
        x_mark(12, 15.7, 2.7),
    )

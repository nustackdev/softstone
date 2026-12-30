"""A lid, a box below it and a slot high up. When filled a white line parts them.
The lid is low, so its corners are smaller than FIRM."""
from softstone_icons.parts import *

LUCIDE = 'archive'
CATEGORY = 'files'
TAGS = 'box, store, old, put away'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 7, 21, 22.5, 0, 0, 4.5, 4.5)),
        body(box(1.5, 3, 22.5, 9, 3, 3, 1.3, 1.3)),
        seam((3, 10), (21, 10)),
        line((9, 14), (15, 14)),
    )

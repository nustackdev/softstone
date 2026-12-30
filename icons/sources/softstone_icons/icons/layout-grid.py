"""Four equal tiles, 4 apart, so they are not the cut sheet of grid-2x2. Together they have its corners.
The tiles are small, so their corners are smaller than FIRM."""
from softstone_icons.parts import *

LUCIDE = 'layout-grid'
CATEGORY = 'layout'
TAGS = 'tiles, gallery, cards, apps'
STATUS = 'approved'


def draw():
    return Icon([body(box(x, y, x + 8.5, y + 8.5, *bends))
                 for x, y, *bends in ((1.5, 1.5, 3, 2, 2, 2), (14, 1.5, 2, 3, 2, 2),
                                      (14, 14, 2, 2, 4.8, 2), (1.5, 14, 2, 2, 2, 3))])

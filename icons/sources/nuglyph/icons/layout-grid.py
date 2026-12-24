"""Four equal tiles, 4 apart, so they are not the cut sheet of grid-2x2. Together they have its corners."""
from nuglyph.parts import *

LUCIDE = 'layout-grid'
CATEGORY = 'layout'
TAGS = 'tiles, gallery, cards, apps'
STATUS = 'approved'


def draw():
    return Icon([body(box(x, y, x + 8.5, y + 8.5, *bends))
                 for x, y, *bends in ((1.5, 1.5, FIRM, 1.6, 1.6, 1.6), (14, 1.5, 1.6, FIRM, 1.6, 1.6),
                                      (14, 14, 1.6, 1.6, 5, 1.6), (1.5, 14, 1.6, 1.6, 1.6, FIRM))])

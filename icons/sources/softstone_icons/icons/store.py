"""An awning with three scallops over a house with a door."""
from softstone_icons.parts import *

LUCIDE = 'store'
CATEGORY = 'things'
TAGS = 'shop, market, buy, retail'
STATUS = 'approved'


def draw():
    scallops = [corner for x in (15.7, 8.3) for corner in ((x + 1.9, 11.4, 1.9), (x, 9.9, .7), (x - 1.9, 11.4, 1.9))]
    return Icon(
        body(box(2.6, 9, 21.4, 22.6, 0, 0, 3.4, 3.4)),
        line((8.9, 22.6), (8.9, 16.4, 2), (15.1, 16.4, 2), (15.1, 22.6)),
        opening(box(9.9, 19, 14.1, 24, 0)),
        clear(box(0, 0, 24, 13, 0)),      # one level white under the awning
        body([(4.6, 1.2, 2.6), (19.4, 1.2, 2.6), (23, 8, 1.4), (23, 11.4, 2.4), *scallops, (1, 11.4, 2.4),
                   (1, 8, 1.4)]),
    )

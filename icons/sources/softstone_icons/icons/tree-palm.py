"""A leaning trunk under four hanging leaves."""
from softstone_icons.parts import *

LUCIDE = 'tree-palm'
CATEGORY = 'things'
TAGS = 'beach, tropical, vacation, island, coconut'
STATUS = 'approved'


def draw():
    return Icon(
        line((12.6, 8), (12.8, 15, 6), (9.8, 21.8), ink=True, heavy=2.4),
        line((6, 21.8), (17, 21.8)),
        body(mirror([(12, 9.4, .8), (5.4, 15.4, 2.2), (5.6, 9, (1.4, .9)), (1, 12.4, 1.6), (2.6, 1.2, (7.4, 6)),
                     (12, 4, 1.4)])),
    )

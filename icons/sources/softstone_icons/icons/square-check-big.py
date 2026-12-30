"""A plain sheet that the check cuts open: it runs out through the upper right corner. When filled the corner goes too,
or the cut leaves two beaks."""
from softstone_icons.parts import *

LUCIDE = 'square-check-big'
CATEGORY = 'status'
TAGS = 'done, complete, task, confirmed'
STATUS = 'approved'


def draw():
    check = (6.3, 10.7), (10.1, 14.5, 1.8)
    return Icon(
        square(),
        opening(box(17.4, 0, 24, 7.7, 0)),
        line(*check, (20.5, 4.1), filled=(*check, (23.6, 1))),
        seam((20.3, 0), (20.3, 4.2), longer=0),     # the end of the upper part, upright
        seam((19.8, 4.2), (25, 4.2), longer=0),     # the end of the lower part, level
        seam((20.6, 2.4), (25, 2.4), longer=0),     # and what is left of the corner
    )

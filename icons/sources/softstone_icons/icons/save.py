"""A disk: a cut corner, a label above, a sheet below. Filled, the label is one white line: a hook would tear it.
The lower corners are smaller than FIRM, so both feet stand flat."""
from softstone_icons.parts import *

LUCIDE = 'save'
CATEGORY = 'things'
TAGS = 'disk, floppy, store, keep'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 1.5, FIRM), (16.4, 1.5, 1.6), (22.5, 7.6, 1.6), (22.5, 22.5, 3.2), (1.5, 22.5, 3.2)]),
        line((7.4, 22.5), (7.4, 13.4, 1.4), (16.6, 13.4, 1.4), (16.6, 22.5)),
        line((6.8, 2.5), (6.8, 7.6, 1.4), (14.4, 7.6), ink=True),
        seam((6.6, 6.6), (14.4, 6.6), longer=0),
    )

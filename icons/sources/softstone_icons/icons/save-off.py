"""Off: the disk of save, struck through. It leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'save-off'
CATEGORY = 'layout'
TAGS = 'not saved, disk, floppy, disabled'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 1.5, FIRM), (16.4, 1.5, 1.6), (22.5, 7.6, 1.6), (22.5, 22.5, 3.2), (1.5, 22.5, 3.2)]),
        line((7.4, 22.5), (7.4, 13.4, 1.4), (16.6, 13.4)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear(box(0, 0, 5.2, 6.4, 0)), clear(box(4, 0, 7.6, 4, 0)), clear(box(17.6, 19, 24, 24, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )

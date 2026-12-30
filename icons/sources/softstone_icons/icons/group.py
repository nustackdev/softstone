"""The two tiles of ungroup, smaller, held by the corners of one frame."""
from softstone_icons.parts import *

LUCIDE = 'group'
CATEGORY = 'layout'
TAGS = 'combine, together, objects, selection'
STATUS = 'approved'


def draw():
    frame = zip(corners(2, 3.6, 3), corners(2.1, 3.5, 3))
    return Icon(
        [line(*thin.points, filled=thick.points, heavy=2.2) for thin, thick in frame],
        body(box(4.7, 4.7, 13.6, 11.2, 2)), body(box(10.4, 12.8, 19.3, 19.3, 2, 2, 2.6, 2)),
    )

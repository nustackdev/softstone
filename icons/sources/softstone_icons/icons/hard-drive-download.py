"""A low drive with the two lights of hard-drive, and an arrow that comes down to it."""
from softstone_icons.parts import *

LUCIDE = 'hard-drive-download'
CATEGORY = 'code'
TAGS = 'save, disk, install, store'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(13.4, 17.75, 1.2), dot(17.6, 17.75, 1.2),
        line((12, 1.2), (12, 9.6), heavy=2.4), line((7.4, 5.8), (12, 10.4, 2.4), (16.6, 5.8), heavy=2.4),
    )

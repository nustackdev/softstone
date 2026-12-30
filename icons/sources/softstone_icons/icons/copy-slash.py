"""The two sheets of copy, with the short slash of `circle-slash` in the front one."""
from softstone_icons.parts import *

LUCIDE = 'copy-slash'
CATEGORY = 'files'
TAGS = 'no copy, not allowed, skip duplicate'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5.5, 5.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM)), line((2.5, 17), (2.5, 2.5, 5.6), (17, 2.5)),
        line((10.7, 17.3), (17.3, 10.7)),
    )

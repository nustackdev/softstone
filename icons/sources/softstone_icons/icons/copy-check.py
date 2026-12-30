"""The two sheets of copy, with a check in the front one."""
from softstone_icons.parts import *

LUCIDE = 'copy-check'
CATEGORY = 'files'
TAGS = 'copied, duplicate, done, all selected'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5.5, 5.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM)), line((2.5, 17), (2.5, 2.5, 5.6), (17, 2.5)),
        check_mark(14, 14, 4),
    )
